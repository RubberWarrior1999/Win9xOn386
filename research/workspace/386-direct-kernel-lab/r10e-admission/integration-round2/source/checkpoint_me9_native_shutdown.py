"""Preserve closed Me9 bytes and native exit evidence without cloning disks."""
from pathlib import Path
import sys,types,ctypes,struct,zlib
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require
sys.path.insert(0,str(B/'source'))
from vm_support import fat_class
R=E/'integration-round2';uid='28ffbfc002255206c5ab3a71abba01c7'
result=read('windows/me-apps-9/results.json')
assert result['UID']==uid and result['native_shutdown_verified'] and result['failure'] is None
assert sha(E/'windows/me-apps-9/final.png')==read('Me-native-shutdown-reference.json')['screenshot_sha256']
k=ctypes.windll.kernel32
k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p]
k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
for tag in ['me-apps-9','fe-appdata-6']:
 image=E/'windows'/tag/'disk.img';assert image.stat().st_nlink==1
 h=k.CreateFileW(str(image),0x80000000,0,None,3,0,None)
 assert h!=ctypes.c_void_p(-1).value,('Disk still owned; do not checkpoint',tag)
 k.CloseHandle(h)
 assert not(E/'windows'/tag/'disk-checkpoint.json').exists()
assert not(R/'Me9-final-native-journal.json').exists()
f=fat_class()(E/'windows/me-apps-9/disk.img')
try:
 journal=f.read('R10A51.BIN');assert len(journal)==65536 and journal[16:32].hex()==uid
 words=struct.unpack('<16384I',journal);assert words[0]==0x10e2da7a and words[1]<2040
 records=[list(words[64+8*i:72+8*i]) for i in range(words[1])]
 exits=[r for r in records if r[0]==95];assert len(exits)==1
 protected={}
 prep=read('windows/me-apps-9/preparation.json')
 for module,meta in prep['modules'].items():
  content=f.read('WINDOWS/SYSTEM/'+module)
  digest=hashlib.sha256(content).hexdigest();assert digest==meta['profile_sha256'];protected[module]=digest
 helper=f.read('R10EUX.EXE');assert hashlib.sha256(helper).hexdigest()==prep['benchmark_sha256']
finally:f.close()
f=fat_class()(E/'windows/fe-appdata-6/disk.img')
try:
 game=f.read('R10ESC/CHAVES.EXE');assert hashlib.sha256(game).hexdigest()=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8'
finally:f.close()
packed=zlib.compress(journal,9);assert zlib.decompress(packed)==journal
(R/'Me9-final-native-journal.zlib').open('xb').write(packed)
status=exits[0][1];exit_code=status if status!=259 else None
write('integration-round2/Me9-final-native-journal.json',{'UTC':now(),'UID':uid,'journal_SHA256':hashlib.sha256(journal).hexdigest(),'journal_bytes':len(journal),'compressed_SHA256':hashlib.sha256(packed).hexdigest(),'errors':words[2],'records':records,'native_GetExitCodeProcess_value':status,'game_exit_code':exit_code,'game_process_exited_before_OS_shutdown':status!=259,'native_Windows_shutdown_verified':True,'application_close_error_observed':True,'error_free_application_exit':False,'no_EndTask_or_host_kill':True,'Windows_module_hashes_preserved':protected,'native_helper_SHA256':hashlib.sha256(helper).hexdigest(),'original_game_SHA256':hashlib.sha256(game).hexdigest()})
for tag in ['me-apps-9','fe-appdata-6']:
 require('Me9-byte-exact-checkpoint-'+tag,40_000_000)
 m=types.ModuleType('Me9_verified_delta')
 exec(compile((D/'source/disk_delta.py').read_text(),'original-64KB-delta-with-full-reconstruction-check','exec'),m.__dict__)
 m.compact(tag,False)
 cp=read(f'windows/{tag}/disk-checkpoint.json')
 cp.update(UID=uid,native_guest_shutdown=True,normal_application_process_exit=status!=259,game_exit_code=exit_code,application_close_error_observed=True,error_free_application_exit=False,no_EndTask_or_host_kill=True,filesystem_consistency_not_certified=True,raw_released=False,role='Me game test' if tag.startswith('me-') else 'Data volume in Me; not FE functional validation',restore_policy='Reconstruct only this current private R10e checkpoint from its exact frozen base and verified delta when needed; no historical ISO or disk regeneration.',recovery_requires_native_filesystem_checks=False)
 write(f'windows/{tag}/disk-checkpoint.json',cp)
print('Me9/data6 exact reconstructions verified; native shutdown yes; native process status',status,'; original close dialog retained.',flush=True)
