"""Identify copy consumers and distinguish active code from reused mutable storage."""
from pathlib import Path
import json,gzip,collections,struct,sys,hashlib
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts';O.mkdir(exist_ok=True)
sys.path.insert(0,str(B/'source'))
from ne_fastload import parse
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import capstone as C
case=B/'generated-block-retired/original-am386';copies=[json.loads(x) for x in gzip.open(case/'code-copy-references.jsonl.gz','rt')];objects=json.loads((case/'generated-objects.json').read_text())['objects']
consumers={}
for c in copies:
    if c.get('source_segment')!=19:continue
    ctx=c['context'];key=(ctx[0],ctx[1],ctx[5]);consumers.setdefault(key,c)
inventory=json.loads((B/'graphics-template-inventory.json').read_text())
print('Inventory root keys',list(inventory),flush=True)
modules=inventory.get('modules',inventory.get('variants',[]))
if isinstance(modules,dict):modules=list(modules.values())
print('Module entries',len(modules),'sample keys',list(modules[0]) if modules else [],flush=True)
owners=[]
for key,c in consumers.items():
    ctx=c['context'];window=struct.pack('<8I',*ctx[51:59]);off=ctx[5];matches=[]
    for module in modules:
        candidates=module.get('paths',[])
        if module.get('kind') not in ('NE',None) or not candidates:continue
        path=next((Path(x) for x in candidates if Path(x).exists()),None)
        if not path:continue
        raw=path.read_bytes()
        try:n=parse(raw,validate_chains=False)
        except Exception:continue
        for seg in n['segments']:
            if seg['flags']&1 or not seg['file_start'] or off+len(window)>seg['file_body_size']:continue
            body=raw[seg['file_start']:seg['file_start']+seg['file_body_size']]
            # Exact bytes are already strong evidence and cannot be manufactured by masks.
            if body[off:off+len(window)]!=window:continue
            mode=C.CS_MODE_32 if seg['flags']&0x2000 else C.CS_MODE_16;md=C.Cs(C.CS_ARCH_X86,mode)
            matches.append({'path':str(path),'sha256':hashlib.sha256(raw).hexdigest(),'segment':seg['index'],'segment_length':seg['file_body_size'],'offset':off,'exact_loaded_window':window.hex(),'following_instructions':[{'offset':i.address,'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str} for i in md.disasm(body[max(0,off-48):off+96],max(0,off-48))]})
    owners.append({'selector':ctx[0],'base':ctx[1],'offset':off,'source_selector':ctx[12],'source_base':ctx[13],'destination_selector':ctx[15],'destination_base':ctx[16],'loaded_bytes':window.hex(),'exact_matches':matches})
    print('Consumer',hex(ctx[0]),hex(off),'exact matches',[(Path(m['path']).name,m['segment']) for m in matches],flush=True)
(O/'copy-consumer-owners.json').write_text(json.dumps({'source_run':str(case),'consumers':owners,'no_guest_modified':True},indent=2),encoding='utf-8')
# Restrict epoch comparisons to bytes actually executed in the latest snapshot.
cfgs={}
for line in gzip.open(B/'recipe-superopt/generated-instruction-map.jsonl.gz','rt'):
    r=json.loads(line)
    if r['case'].startswith('retired-'):cfgs[r['object']]=r['instructions']
rows=[]
for c in copies:
    if c.get('source_segment')!=19:continue
    prior=[b for b in objects if b['base']==c['context'][13] and b['last_copy']<=c['index']]
    if not prior:continue
    b=prior[-1];at=c['source'];sample=bytes.fromhex(c['payload']);body=(case/'objects'/f"object-{b['index']:04}.bin").read_bytes();end=at+len(sample)
    observed=[i for i in cfgs[b['index']] if i['observed_fetch'] and i['offset']<end and at<i['offset']+len(bytes.fromhex(i['bytes']))]
    same=body[at:end]==sample
    rows.append({'copy':c['index'],'object':b['index'],'generation_phase':b['phase'],'copy_phase':c['phase'],'source':at,'length':c['length'],'prefix_matches':same,'executed_instruction_overlap':len(observed),'overlapping_instruction_offsets':[i['offset'] for i in observed],'sample':sample.hex(),'snapshot_prefix':body[at:end].hex(),'copy_serial':c['context'][63],'generation_serial':b['bridge'][63],'executed_overlap_and_same_prefix':bool(same and observed)})
summary={'source19_copies':len(rows),'sample_matches_prior_snapshot':sum(r['prefix_matches'] for r in rows),'overlaps_executed_bytes':sum(bool(r['executed_instruction_overlap']) for r in rows),'overlaps_executed_bytes_and_matches':sum(r['executed_overlap_and_same_prefix'] for r in rows),'overlaps_executed_bytes_and_differs':sum(bool(r['executed_instruction_overlap']) and not r['prefix_matches'] for r in rows),'proof_scope':'Temporal snapshots plus actual fetched instruction extents; a matching prefix is still not a complete memory/alias or lifetime certificate.'}
(O/'copy-code-lifetime-overlaps.json').write_text(json.dumps({'summary':summary,'rows':rows},indent=2),encoding='utf-8')
print(summary,flush=True)
