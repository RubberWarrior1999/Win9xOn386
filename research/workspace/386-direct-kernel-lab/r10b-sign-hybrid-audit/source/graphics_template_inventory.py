"""Read-only, bounded code-as-data discovery. Candidates are never certificates."""
from pathlib import Path
import sys,json,hashlib,subprocess,struct,collections,time
from ne_fastload import parse
O=Path(__file__).resolve().parent.parent;R=O.parent.parent
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
import capstone as C,pefile
from capstone.x86 import *
NAMES=['dibeng.dll','gdi.exe','gdi32.dll','win32k.sys','vga.dll','vga.drv','videoprt.sys','cirrus.drv','cirrus.dll','cirrusmm.drv','neomagic.drv','nvdisp.drv','framebuf.drv','ntdll.dll','msvcrt.dll']
ROOTS=[O.parent,R/'nt4-386-audit',R/'win2000-386-plan',R/'xp386-port',R/'xp486-cpuid',R/'xp486-cpuid-v4',R/'xp-dietmar-patch-v2']+sorted(R.glob('server2003-*'))
SKIP=['tools','roms','node_modules','.git','source-history','recovery-20261203','bench','media','cabs','emulator*']

def ne_roots(b,a):
    h=a['NE_offset'];roots=collections.defaultdict(set);ip,cs=struct.unpack_from('<HH',b,h+0x14)
    if cs:roots[cs].add(ip)
    at=h+struct.unpack_from('<H',b,h+4)[0];end=at+struct.unpack_from('<H',b,h+6)[0]
    while at+2<=min(end,len(b)):
        count,segment=b[at:at+2];at+=2
        if not count:break
        if not segment:continue
        width=6 if segment==255 else 3
        if at+count*width>end:break
        for j in range(count):
            p=at+j*width
            if segment==255:seg=b[p+3];off=struct.unpack_from('<H',b,p+4)[0]
            else:seg=segment;off=struct.unpack_from('<H',b,p+1)[0]
            roots[seg].add(off)
        at+=count*width
    return roots

def decode_graph(data,mode,base,roots,budget=300000):
    md=C.Cs(C.CS_ARCH_X86,mode);md.detail=True
    todo=list(roots);seen={};unresolved=[];overlap=[]
    while todo and len(seen)<budget:
        pc=todo.pop()
        while base<=pc<base+len(data) and pc not in seen and len(seen)<budget:
            ins=next(md.disasm(data[pc-base:pc-base+15],pc,count=1),None)
            if ins is None:break
            seen[pc]=ins
            if ins.group(C.CS_GRP_JUMP) or ins.group(C.CS_GRP_CALL):
                if ins.mnemonic in ['ljmp','lcall']:
                    # A far selector is not an offset in the current segment.
                    # Resolving NE selector fixups requires loader evidence.
                    unresolved.append(pc)
                elif ins.operands and ins.operands[0].type==X86_OP_IMM:
                    target=ins.operands[0].imm
                    if base<=target<base+len(data):todo.append(target)
                else:unresolved.append(pc)
                if ins.mnemonic in ['jmp','ljmp']:break
            if ins.group(C.CS_GRP_RET) or ins.mnemonic in ['iret','iretd','hlt','ud2']:break
            pc+=ins.size
    occupied={}
    for pc,ins in seen.items():
        for byte in range(pc,pc+ins.size):
            if byte in occupied and occupied[byte]!=pc:overlap.append([occupied[byte],pc])
            occupied[byte]=pc
    return seen,{'instructions':len(seen),'budget_exhausted':len(seen)>=budget,'unresolved_control_transfers':len(unresolved),'overlapping_decodes':len(set(map(tuple,overlap)))}

def inspect_ranges(raw,areas,roots,kind):
    findings=[];stats=[]
    for area in areas:
        if not area['executable']:continue
        body=raw[area['file']:area['file']+area['length']];base=area['base'];key=area['id']
        insns,state=decode_graph(body,area['mode'],base,roots.get(key,[]));stats.append({'area':key,**state,'roots':len(roots.get(key,[]))})
        sequence=sorted(insns.values(),key=lambda x:x.address)
        for j,ins in enumerate(sequence):
            if ins.mnemonic.startswith('rep') and 'movs' in ins.mnemonic:
                # Local producer hints only. DS/ES and all predecessor paths still need proof.
                prior=sequence[max(0,j-16):j];contiguous=[];nextpc=ins.address
                for q in reversed(prior):
                    if q.address+q.size!=nextpc or q.group(C.CS_GRP_JUMP) or q.group(C.CS_GRP_RET):break
                    contiguous.append(q);nextpc=q.address
                hints=[{'offset':q.address,'bytes':q.bytes.hex(),'instruction':q.mnemonic+' '+q.op_str} for q in reversed(contiguous) if any(n in q.op_str for n in ['si','cx'])]
                findings.append({'category':'rooted_rep_copy_consumer','area':key,'offset':ins.address,'bytes':ins.bytes.hex(),'instruction':ins.mnemonic+' '+ins.op_str,'producer_hints':hints,'certified_generator':False,'missing_proof':['source segment/base','source provenance on all reachable paths','destination executable use','indirect entry closure']})
            if kind=='PE':
                for operand in ins.operands:
                    if operand.type==X86_OP_MEM and not operand.mem.base and not operand.mem.index:
                        target=operand.mem.disp
                        source=next((a for a in areas if a['executable'] and a['base']<=target<a['base']+a['length']),None)
                        if source and ins.mnemonic!='lea' and (operand.access&C.CS_AC_READ):
                            findings.append({'category':'rooted_absolute_code_read','area':key,'offset':ins.address,'bytes':ins.bytes.hex(),'target_area':source['id'],'start':target,'end':target+operand.size,'reference_type':'code_read','flat_segment_precondition':True,'certified_generator':False})
            elif 0x2e in ins.prefix:
                for operand in ins.operands:
                    if operand.type==X86_OP_MEM and operand.mem.segment==X86_REG_CS and not operand.mem.base and not operand.mem.index and ins.mnemonic!='lea' and operand.access&C.CS_AC_READ:
                        target=operand.mem.disp
                        if 0<=target<len(body):findings.append({'category':'rooted_CS_relative_code_read','area':key,'offset':ins.address,'bytes':ins.bytes.hex(),'start':target,'end':target+operand.size,'reference_type':'code_read','certified_generator':False})
        # Discover packed source/length recipes at every byte alignment. This is
        # structural evidence only: tables embedded in instructions can match too.
        if kind=='NE':
            rawruns=[]
            for residue in range(4):
                run=[]
                for p in range(residue,max(residue,len(body)-3),4):
                    source,length=struct.unpack_from('<HH',body,p)
                    if 0<length<=256 and source>0 and source+length<=len(body):run.append((p,source,length))
                    else:
                        if len(run)>=8:rawruns.append(run)
                        run=[]
                if len(run)>=8:rawruns.append(run)
            for run in rawruns:
                lo=run[0][0];hi=run[-1][0]+4
                if any(f.get('category')=='packed_recipe_table_candidate' and f['area']==key and f['start']<=lo and hi<=f['end'] for f in findings):continue
                findings.append({'category':'packed_recipe_table_candidate','area':key,'start':lo,'end':hi,'entries':[{'record':p,'source':s,'length':n} for p,s,n in run],'certified_generator':False,'evidence_level':'unaligned structural match, NOT executable or generator proof'})
    # PE pointer/length pairs, both VA and RVA forms, within file-backed sections.
    if kind=='PE':
        for area in areas:
            data=raw[area['file']:area['file']+area['length']]
            for p in range(0,max(0,len(data)-7),4):
                ptr,n=struct.unpack_from('<II',data,p)
                if not 0<n<=256:continue
                source=next((a for a in areas if a['executable'] and a['base']<=ptr and ptr+n<=a['base']+a['length']),None)
                if source:findings.append({'category':'PE_VA_length_pair_candidate','area':area['id'],'offset':area['base']+p,'source_area':source['id'],'start':ptr,'end':ptr+n,'certified_generator':False,'evidence_level':'aligned structural pair only; pointer might be ordinary data/control metadata'})
    return findings,stats

def main():
    catalog={};errors=[];paths=0
    for root in ROOTS:
        if not root.is_dir():continue
        args=['rg','--files',str(root)]
        for name in NAMES:args+=['--iglob',name]
        for skip in SKIP:args+=['--iglob','!**/'+skip+'/**']
        answer=subprocess.run(args,capture_output=True,text=True,encoding='utf-8',errors='replace')
        if answer.returncode not in [0,1]:errors.append({'root':str(root),'error':answer.stderr})
        files=answer.stdout.splitlines();print('graphics inventory',root.name,len(files),flush=True)
        for filename in files:
            path=Path(filename);paths+=1
            try:
                raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
                if digest in catalog:catalog[digest]['paths'].append(str(path));continue
                if len(raw)<64 or raw[:2]!=b'MZ':continue
                h=int.from_bytes(raw[60:64],'little');signature=raw[h:h+2]
                if signature==b'NE':
                    a=parse(raw,validate_chains=False);roots=ne_roots(raw,a)
                    areas=[dict(id=s['index'],file=s['file_start'],base=0,length=s['file_body_size'],executable=not(s['flags']&1) and bool(s['file_start']),mode=C.CS_MODE_32 if s['flags']&0x2000 else C.CS_MODE_16) for s in a['segments']];kind='NE'
                elif signature==b'PE':
                    pe=pefile.PE(data=raw,fast_load=False)
                    if pe.FILE_HEADER.Machine!=0x14c:continue
                    image=pe.OPTIONAL_HEADER.ImageBase;entries={image+pe.OPTIONAL_HEADER.AddressOfEntryPoint}
                    if hasattr(pe,'DIRECTORY_ENTRY_EXPORT'):entries.update(image+e.address for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if not e.forwarder)
                    areas=[dict(id=s.Name.rstrip(b'\0').decode('ascii','replace'),file=s.PointerToRawData,base=image+s.VirtualAddress,length=min(s.SizeOfRawData,max(0,len(raw)-s.PointerToRawData)),executable=bool(s.Characteristics&0x20000000),mode=C.CS_MODE_32) for s in pe.sections if s.PointerToRawData]
                    roots={a['id']:{x for x in entries if a['base']<=x<a['base']+a['length']} for a in areas};kind='PE'
                else:continue
                findings,stats=inspect_ranges(raw,areas,roots,kind)
                catalog[digest]={'sha256':digest,'name':path.name,'paths':[str(path)],'format':kind,'bytes':len(raw),'areas':areas,'CFG_scope':stats,'findings':findings,'certified_new_generators':0}
            except Exception as e:errors.append({'path':str(path),'error':str(e)})
        (O/'graphics-template-progress.json').write_text(json.dumps({'last_root':str(root),'paths':paths,'unique_modules':len(catalog),'errors':len(errors)}),encoding='utf-8')
    counts=collections.Counter(f['category'] for m in catalog.values() for f in m['findings'])
    result={'scope':{'roots':[str(x) for x in ROOTS if x.is_dir()],'priority_names':NAMES,'excluded_directories':SKIP,'all_extracted_binary_variants_of_priority_names':True,'compressed_CAB_ISO_contents_not_scanned':True,'PE_pointer_pairs_alignment':4,'PE_RVA_pairs_not_yet_closed':True,'NE_structural_minimum_records':8,'recursive_CFG_budget_per_area':300000,'indirect_control_closure':False,'all_other_binary_names_pending':True},'summary':{'paths':paths,'unique_modules':len(catalog),'findings':dict(counts),'new_automatically_certified_generators':0},'modules':list(catalog.values()),'errors':errors,'other_projects_modified':False,'candidates_are_not_transformations':True}
    (O/'graphics-template-inventory.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print('graphics audit complete',result['summary'],flush=True)
if __name__=='__main__':main()
