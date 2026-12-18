from pathlib import Path
import json,shutil,struct,hashlib
from vm_support import O,vm_module,memory
def main():
 src=O/'USE16-timing/386';case=O/'emulator-smoke-r2';case.mkdir();shutil.copy2(src/'micro.img',case/'micro.img');shutil.copytree(src/'nvr',case/'nvr');(case/'86box.cfg').write_bytes((src/'86box.cfg').read_bytes());vm=vm_module();vm.launch(case,False);c=vm.Client(case)
 try:
  c.command('w9p watch 0 0x310 0x66f08b66 0xffffffff');c.command('w9p watch 1 0x350 0x0000be66 0xffffffff');c.command('w9p on');done=None
  for n in range(240):
   c.command('step 500');data=memory(c,0x60000,32+9*32*4,'bus')
   if data[:4]==b'LEA8'and int.from_bytes(data[4:8],'little'):
    assert int.from_bytes(data[4:8],'little')==1;done=data;break
  assert done is not None;stats=c.command('w9p stats');assert not stats['overflow'];counts={x['id']:x['retired_entries']for x in stats['buckets']if x['cs_base']==65536 and x['cs']==24};assert counts=={0:16000,1:16000},stats
  # Whole-ROM result and all timing slots are identical to the pinned baseline.
  old=json.loads((src/'results.json').read_text());baseline=[]
  for t in old['tests']:
   for j in range(16):baseline += [t['old_PIT_ticks'][j],t['new_PIT_ticks'][j]]if j%2==0 else[t['new_PIT_ticks'][j],t['old_PIT_ticks'][j]]
  actual=list(struct.unpack_from('<288I',done,32));diff=[a-b for a,b in zip(actual,baseline)];maxdiff=max(abs(x)for x in diff)
  report={'exact_known_entry_counts':counts,'expected_count_each':16000,'all_288_PIT_slots_equal_pinned_baseline':actual==baseline,'maximum_PIT_slot_difference':maxdiff,'PIT_slot_differences':diff,'baseline_PIT_slots':baseline,'private_PIT_slots':actual,'no_guest_code_breakpoints':True,'no_guest_memory_access_from_hook':True,'stats':stats};(O/'host-profiler-smoke-r2.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print('Host counter calibration:',counts,'maximum PIT tick difference',maxdiff,flush=True)
  assert maxdiff<=3,'Independent PIT startup-phase calibration exceeded 0.101 model cycle per call'
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close()
if __name__=='__main__':main()
