"""Actual FE interfaces and memory surfaces; no Explorer or SE inference."""
from pathlib import Path
import sys,struct,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
case=E/'windows/fe-r10e-dx1';prep=read('windows/fe-r10e-dx1/preparation.json');result=read('windows/fe-r10e-dx1/results.json');uid=bytes.fromhex(prep['run_id']);f=fat_class()(case/'disk.img')
try:
 raw=f.read('R10UX1.BIN');assert raw and len(raw)==65536 and raw[16:32]==uid
 magic,n,errors,boot=struct.unpack_from('<4I',raw);assert magic==0x10e0da7a and boot==1
 rows=[list(struct.unpack_from('<8I',raw,256+32*j))for j in range(n)];kind=collections.defaultdict(list)
 for r in rows:kind[r[0]].append(r[1:])
 inventory=read('integration-round1/installed-DirectX-components.json')['98fe']['components'];providers=[]
 for name in ['DDRAW.DLL','DSOUND.DLL','DINPUT.DLL']:
  data=f.read('WINDOWS/SYSTEM/'+name);expected=next(r['sha256']for r in inventory if r['guest_path'].endswith('/'+name));providers.append({'name':name,'sha256':hashlib.sha256(data).hexdigest(),'matches_installed_reference':hashlib.sha256(data).hexdigest()==expected,'root_override':bool(f.read(name)),'Windows_directory_override':bool(f.read('WINDOWS/'+name))})
finally:f.close()
def hr(x):return '0x'+format(x,'08X')
out={'UTC':now(),'UID':uid.hex(),'case':'fe-r10e-dx1','native_errors':errors,'display_caps':kind[11],'DirectDrawCreate':[{'selection':r[0],'HRESULT':hr(r[1]),'object_nonnull':bool(r[2])}for r in kind[33]],'IDirectDraw4_QueryInterface':[{'selection':r[0],'HRESULT':hr(r[1]),'interface_nonnull':bool(r[2])}for r in kind[34]],'surface_create_outcomes':[{'selection':r[0],'bpp':r[1],'width':r[2],'height':r[3],'HRESULT':hr(r[4])}for r in kind[50]],'successful_memory_blits':sum(r[4]==0 and r[5]==0 and r[6]>0 for r in kind[51]),'verified_memory_pixels':sum(r[6]for r in kind[51]if r[4]==0 and r[5]==0),'memory_mismatch_bytes':sum(r[5]for r in kind[51]),'palette':kind[37],'primary_single_fill':kind[39],'primary_presentation_contrast_not_measured':True,'DirectSoundCreate':[{'HRESULT':hr(r[2]),'object_nonnull':bool(r[3])}for r in kind[60]],'DirectInputCreateA':[{'HRESULT':hr(r[2]),'object_nonnull':bool(r[3])}for r in kind[62]],'keyboard_capabilities':kind[64],'provider_identity':providers,'native_shutdown_verified':result['native_shutdown_verified'],'native_report_sha256':hashlib.sha256(raw).hexdigest(),'SE_runtime_validation':False,'Windows_binary_optimizations_installed':0,'rows':rows}
comp=zlib.compress(raw,9);assert zlib.decompress(comp)==raw;(case/'native-DX-report.zlib').write_bytes(comp)
write('integration-round1/FE-native-DirectX-validation.json',out)
print(json.dumps({k:v for k,v in out.items()if k not in['rows','surface_create_outcomes','provider_identity']},indent=2),flush=True)
