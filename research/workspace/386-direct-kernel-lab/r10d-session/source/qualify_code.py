"""Match complete emitted CFGs to prior byte-exact forms; no linear data decoding."""
from pathlib import Path
import json,gzip,hashlib,struct,sys,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10d-session';sys.path.insert(0,str(B/'source'))
from graphics_template_inventory import decode_graph,C
old={};oldrecords=[]
for line in gzip.open(B/'recipe-superopt/generated-instruction-map.jsonl.gz','rt'):
    r=json.loads(line)
    if r['case'].startswith('retired-'):old.setdefault(r['code_only_sha256'],[]).append(r['object']);oldrecords.append(r)
from object_store import read_object
case=O/'windows'/sys.argv[1];objects=json.loads((case/'generated-objects.json').read_text())['objects'];rows=[];bad=[]
for b in objects:
    raw=read_object(case,b['index']);graph,scope=decode_graph(raw,C.CS_MODE_32,0,[b['entry']]);digest=hashlib.sha256(b''.join(struct.pack('<I',at)+bytes(i.bytes) for at,i in sorted(graph.items()))).hexdigest();bits=read_object(case,b['index'],'executed');observed={n for n in range(len(raw)) if bits[n>>3]>>(n&7)&1};extra=sorted(observed-set(graph));modern=[{'offset':at,'instruction':i.mnemonic+' '+i.op_str} for at,i in graph.items() if at in observed and i.mnemonic in ('bswap','cmpxchg','xadd','cmpxchg8b','invlpg','cpuid')]
    assert not extra and not modern and not b['fetch_windows_mismatched'] and not b['fetches_outside_snapshot']
    rows.append({'object':b['index'],'phase':b['phase'],'code_SHA256':digest,'matching_prior_original_objects':old.get(digest,[]),'CFG':scope,'observed_starts_outside_CFG':extra,'targeted_post386_observed':modern})
newcounts=collections.Counter(r['code_SHA256'] for r in rows);oldcounts=collections.Counter(r['code_only_sha256'] for r in oldrecords)
result={'objects':len(rows),'objects_matching_prior_complete_CFG_bytes':sum(bool(r['matching_prior_original_objects']) for r in rows),'unique_code_hashes':len(newcounts),'new_unique_code_hashes':len(set(newcounts)-set(oldcounts)),'same_multiset_as_prior_original':newcounts==oldcounts,'zero_changed_fetch_windows':True,'zero_observed_starts_outside_CFG':True,'targeted_post386_instruction_count':0,'scope':'Full generated-entry recursive CFG, with far transfers kept external; matching bytes include internal branch encodings. Not a proof of all indirect entries or all ISA features.','rows':rows}
(case/'generated-code-qualification.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print({k:v for k,v in result.items() if k!='rows'},flush=True)
