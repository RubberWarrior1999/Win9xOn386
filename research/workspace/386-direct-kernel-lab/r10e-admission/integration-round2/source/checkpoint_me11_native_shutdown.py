"""Preserve the Am386 test after native shutdown, without copying entire images."""
from pathlib import Path
import sys,types,ctypes,struct,zlib
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require
sys.path.insert(0,str(B/'source'))
from vm_support import fat_class
R=E/'integration-round2';uid='b6c909e32ffb44c78c293b3b318f5d7a'
result=read('windows/me-apps-11/results.json')
assert result['UID']==uid and result['native_shutdown_verified'] and result['failure'] is None
assert sha(E/'windows/me-apps-11/final.png')==read('Me-native-shutdown-reference.json')['screenshot_sha256']
escape=read('windows/me-apps-11/native-Esc-exit-request.json');assert escape['UID']==uid and escape['original_Esc_key_sent']
api=read('windows/me-apps-11/API-final.json');assert api['UID']==uid
dialogs=[{'index':x['index'],'id':x['id'],'entry_ms':x['entry_ms'],'return_ms':x['return_ms'],'caption':x['s1'],'text':x['s0']} for x in api['records'] if x['id'] in [0,3] and x['entry_ms']>=escape['before_emu_ms']]
k=ctypes.windll.kernel32
k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p]
k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
for tag in ['me-apps-11','fe-appdata-8']:
 image=E/'windows'/tag/'disk.img';assert image.stat().st_nlink==1
 h=k.CreateFileW(str(image),0x80000000,0,None,3,0,None)
 assert h!=ctypes.c_void_p(-1).value,('Disk still owned; do not checkpoint',tag)
 k.CloseHandle(h);assert not(E/'windows'/tag/'disk-checkpoint.json').exists()
assert not(R/'Me11-final-native-journal.json').exists()
f=fat_class()(E/'windows/me-apps-11/disk.img')
try:
 journal=f.read('R10A51.BIN');assert len(journal)==65536 and journal[16:32].hex()==uid
 words=struct.unpack('<16384I',journal);assert words[0]==0x10e2da7a and words[1]<2040
 records=[list(words[64+8*i:72+8*i]) for i in range(words[1])]
 exits=[r for r in records if r[0]==95];assert len(exits)==1
 protected={};prep=read('windows/me-apps-11/preparation.json')
 for module,meta in prep['modules'].items():
  digest=hashlib.sha256(f.read('WINDOWS/SYSTEM/'+module)).hexdigest()
  assert digest==meta['profile_sha256'];protected[module]=digest
 helper=f.read('R10EUX.EXE');assert hashlib.sha256(helper).hexdigest()==prep['benchmark_sha256']
finally:f.close()
f=fat_class()(E/'windows/fe-appdata-8/disk.img')
try:
 game=f.read('R10ESC/CHAVES.EXE');assert hashlib.sha256(game).hexdigest()=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8'
finally:f.close()
packed=zlib.compress(journal,9);assert zlib.decompress(packed)==journal
(R/'Me11-final-native-journal.zlib').open('xb').write(packed)
status=exits[0][1];exit_code=status if status!=259 else None
no_observed_error=status==0 and not dialogs and api['metadata']['dropped']==0
write('integration-round2/Me11-final-native-journal.json',{'UTC':now(),'UID':uid,'journal_SHA256':hashlib.sha256(journal).hexdigest(),'journal_bytes':len(journal),'compressed_SHA256':hashlib.sha256(packed).hexdigest(),'errors':words[2],'records':records,'native_GetExitCodeProcess_value':status,'game_exit_code':exit_code,'game_process_exited_before_OS_shutdown':status!=259,'native_Windows_shutdown_verified':True,'exit_method':'Original Esc key, no game binary patch','observed_close_dialogs':dialogs,'no_observed_exit_error_with_uncensored_API':no_observed_error,'no_EndTask_or_host_kill':True,'Windows_module_hashes_preserved':protected,'native_helper_SHA256':hashlib.sha256(helper).hexdigest(),'original_game_SHA256':hashlib.sha256(game).hexdigest(),'native_display_and_memory_snapshots':[r for r in records if r[0] in [150,151,152,153,155]],'stage136_scope':'After the manually observed game exit and before OS shutdown, not an in-fight memory measurement'})
for tag in ['me-apps-11','fe-appdata-8']:
 require('Me11-byte-exact-checkpoint-'+tag,40_000_000)
 m=types.ModuleType('Me11_verified_delta')
 exec(compile((D/'source/disk_delta.py').read_text(),'original-64KB-delta-full-reconstruction-check','exec'),m.__dict__)
 m.compact(tag,False);cp=read(f'windows/{tag}/disk-checkpoint.json')
 cp.update(UID=uid,native_guest_shutdown=True,normal_application_process_exit=status!=259,game_exit_code=exit_code,exit_method='Original Esc key',observed_close_dialogs=dialogs,no_observed_exit_error_with_uncensored_API=no_observed_error,no_EndTask_or_host_kill=True,filesystem_consistency_not_certified=True,raw_released=False,role='Am386 Me game test' if tag.startswith('me-') else 'Data volume in Me; not FE functional validation',restore_policy='Reconstruct only this current private R10e checkpoint from its exact frozen base and verified delta when needed; no historical ISO or disk regeneration.',recovery_requires_native_filesystem_checks=False)
 write(f'windows/{tag}/disk-checkpoint.json',cp)
 (E/'windows'/tag/'disk-checkpoint-closed.json').open('xb').write((E/'windows'/tag/'disk-checkpoint.json').read_bytes())
print('Me11/data7 exact reconstructions verified; native shutdown yes; process status',status,'; observed close dialogs',len(dialogs),flush=True)
