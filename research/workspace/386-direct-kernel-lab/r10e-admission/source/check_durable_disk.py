"""Recover the controller result and inspect the now-closed durable trial."""
from common import *
from resources import sample
import sys
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
tag='me-durable-1';case=O/'windows'/tag;prep=read(f'windows/{tag}/preparation.json');boundary=read(f'windows/{tag}/guest-boundary.json');scope=read(f'windows/{tag}/API-trace-scope.json');assert boundary['INF_FlushFileBuffers_return'] and boundary['RegFlushKey_HKLM_return']==0 and boundary['marker_FlushFileBuffers_return'];assert not (case/'results.json').exists()
infos=[x['response'] for l in (case/'automation-requests.jsonl').read_text().splitlines() if (x:=json.loads(l))['command']=='info'];info=infos[-1]
source_ok=sha(prep['source_snapshot'])==prep['source_snapshot_sha256'];assert source_ok
write(f'windows/{tag}/results.json',{'outcome':'INVALID_CONTROLLER_COMMAND_AFTER_SUCCESSFUL_NATIVE_FLUSH','failure':{'command':'w9f off','response':'w9f on | stats','classification':'unsupported optional observer command,notWindows failure'},'UID':prep['run_id'],'info':info,'info_is_last_recorded_pre_failure_not_final':True,'native_flush_proof':boundary,'trace':scope,'native_reboot_verified':False,'window_visible':False,'source_R10d_unchanged':source_ok})
f=fat_class()(case/'disk.img');files=[];reg=None
try:
 for name in ['WINDOWS/INF/OEM0.INF','R10DCIR.INF','R10EF.DRV','R10EF.LOG','WINDOWS/SYSTEM.DAT']:
  data=f.read(name);files.append({'path':name,'present':data is not None,'bytes':len(data) if data else 0,'sha256':hashlib.sha256(data).hexdigest() if data else None})
  if name.endswith('SYSTEM.DAT') and data:reg={'OEM0_inf_string_count':data.lower().count(b'oem0.inf'),'R10DCIR_inf_string_count':data.lower().count(b'r10dcir.inf')}
 inf=f.read('WINDOWS/INF/OEM0.INF');source=f.read('R10DCIR.INF')
finally:f.close()
result={'UTC':now(),'native_flushes_confirmed':True,'native_reboot_not_yet_verified':True,'files':files,'registered_INF_equals_source':inf is not None and inf==source,'registry_string_observations':reg,'source_reference_unchanged':True,'do_not_repeat_install_if_persistence_is_sufficient':True};write('Me-durable-disk-persistence.json',result);sample('durable-disk-checked',True);print(result,flush=True)
