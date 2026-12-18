"""Add formerly skipped LE tails, USE16 objects and stock W3 members.
Retain all accepted32-bit matches; do not rerun the18 PARITY controls.
"""
from pathlib import Path
import sys,json,struct,hashlib,datetime,collections
N=Path(__file__).resolve().parents[1];P=N.parent.parent;sys.path.insert(0,str(N/'source'))
from le_readonly_v3 import modules
prior=json.loads((N/'NMI-native-chain-evidence.json').read_text())
formerly={r['path'] for r in prior['format_skips']};known=collections.defaultdict(list)
for r in prior['service_matches']:known[r['source']].append(r)
def payloads(raw,h):
 assert raw[h:h+2]==b'LE';u=lambda a:struct.unpack_from('<I',raw,h+a)[0]
 ps=u(0x28);last=u(0x2c);pc=u(0x14);dp=u(0x80);assert 0<ps<=65536 and last<=ps
 result=[];summary=[]
 for j in range(u(0x44)):
  size,base,flags,page,np,_=struct.unpack_from('<6I',raw,h+u(0x40)+24*j)
  if not flags&4:continue # data-only objects are not instruction claims
  assert size<8_000_000,('bounded executable virtual size',j+1,size)
  b=bytearray();zeros=0
  for k in range(np):
   pos=h+u(0x48)+4*(page-1+k);pn=int.from_bytes(raw[pos:pos+3],'big');kind=raw[pos+3]
   n=min(ps,max(0,size-k*ps))
   if kind==0:
    assert 0<pn<=pc,('physical page count',pn,pc)
    declared=last if pn==pc else ps;take=min(n,declared);start=dp+(pn-1)*ps
    chunk=raw[start:start+take];assert len(chunk)==take
    b.extend(chunk);b.extend(bytes(n-take));zeros+=n-take
   elif kind==3:b.extend(bytes(n));zeros+=n
   else:raise ValueError(('invalid or unsupported page is not zero-filled present RAM',kind,j+1,k))
  assert len(b)<=size;zeros+=size-len(b);b.extend(bytes(size-len(b)))
  result.append((j+1,flags,bytes(b)));summary.append({'object':j+1,'mode':32 if flags&0x2000 else 16,
    'virtual_bytes':size,'declared_zero_tail_bytes':zeros,'payload_SHA256':hashlib.sha256(b).hexdigest()})
 return result,summary
inventory=hashlib.sha256();count=0;standalone=0;revalidated=0;extra=[];partial=[];packed=[];errors=[];modes=collections.Counter()
for system in ['98fe','98se','me']:
 for path in sorted((P/'full-audit/stock'/system).glob('*/*.vxd')):
  count+=1;raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest();inventory.update(str(path.relative_to(P/'full-audit/stock')).encode()+b'\0'+bytes.fromhex(digest))
  try:members=modules(raw)
  except (AssertionError,ValueError,struct.error) as ex:
   errors.append({'system':system,'source':str(path),'source_SHA256':digest,'reason':repr(ex)});continue
  is_container=raw[struct.unpack_from('<I',raw,60)[0]:][:2]==b'W3'
  for member,h in members:
   try:objects,meta=payloads(raw,h)
   except (AssertionError,ValueError,struct.error) as ex:
    errors.append({'system':system,'source':str(path),'member':member,'source_SHA256':digest,'reason':repr(ex)});continue
   if not is_container:
    standalone+=1
    for old in known[str(path)]:
     b=next(b for o,flags,b in objects if o==old['object']);at=old['offset']
     expected=b'\xcd\x20'+struct.pack('<I',0x10017 if old['role'].startswith('immediate') else 0x10018)
     assert b[at:at+6]==expected;revalidated+=1
   hits=[]
   for o,flags,b in objects:
    mode=32 if flags&0x2000 else 16;modes[str(mode)]+=1
    # New work: USE16, formerly excluded partial-file objects or packed members.
    if not(is_container or mode==16 or str(path) in formerly):continue
    for ordinal in [0x17,0x18]:
     pattern=b'\xcd\x20'+struct.pack('<I',0x10000+ordinal);at=b.find(pattern)
     while at>=0:
      row={'system':system,'source':str(path),'source_SHA256':digest,'member':member,'object':o,'mode':mode,
        'offset':at,'service':hex(0x10000+ordinal),'context_bytes':b[max(0,at-8):at+6].hex(),
        'classification':'byte/payload candidate, instruction/entry execution not independently confirmed',
        'loaded_or_executed_in_Windows':False}
      hits.append(row);extra.append(row);at=b.find(pattern,at+1)
   if is_container:packed.append({'system':system,'source':str(path),'member':member,'source_SHA256':digest,
      'executable_objects':meta,'matches':hits,'loaded_module_inventory_not_inferred':True})
   elif str(path) in formerly:partial.append({'system':system,'source':str(path),'source_SHA256':digest,
      'executable_objects':meta,'matches':hits,'LE2Ch_read_budget_applied':True})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'parent':'NMI-native-chain-evidence.json',
 'parent_SHA256':hashlib.sha256((N/'NMI-native-chain-evidence.json').read_bytes()).hexdigest(),
 'files_considered':count,'ordered_path_and_file_SHA256_inventory_digest':inventory.hexdigest(),
 'standalone_LE_files_completed':standalone,'existing_USE32_matches_revalidated':revalidated,
 'objects_by_mode':dict(modes),'formerly_excluded_files':partial,'packed_members':packed,'new_candidates':extra,
 'remaining_format_exclusions':errors,'PARITY_machine_controls_repeated':False,
 'kernel_candidate_NMI_contract_globally_closed':False,'new_binary_admissions':0,'Windows_or_ISO_modified':False}
(N/'NMI-coverage-LEv3-addendum.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'files':count,'standalone_completed':standalone,'prior_matches_revalidated':revalidated,
 'partial_files_now_covered':len(partial),'W3_members':len(packed),'new_potential_matches':len(extra),'remaining_exclusions':len(errors)}))
