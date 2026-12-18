"""New scope: every byte of four changed native windows, with fast page-only views."""
from pathlib import Path
import sys,json,hashlib,struct,re,datetime,collections,ctypes
from ctypes import wintypes
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import modules
import pefile
k=ctypes.WinDLL('kernel32');k.GetCurrentProcess.restype=wintypes.HANDLE;k.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];k.SetPriorityClass(k.GetCurrentProcess(),0x4000)
parent=json.loads((N/'Me-private-Interlocked-cross-module-reference-scan.json').read_text());extra=json.loads((N/'Me-private-Interlocked-cross-reference-scope-qualification.json').read_text())
rows=parent['inventory']+[dict(path=x['path'],SHA256=x['SHA256']) for x in extra['selected_active_payloads']]
recipe=json.loads((N/'Me-KERNEL32-complete-delta-and-inverse-recipe.json').read_text());base=0xbff60000
ranges=[(base+int(h['native_instruction_RVA'],16),base+int(h['native_instruction_RVA'],16)+h['length']) for h in recipe['hooks']]
inside=lambda a:any(lo<=a<hi for lo,hi in ranges)
values=[a for lo,hi in ranges for a in range(lo,hi)];literals=re.compile(b'(?:'+b'|'.join(re.escape(struct.pack('<I',a)) for a in values)+b')')
near=re.compile(b'[\xe8\xe9]|\x0f[\x80-\x8f]');short=re.compile(b'[\x70-\x7f\xe0-\xe3\xeb]')
qualified=(N/'source/le_readonly_v3.py').read_text();prefix=qualified[:qualified.index('  self.fixups={}')]
ns={};exec(compile(prefix,'unchanged-qualified-LE-v3-page-prefix','exec'),ns);PageLE=ns['LE']
seen=set();hits=[];errors=[];totals=collections.Counter();checked=[]
def literal_scan(b,path,h,region):
 for match in literals.finditer(b):hits.append(dict(path=path,SHA256=h,region=region,offset=hex(match.start()),target=hex(struct.unpack('<I',match.group())[0]),kind='raw_literal'))
for item in rows:
 p=Path(item['path']);b=p.read_bytes();h=hashlib.sha256(b).hexdigest();assert h==item['SHA256'],p
 if h in seen:continue
 seen.add(h);checked.append(dict(path=str(p),SHA256=h));totals['unique_files']+=1;totals['physical_bytes']+=len(b);literal_scan(b,str(p),h,'physical_file')
 if b[:2]!=b'MZ' or len(b)<64:continue
 off=struct.unpack_from('<I',b,60)[0]
 if off+4>len(b):continue
 if b[off:off+2] in [b'LE',b'W3']:
  try:
   for module,head in modules(b):
    le=PageLE(b,head);totals['logical_LE_modules']+=1
    for obj,data in le.buffers.items():totals['logical_LE_bytes']+=len(data);literal_scan(data,str(p),h,f'unrelocated_LE:{module}:{obj}')
  except Exception as e:errors.append(dict(path=str(p),error=repr(e),scope='logical_pages'))
 elif b[off:off+2]==b'W4':errors.append(dict(path=str(p),scope='compressed_W4_not_scanned'))
 elif b[off:off+4]==b'PE\0\0':
  try:
   pe=pefile.PE(data=b,fast_load=True);totals['PE_images']+=1
   for sec in pe.sections:
    if not sec.Characteristics&0x20:continue
    data=sec.get_data();start=pe.OPTIONAL_HEADER.ImageBase+sec.VirtualAddress;totals['PE_CODE_bytes']+=len(data)
    for match in near.finditer(data):
     a=match.start();length=6 if data[a]==0x0f else 5
     if a+length>len(data):continue
     target=(start+a+length+int.from_bytes(data[a+length-4:a+length],'little',signed=True))&0xffffffff
     if inside(target):hits.append(dict(path=str(p),SHA256=h,region='PE_CODE_all_byte_offsets',RVA=hex(sec.VirtualAddress+a),target=hex(target),kind='raw_near_transfer'))
    if any(start-128<=hi and lo<=start+len(data)+128 for lo,hi in ranges):
     for match in short.finditer(data):
      a=match.start()
      if a+2>len(data):continue
      target=(start+a+2+int.from_bytes(data[a+1:a+2],'little',signed=True))&0xffffffff
      if inside(target):hits.append(dict(path=str(p),SHA256=h,region='PE_CODE_all_byte_offsets',RVA=hex(sec.VirtualAddress+a),target=hex(target),kind='raw_short_transfer'))
  except Exception as e:errors.append(dict(path=str(p),error=repr(e),scope='PE'))
audio=[]
for hit in hits:
 if hit['kind']!='raw_literal' or hit['region']!='physical_file':continue
 b=Path(hit['path']).read_bytes()
 if b[:4]!=b'RIFF' or b[8:12]!=b'WAVE':continue
 pos=12;a=int(hit['offset'],16)
 while pos+8<=len(b):
  size=struct.unpack_from('<I',b,pos+4)[0]
  if pos+8+size>len(b):break
  if pos+8<=a<pos+8+size and b[pos:pos+4]==b'data':audio.append(hit);break
  pos+=8+size+(size&1)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'parent_inventory_SHA256':hashlib.sha256((N/'Me-private-Interlocked-cross-module-reference-scan.json').read_bytes()).hexdigest(),
 'new_scope_reason':'Earlier scan covered native entries and helper entries only; this pass examines every byte of the 26 changed native windows, including short branches.',
 'target_ranges_exclusive':[[hex(lo),hex(hi)] for lo,hi in ranges],'target_byte_addresses':len(values),'totals':dict(totals),'inputs':checked,'hits':hits,'audio_sample_coincidences':audio,'exclusions':errors,
 'page_view_implementation':{'qualified_source_SHA256':hashlib.sha256((N/'source/le_readonly_v3.py').read_bytes()).hexdigest(),'prefix_SHA256':hashlib.sha256(prefix.encode()).hexdigest(),
  'object_page_decoder_is_unmodified_prefix':True,'fixups_not_parsed_or_certified_by_this_page_only_scan':True},
 'limits':['Raw transfer matches are not automatically decoded instructions','No computed, split-immediate, generated or external runtime writer closure',
 'Preferred ImageBase only for raw PE branch arithmetic','Corpus plus selected active payloads is not a complete installed-runtime identity inventory'],
 'no_timing_or_accepted_native_test_repeated':True,'global_entry_closure':False,'new_media_or_ISO_writes':False}
p=N/'Me-changed-Interlocked-interior-reference-scan.json';assert not p.exists();p.write_text(json.dumps(out,indent=2));print(json.dumps({'targets':len(values),'totals':dict(totals),'raw_hits':len(hits),'audio_matches':len(audio),'exclusions':len(errors)}))
