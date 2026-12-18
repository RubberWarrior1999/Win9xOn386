"""Resume metadata checkpointing only; Me11 native trial and its first delta are closed."""
from pathlib import Path
import sys,types,ctypes,json,datetime,hashlib
E=Path(__file__).resolve().parents[2];R=E/'integration-round2'
sys.path.insert(0,str(E/'source'));from common import *
from resources import require
uid='b6c909e32ffb44c78c293b3b318f5d7a'
result=read('windows/me-apps-11/results.json');journal=read('integration-round2/Me11-final-native-journal.json')
assert result['UID']==journal['UID']==uid and result['native_shutdown_verified'] and result['failure'] is None
assert journal['game_exit_code']==0 and journal['errors']==0
first=read('windows/me-apps-11/disk-checkpoint-closed.json');assert first['native_guest_shutdown'] and first['reconstruction_byte_for_byte_verified']
case=E/'windows/fe-appdata-8';image=case/'disk.img';assert image.stat().st_nlink==1
assert not(case/'results.json').exists() and not(case/'disk-checkpoint.json').exists() and not(case/'disk-checkpoint.zlibdelta').exists()
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
h=k.CreateFileW(str(image),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
write('integration-round2/Me11-checkpoint-completion-recovery.json',{'UTC':now(),'UID':uid,'cause':'Custom FPS controller wrote the primary native result but omitted data-volume results.json required by the shared compactor. Primary Me11 delta and journal already verified; do not replay them.','native_Windows_failure':False,'native_FPS_data_affected':False,'only_remaining_action':'Write truthful data-volume provenance and compact data8, no VM launch or disk restoration.'})
write('windows/fe-appdata-8/results.json',{'UTC':now(),'UID':uid,'role':'Data volume in the same Me11 VM, not an FE boot or functional validation','same_VM_result':'windows/me-apps-11/results.json','same_VM_result_SHA256':sha(E/'windows/me-apps-11/results.json'),'native_shutdown_verified':True,'FE_functional_validation':False,'no_FE_Windows_optimization':True})
require('Me11-resume-data8-exact-checkpoint',40_000_000)
m=types.ModuleType('Me11_data_verified_delta');exec(compile((D/'source/disk_delta.py').read_text(),'same-64KB-full-reconstruction-verifier','exec'),m.__dict__)
m.compact('fe-appdata-8',False);cp=read('windows/fe-appdata-8/disk-checkpoint.json')
cp.update(UID=uid,native_guest_shutdown=True,normal_application_process_exit=True,game_exit_code=0,exit_method='Original Esc key',observed_close_dialogs=journal['observed_close_dialogs'],no_EndTask_or_host_kill=True,filesystem_consistency_not_certified=True,raw_released=False,role='Data volume in Me11, not FE functional validation',restore_policy='Reconstruct only this current private checkpoint from its exact frozen base and verified delta when needed; no historical media regeneration.')
write('windows/fe-appdata-8/disk-checkpoint.json',cp)
(case/'disk-checkpoint-closed.json').open('xb').write((case/'disk-checkpoint.json').read_bytes())
print('Data8 exact reconstruction verified; no native experiment repeated.')
