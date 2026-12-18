"""Validate actual emitted CFGs and synthesize private compact object prototypes.

Proofs are compositional over unchanged instructions and SMT-checked replacement
chunks. They are conditional on DF0 and data/code separation. No Windows module
or live generated object is changed by this analysis.
"""
from recipe_superopt import *
from graphics_template_inventory import decode_graph,C
import csv

def disjoint_segments(record):
    c=record['first_entry'];lo=record['base'];hi=lo+record['length'];result=[]
    for name,b,l in [('DS',13,14),('ES',16,17),('SS',19,20)]:
        start=c[b];end=start+c[l]+1
        result.append({'segment':name,'base':start,'limit':c[l],'disjoint_from_generated_object':end<=lo or start>=hi,'no32bit_linear_wrap':end<=2**32})
    return result

def cfg(body,entry):
    ins,scope=decode_graph(body,C.CS_MODE_32,0,[entry]);return ins,scope

def compact(body,instructions,replacements):
    # Keep the entry address, all external targets and the object data prefix.
    ordered=sorted(instructions.values(),key=lambda i:i.address);start=ordered[0].address;end=max(i.address+i.size for i in ordered)
    if any(a.address+a.size!=b.address for a,b in zip(ordered,ordered[1:])):return None,'noncontiguous CFG; block-layout proof required'
    bystart={r['start']:r for r in replacements};removed=set();chunks=[];mapping={};cursor=start
    for i in ordered:
        if i.address in removed:continue
        mapping[i.address]=cursor
        if i.address in bystart:
            r=bystart[i.address];chunks.append([i,bytes.fromhex(r['new_prefix']),True]);removed.update(r['removed_instruction_starts']);cursor+=len(chunks[-1][1])
        else:chunks.append([i,bytes(i.bytes),False]);cursor+=i.size
    for i,code,changed in chunks:
        if changed:continue
        at=mapping[i.address]
        if i.mnemonic not in ['ljmp','lcall'] and (i.group(C.CS_GRP_JUMP) or i.group(C.CS_GRP_CALL)) and i.operands and i.operands[0].type==X86_OP_IMM:
            target=i.operands[0].imm
            if start<=target<end:
                if target not in mapping:return None,'control target into removed instruction'
                target=mapping[target]
            value=target-(at+len(code));n=i.encoding.imm_size;offset=i.encoding.imm_offset
            if n not in [1,2,4] or not -(1<<(8*n-1))<=value<(1<<(8*n-1)):return None,'branch width/layout constraint'
            code=code[:offset]+value.to_bytes(n,'little',signed=True)+code[offset+n:]
        chunks[chunks.index([i,bytes(i.bytes),False])][1]=code
    out=bytearray(body);assembled=b''.join(x[1] for x in chunks);out[start:start+len(assembled)]=assembled
    parsed,scope=cfg(out,start)
    expected={mapping[i.address] for i in ordered if i.address not in removed}
    if set(parsed)!=expected:return None,'rewritten CFG differs beyond intended instruction fusion'
    return {'bytes':bytes(out),'old_start':start,'old_end':end,'new_end':start+len(assembled),'old_to_new':mapping,'gross_bytes_recovered':end-start-len(assembled),'not_a_free_space_certificate':True,'CFG':scope},None

def main():
    F.mkdir(exist_ok=True);results=[];cache={};fullsummaries=[]
    for tag in ['original-am386','original-dlc']:
        case=O/'generated-block-controls'/tag
        metadata=json.loads((case/'generated-objects.json').read_text());summary={'case':tag,'records':metadata['records'],'dropped':metadata['dropped'],'generation_events_with_code_copy':sum(r['copy_events']>0 for r in metadata['objects']),'entry_fetches_including_loop_backedges':sum(r['entry_fetches'] for r in metadata['objects']),'entries_from_outside_object':sum(r['entries_from_outside_object'] for r in metadata['objects']),'object_fetches':sum(r['instruction_fetches'] for r in metadata['objects']),'mismatched_fetch_windows':sum(r['fetch_windows_mismatched'] for r in metadata['objects']),'out_of_snapshot_fetches':sum(r['fetches_outside_snapshot'] for r in metadata['objects']),'unique_full_object_hashes':0};hashes=set()
        for record in metadata['objects']:
            body=(case/'objects'/f"object-{record['index']:04}.bin").read_bytes();digest=hashlib.sha256(body).hexdigest();hashes.add(digest)
            valid=record['first_unmapped']==0xffffffff and not record['fetch_windows_mismatched'] and not record['fetches_outside_snapshot'] and record['entries_from_outside_object']>0
            instructions,scope=cfg(body,record['entry']);entrypoints={record['entry']}
            for i in instructions.values():
                if i.mnemonic not in ['ljmp','lcall'] and (i.group(C.CS_GRP_JUMP) or i.group(C.CS_GRP_CALL)) and i.operands and i.operands[0].type==X86_OP_IMM:entrypoints.add(i.operands[0].imm)
            # All actual starts must belong to the post-generation CFG. No
            # linear decoding of stale bytes after the terminal far jump.
            bits=(case/'objects'/f"executed-{record['index']:04}.bin").read_bytes();observed={i for i in range(len(body)) if bits[i>>3]>>(i&7)&1};uncovered=sorted(observed-set(instructions));valid=valid and not uncovered and not scope['budget_exhausted'] and not scope['overlapping_decodes']
            row={'case':tag,'record':record['index'],'object_sha256':digest,'entry':record['entry'],'generation_phase':record['phase'],'code_copy_events':record['copy_events'],'entry_fetches':record['entry_fetches'],'entries_from_outside_object':record['entries_from_outside_object'],'snapshot_and_observed_instruction_starts_valid':valid,'observed_starts_outside_CFG':uncovered,'CFG':scope,'data_segments':disjoint_segments(record),'DF0_observed_at_entry':not bool(record['first_entry'][7]&0x400),'approved_replacement_chunks':[],'rejected_candidates':[],'Windows_integration_approved':False}
            if tag=='original-dlc':row['native_reference_only']=True;results.append(row);continue
            ordered=sorted(instructions.values(),key=lambda i:i.address)
            used=set()
            for j,i in enumerate(ordered[:-1]):
                n=ordered[j+1]
                if i.address in used or i.address+i.size!=n.address or n.address in entrypoints:continue
                if i.mnemonic!='mov' or len(i.operands)!=2:continue
                d,s=i.operands;alternative=None;kind=None
                if d.type==X86_OP_MEM and s.type==X86_OP_REG and i.reg_name(s.reg) in ['eax','ax'] and i.reg_name(d.mem.base)=='edi' and not d.mem.index and not d.mem.disp and i.reg_name(d.mem.segment)=='es':
                    if n.mnemonic=='add' and n.op_str==f'edi, {s.size}':alternative=bytes.fromhex('ab' if s.size==4 else '66ab');kind='STOS'
                if d.type==X86_OP_REG and i.reg_name(d.reg) in ['eax','ax'] and s.type==X86_OP_MEM and i.reg_name(s.mem.base)=='esi' and not s.mem.index and not s.mem.disp and s.mem.segment in [0,X86_REG_DS]:
                    if n.mnemonic=='add' and n.op_str==f'esi, {d.size}':alternative=bytes.fromhex('ad' if d.size==4 else '66ad');kind='LODS'
                if alternative is None:continue
                prefix=bytes(i.bytes)+bytes(n.bytes);tail=b'';accepted=None;reason='No full-state/fault checkpoint convergence before a control or unsupported barrier'
                for k in range(j+2,min(len(ordered),j+18)):
                    q=ordered[k]
                    previous=ordered[k-1]
                    if previous.address+previous.size!=q.address or q.address in entrypoints or q.group(C.CS_GRP_JUMP) or q.group(C.CS_GRP_CALL) or q.group(C.CS_GRP_RET):break
                    try:evaluate(bytes(q.bytes))
                    except Exception:break
                    tail+=bytes(q.bytes)
                    key=(prefix+tail,alternative+tail)
                    if key not in cache:
                        try:cache[key]=compare(*key,[z3.Not(z3.Bool('initial_DF'))],f'generated-{hashlib.sha256(key[0]+key[1]).hexdigest()[:12]}')
                        except Exception as e:cache[key]={'error':str(e)}
                    proof=cache[key]
                    if 'error' in proof:reason=proof['error'];break
                    if all(x['result']=='unsat' for x in proof['proofs']) and not proof['original_final_undefined_flags_not_assumed_equal']:
                        accepted={'start':i.address,'old_prefix':prefix.hex(),'new_prefix':alternative.hex(),'removed_instruction_starts':[n.address],'proof_end':q.address+q.size,'proof':proof,'family':kind,'bytes_recovered':len(prefix)-len(alternative)};break
                    # A differing context at an intervening operand access can
                    # never be repaired by adding later instructions.
                    if proof['proofs'][1]['result']=='sat':reason='Operand-memory exception context differs before the next flag convergence';break
                if accepted and valid:
                    row['approved_replacement_chunks'].append(accepted);used.update(range(i.address,accepted['proof_end']))
                else:row['rejected_candidates'].append({'start':i.address,'family':kind,'reason':reason})
            if row['approved_replacement_chunks']:
                # Self-observation and aliasing must be closed before a compact
                # object can be used in Windows. A private prototype is retained
                # separately for layout/CFG inspection, never installed.
                prototype,reason=compact(body,instructions,row['approved_replacement_chunks'])
                if prototype:
                    dest=F/'generated-prototypes'/f"{tag}-{record['index']:04}.bin";dest.parent.mkdir(exist_ok=True);dest.write_bytes(prototype.pop('bytes'));row['compact_prototype']={**prototype,'path':str(dest),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'memory_state_proof':'Compositional: SMT-equivalent replacement chunks and identical intervening instructions; same full defined flags at each join, same operand access order/width/segments and pre-fault GPR/defined flags.','preconditions':['DF0','data/code separation','entry only at mapped CFG boundaries'],'remaining_integration_gates':['All code-as-data observers and incoming far/indirect references must be remapped or certified.','Preserve486 via an independently selected table/generation path; shared recipes cannot be overwritten globally.','Real Windows fault recovery, concurrency and performance validation of the installed generator.']}
                else:row['compact_prototype_rejection']=reason
            results.append(row)
        summary['unique_full_object_hashes']=len(hashes);fullsummaries.append(summary)
    proofs=list(cache.values());out={'profiles':fullsummaries,'objects':results,'unique_contextual_queries':len(proofs),'whole_block_proof_method':'Compositional CFG equivalence from entry/export-independent actual generated snapshots; changed chunks proved with arbitrary incoming GPRs/memory and DF0. All untouched instruction semantics compose from equal boundary states. Byte/data observation and instruction-fetch recovery still gate integration.','SMT_proofs':proofs,'prototype_objects':sum('compact_prototype' in r for r in results),'gross_prototype_bytes_recovered':sum(r.get('compact_prototype',{}).get('gross_bytes_recovered',0) for r in results),'bytes_certified_reusable':0,'Windows_modules_or_ISOs_changed':False,'native486_path_changed':False}
    (F/'generated-block-analysis.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print('Generated-object analysis',fullsummaries,'prototypes',out['prototype_objects'],'gross bytes',out['gross_prototype_bytes_recovered'],'unique SMT',len(proofs),flush=True)
if __name__=='__main__':main()
