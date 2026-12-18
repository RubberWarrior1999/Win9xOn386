"""Streaming inventory of preserved Me corpus; no extraction or active-ISO claim."""
from pathlib import Path
import sys,json,hashlib,struct,datetime,collections
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE,modules
import pefile
m=next(x for x in json.loads((N/'Interlocked-init-selector-contract.json').read_text())['modules'] if x['system']=='me')
review=next(x for x in json.loads((N/'KERNEL32-active-ISO-native-route-review.json').read_text())['modules'] if x['system']=='me')
targets={p['native_VA']:'native_'+hex(p['native_RVA']) for p in m['pointers']}
base=0xbff60000
targets.update({base+int(h['helper_RVA'],16):'helper_'+h['helper_RVA'] for h in review['helpers']})
roots=[P/'full-audit/stock/me',P/'r4/PE/me',P/'r5/PE/me',P/'r6/iso-payload-R6e/me/files']
paths=sorted({p for root in roots if root.exists() for p in root.rglob('*') if p.is_file()})
seen={};inventory=[];hits=[];errors=[];totals=collections.Counter()
def search(data,identity,kind):
 for value,label in targets.items():
  needle=struct.pack('<I',value);at=data.find(needle)
  while at>=0:
   hits.append(dict(identity=identity,region=kind,offset=hex(at),target=hex(value),label=label,kind='raw_absolute_literal'))
   at=data.find(needle,at+1)

for path in paths:
 raw=path.read_bytes();h=hashlib.sha256(raw).hexdigest();inventory.append(dict(path=str(path),bytes=len(raw),SHA256=h))
 totals['files']+=1;totals['logical_bytes']+=len(raw)
 if h in seen:continue
 seen[h]=str(path);totals['unique_files']+=1;totals['unique_bytes']+=len(raw)
 identity=dict(content_SHA256=h,representative_path=str(path));search(raw,identity,'physical_file')
 if raw[:2]!=b'MZ' or len(raw)<64:continue
 off=struct.unpack_from('<I',raw,60)[0]
 if off+2>len(raw):continue
 sig=raw[off:off+2]
 if sig in [b'LE',b'W3']:
  try:
   for module,head in modules(raw):
    le=LE(raw,head);totals['LE_modules']+=1
    for obj,data in le.buffers.items():search(data,identity,f'LE:{module}:object:{obj}');totals['logical_LE_bytes']+=len(data)
  except Exception as e:errors.append(dict(path=str(path),SHA256=h,scope='logical_LE',error=repr(e)))
 elif sig==b'W4':errors.append(dict(path=str(path),SHA256=h,scope='compressed_W4',error='Not decompressed by this scan; no closure inferred'))
 elif raw[off:off+4]==b'PE\0\0':
  try:
   pe=pefile.PE(data=raw,fast_load=True);imagebase=pe.OPTIONAL_HEADER.ImageBase;totals['PE_images']+=1
   for s in pe.sections:
    if not s.Characteristics&0x20:continue
    data=s.get_data();start=imagebase+s.VirtualAddress
    for at,op in enumerate(data):
     dst=None
     if op in [0xe8,0xe9] and at+5<=len(data):dst=(start+at+5+int.from_bytes(data[at+1:at+5],'little',signed=True))&0xffffffff
     elif op==0x0f and at+6<=len(data) and 0x80<=data[at+1]<=0x8f:dst=(start+at+6+int.from_bytes(data[at+2:at+6],'little',signed=True))&0xffffffff
     if dst in targets:hits.append(dict(identity=identity,region='PE_CODE_raw_not_decoded',RVA=hex(s.VirtualAddress+at),target=hex(dst),label=targets[dst],kind='raw_relative_transfer'))
  except Exception as e:errors.append(dict(path=str(path),SHA256=h,scope='PE',error=repr(e)))
external=[x for x in hits if Path(x['identity']['representative_path']).name.lower()!='kernel32.dll']
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'roots':[str(x) for x in roots],
 'scope':'Preserved stock and selected patched Me corpus, not exhaustive active-ISO installed runtime inventory',
 'totals':dict(totals),'inventory':inventory,'target_addresses':{hex(k):v for k,v in targets.items()},'hits':hits,'external_raw_hits':external,'decode_exclusions':errors,
 'limits':['Raw hits are not confirmed code references','No absence proof for computed, encoded, split-immediate or dynamically generated references',
 'Relative transfers checked only at preferred PE ImageBase and all byte offsets; no reachability inferred','Logical views are unrelocated LE objects',
 'Any compressed/unparsed exclusions remain explicit','Only source SHA256 matching active-ISO certificate establishes that individual payload identity'],
 'global_indirect_entry_closure':False,'new_large_files_or_media_created':False,'Windows_disks_ISOs_modified':False}
p=N/'Me-private-Interlocked-cross-module-reference-scan.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps({'totals':dict(totals),'hits':len(hits),'external_raw_hits':len(external),'exclusions':len(errors)}))
