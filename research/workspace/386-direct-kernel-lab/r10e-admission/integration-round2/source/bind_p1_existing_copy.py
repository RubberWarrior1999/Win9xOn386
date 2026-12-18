"""Resolve P1 from retained evidence; respect the historical 64-byte payload cap."""
from pathlib import Path
import sys,gzip,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);sg=ne['segments'][4];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
meta=json.loads((D/'windows/fe-A3/generated-objects.json').read_text());obj=next(o for o in meta['objects']if o['index']==85)
copies=[json.loads(l)for l in gzip.open(D/'windows/fe-A3/code-copy-references.jsonl.gz','rt')]
content=DContent();snapshot=content.get(85);content.close();start=0x97a;end=start+9;rows=[]
for c in copies[obj['first_copy']:obj['last_copy']+1]:
 if c['destination_base']!=obj['base'] or not(c['destination_offset']<=start and c['destination_offset']+c['length']>=end):continue
 w=c['context'];assert c['completed'] and c['source_segment']==5 and w[4]&0x40
 assert w[5]==0x4b07 and body[w[5]:w[5]+3]==bytes.fromhex('f32ea4') # CS override, not the cached DS base.
 assert c['source']==w[28]==0xb54c and c['length']==w[23]==74 and w[25]==0xb596
 assert body[0x4b03:0x4b07]==bytes.fromhex('2e0fb70b') and struct.unpack_from('<H',body,w[25])[0]==74
 source=body[c['source']:c['source']+c['length']];observed=bytes.fromhex(c['payload']);assert len(observed)==64 and source[:64]==observed
 generated=snapshot[c['destination_offset']:c['destination_offset']+c['length']];assert generated==source
 source_pc=c['source']+start-c['destination_offset'];assert source_pc==0xb58d and body[source_pc:source_pc+9]==bytes.fromhex('26890783c70483c608')
 rows.append({'copy':c['index'],'phase':c['phase'],'source':'DIB5:B54C','length':74,'descriptor_length_word':'DIB5:B596','copy_PC':'DIB5:4B07','source_segment_override':'CS','cached_DS_base_not_the_source':w[13],'candidate_source':'DIB5:B58D','generated_candidate':'Object85:097A','first64_copy_time_bytes_match_static_source':True,'all74_static_source_bytes_match_final_generated_snapshot':True,'copy_time_full74_bytes_captured':False,'historical_bytes_match_field':c['bytes_match'],'historical_bytes_match_false_due_to_length_cap':c['length']>64})
assert len(rows)==2
write('integration-round2/P1-retained-copy-binding.json',{'UTC':now(),'original_module_sha256':hashlib.sha256(raw).hexdigest(),'object85_content_sha256':hashlib.sha256(snapshot).hexdigest(),'bindings':rows,'emitter_binding_level':'Observed copy registers/CS override and 64-byte payload; 74-byte static-source/final-snapshot match. Last10 source bytes not independently captured at copy time.','no_new_sites':True,'no_new_VM':True,'remaining':['Last10 source bytes and all relevant fixup/code-writer observers at copy time','Full generator combinations, publication/lifetime and indirect entries','Banked-memory fault/retry composition','Per-CPU cost and whole-generator amortization'],'Windows_admission':False,'ISO_modified':False})
print('P1 bound to DIB5:B58D in the B54C/74-byte template; two retained copies. Full copy-time certificate remains limited by the 64-byte cap.')
