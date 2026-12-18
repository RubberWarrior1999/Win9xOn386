"""Read-only isolation checks before the safer independent-copy preparation."""
from pathlib import Path
import sys,os,ctypes,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
rows=[]
for tag in ['me-apps-4','fe-appdata-1']:
 case=E/'windows'/tag;image=case/'disk.img';p=read(f'windows/{tag}/preparation.json');frozen=Path(p['source_snapshot']);assert read(f'windows/{tag}/results.json')['native_shutdown_verified']
 assert not os.path.samefile(image,frozen)and image.stat().st_nlink==1 and image.resolve().is_relative_to((E/'windows').resolve())and not image.resolve().is_relative_to(D.resolve())
 h=k.CreateFileW(str(image),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
 rows.append({'image':str(image),'frozen_base':str(frozen),'same_inode':False,'raw_link_count':1,'exclusive_open_succeeded':True,'prior_native_shutdown_verified':True})
assert not(E/'windows/me-apps-5').exists()and not(E/'windows/fe-appdata-2').exists()
write('integration-round2/private-isolation-preflight.json',{'UTC':now(),'images':rows,'no_hardlinks_in_preparation':True,'checkpoint_copy_limit_bytes':1_000_000,'protected_ISOs_and_bases_written':False,'safer_alternative_to_rejected_shared_link':True})
print(json.dumps(rows,indent=2))
