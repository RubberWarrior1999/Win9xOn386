"""Restore two documented display configuration lines in one closed private disk.

No binary, registry, ISO, PTE or driver code is modified. The previous complete
state must already have an independently verified delta checkpoint.
"""
from common import *
import sys,re,ctypes,struct
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
tag=sys.argv[1];assert tag=='me-graphics-3'
case=O/'windows'/tag;prep=read(f'windows/{tag}/preparation.json');cp=Path(prep['reused_verified_checkpoint']);meta=json.loads(cp.read_text());assert meta['reconstruction_byte_for_byte_verified']
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
h=k.CreateFileW(str(case/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value,'VM must be closed';k.CloseHandle(h)
f=fat_class()(case/'disk.img',True)
try:
 old_benchmark=f.read('BENCH.EXE');assert hashlib.sha256(old_benchmark).hexdigest()==prep['benchmark_sha256']
 raw=bytearray((O/'guest-expanded-pixels/BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];tab=pe+24+struct.unpack_from('<H',raw,pe+20)[0]
 section=next(tab+40*i for i in range(struct.unpack_from('<H',raw,pe+6)[0]) if raw[tab+40*i:tab+40*i+8].rstrip(b'\0')==b'.data');at=struct.unpack_from('<I',raw,section+20)[0]
 assert raw[at+0x3c0:at+0x3e0]==bytes(32);raw[at+0x3c0:at+0x3d0]=bytes.fromhex(prep['run_id']);f.write('BENCH.EXE',raw);assert f.read('BENCH.EXE')==raw
 prep['benchmark_sha256']=hashlib.sha256(raw).hexdigest()
 original=f.read('WINDOWS/SYSTEM.INI');assert original
 before_system=f.read('WINDOWS/SYSTEM.DAT');changed=original;edits=[]
 for section,line in [('boot','display.drv=pnpdrvr.drv'),('386Enh','display=*vdd')]:
  pattern=rb'(?im)^\['+section.encode()+rb'\](\r*\n)';matches=list(re.finditer(pattern,changed));assert len(matches)==1
  match=matches[0];end=changed.find(b'\n[',match.end());body=changed[match.end():end if end>=0 else len(changed)]
  key=line.split('=')[0].encode();assert not re.search(rb'(?im)^'+re.escape(key)+rb'\s*=',body),'Do not overwrite an existing selection'
  newline=match.group(1);changed=changed[:match.end()]+line.encode()+newline+changed[match.end():];edits.append({'section':section,'line':line})
 f.write('WINDOWS/SYSTEM.INI',changed);assert f.read('WINDOWS/SYSTEM.INI')==changed and f.read('WINDOWS/SYSTEM.DAT')==before_system
finally:f.close()
result={'UTC':now(),'UID':prep['run_id'],'edits':edits,'original_INI_sha256':hashlib.sha256(original).hexdigest(),'new_INI_sha256':hashlib.sha256(changed).hexdigest(),'original_complete_disk_checkpoint':str(cp),'SYSTEM_DAT_unchanged':True,'no_Windows_binary_or_ISO_change':True,'own_benchmark_refinement':'Existing fresh UID retained; reject wrong display dimensions before drawing.','own_benchmark_sha256':prep['benchmark_sha256'],'configuration_hypothesis_not_yet_runtime_certified':True,'sources':['https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/140/441.HTM','https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/273/738.HTM']}
write(f'windows/{tag}/PNP-activation-change.json',result);prep['initial_HDD_sha256']=sha(case/'disk.img');write(f'windows/{tag}/preparation.json',prep);print(result,flush=True)
