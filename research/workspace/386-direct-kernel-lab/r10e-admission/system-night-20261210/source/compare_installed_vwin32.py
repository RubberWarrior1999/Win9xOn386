"""Closed Me11 disk, read-only W4 decode, all VWIN32 object payloads compared.
No full decompressed VMM32 file is created, and no runtime base is guessed.
"""
from pathlib import Path
import sys,hashlib,json,datetime,struct
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent
sys.path[:0]=[str(E/'source'),str(P/'r10b-sign-hybrid-audit/source'),str(N/'source')]
from resources import require
from vm_support import fat_class
from le_readonly_v2 import LE
require('Me11-readonly-installed-VWIN32-identity',8_000_000)
source=(E/'source/extract_vmm32.py').read_text()
prefix=source[:source.index("v=next(x for x in directory")]
needle="f=fat_class()(D/'windows/fe-A3/disk.img')";assert prefix.count(needle)==1
prefix=prefix.replace(needle,"f=fat_class()(E/'windows/me-apps-11/disk.img')")
ns={'__name__':'readonly_Me11_W4_objects','E':E};exec(compile(prefix,'preserved-bounded-W4-reader-Me11','exec'),ns)
w3=ns['w3'];v=next(r for r in ns['directory'] if r['name'].upper()=='VWIN32');h=v['LE_header']
u=lambda off:struct.unpack_from('<I',w3,h+off)[0]
count=u(0x44);ot=h+u(0x40);pt=h+u(0x48);dp=u(0x80);ps=u(0x28);assert ps==4096
stock=next((P/'full-audit/stock/me').glob('*/vwin32.vxd'));original=stock.read_bytes();le=LE(original)
assert len(le.objects)==count
rows=[]
for j in range(count):
 size,base,flags,index,np,_=struct.unpack_from('<6I',w3,ot+24*j);payload=bytearray()
 for k in range(np):
  pos=pt+4*(index-1+k);pn=int.from_bytes(w3[pos:pos+3],'big');kind=w3[pos+3]
  n=min(ps,max(0,size-k*ps))
  if kind==0:
   assert pn>0;start=dp+(pn-1)*ps;chunk=w3[start:start+n];assert len(chunk)==n
  elif kind in [2,3]:chunk=bytes(n)
  else:raise ValueError(('page kind',j,k,kind))
  payload.extend(chunk)
 assert len(payload)<=size;payload.extend(bytes(size-len(payload)));payload=bytes(payload)
 comparison=le.buffers[j+1]
 rows.append({'object':j+1,'size':size,'flags':hex(flags),'file_relative_base':hex(base),
  'installed_payload_SHA256':hashlib.sha256(payload).hexdigest(),
  'stock_payload_SHA256':hashlib.sha256(comparison).hexdigest(),
  'bytes_equal':payload==comparison,'stock_size':len(comparison)})
assert all(r['bytes_equal'] for r in rows),rows
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'source':'Me11 closed private disk, opened read-only',
 'Me11_target_disk_SHA256':'9bdc8222225f5de2e3442fbe3261bd4f1516eda99e326c563d7c39bec1152f24',
 'disk_identity_already_verified_by':'baseline-verification.json',
 'installed_VMM32_SHA256':hashlib.sha256(ns['raw']).hexdigest(),
 'reconstructed_in_memory_W3_SHA256':hashlib.sha256(w3).hexdigest(),
 'stock_source':str(stock),'stock_SHA256':hashlib.sha256(original).hexdigest(),
 'VWIN32':v,'objects':rows,'all_object_payloads_byte_equal':True,
 'runtime_relocation_bases_not_inferred':True,'full_W3_saved':False,
 'certificate_scope':'Object payload bytes including zero-filled virtual tails, not fixup-table or live-code identity.',
 'Windows_or_ISO_modified':False}
(N/'Me11-installed-VWIN32-identity.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps({'objects_equal':len(rows),'VMM32_SHA256':r['installed_VMM32_SHA256']}))
