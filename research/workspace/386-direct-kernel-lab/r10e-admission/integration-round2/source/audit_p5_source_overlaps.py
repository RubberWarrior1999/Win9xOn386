"""Include larger copies overlapping P5, rather than just source==3376h."""
from pathlib import Path
import sys,gzip,struct,collections
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'))
from ne_fastload import parse
from graphics_template_inventory import C as cap
target=(0x3376,0x337d);expected=bytes.fromhex('6626890783c702')
rows=[]
for system,path,module in [
 ('FE Am386 reference',D/'windows/fe-A3/code-copy-references.jsonl.gz',C/'constructor-candidates/98fe/DIBENG.DLL'),
 ('Me Cx486DLC control',E/'windows/me-apps-7/recipe-copies.jsonl.gz',C/'constructor-candidates/me/DIBENG.DLL')]:
 raw=module.read_bytes();sg=parse(raw)['segments'][4]
 body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
 assert body[target[0]:target[1]]==expected
 hits=[];broader=[];unknown=[];copies=0
 for line in gzip.open(path,'rt'):
  q=json.loads(line)
  if q['source_segment']!=5:continue
  copies+=1;w=q['context'];op=struct.pack('<8I',*w[51:59])
  md=cap.Cs(cap.CS_ARCH_X86,cap.CS_MODE_32 if w[4]&0x40 else cap.CS_MODE_16);md.detail=True
  ins=next(md.disasm(op,w[5],count=1),None)
  if not ins or 'movs'not in ins.mnemonic:
   unknown.append(q['index']);continue
  mask=(1<<(8*ins.addr_size))-1;s=q['source']&mask;n=q['length']
  ranges=[(s,min(mask+1,s+n))]
  if s+n>mask+1:ranges.append((0,min(mask+1,s+n-mask-1)))
  if not any(max(a,target[0])<min(z,target[1])for a,z in ranges):continue
  r={'index':q['index'],'emitter_PC':hex(w[5]),'source':hex(s),'bytes':n,'address_bits':8*ins.addr_size,
     'completed':bool(q['completed']),'bytes_match':bool(q['bytes_match']),'exact_P5_span':s==target[0]and n==7}
  hits.append(r)
  if not r['exact_P5_span']:broader.append(r)
 rows.append({'system':system,'module_SHA256':hashlib.sha256(raw).hexdigest(),'copy_stream_SHA256':sha(path),'segment5_copy_records':copies,
              'decoded_overlap_records':hits,'broader_or_partial_overlaps':broader,'undecoded_records_not_excluded':unknown,
              'full_global_code_observer_closure':False})
write('integration-round2/P5-source-copy-overlap-audit.json',{'UTC':now(),'target':list(map(hex,target)),'rows':rows,
 'decision':'Finite copy observations only. Larger overlapping copies are considered; absent overlaps do not exclude unobserved readers, direct execution, aliases or future generation paths.',
 'Windows_integration':False,'catalogue_growth':0})
print([(q['system'],len(q['decoded_overlap_records']),len(q['broader_or_partial_overlaps']),len(q['undecoded_records_not_excluded']))for q in rows])
