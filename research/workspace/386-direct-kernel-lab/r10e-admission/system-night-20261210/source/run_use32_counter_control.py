"""One fresh bare PIT control, only callable inside the existing owned VM guard."""
from pathlib import Path
import json,hashlib,time,ctypes
N=Path(__file__).resolve().parents[1]
def run_control(owned,guard):
 assert owned is not None
 build=json.loads((N/'emulator-use32-counters/build.json').read_text())
 exe=Path(build['exe']);assert hashlib.sha256(exe.read_bytes()).hexdigest()==build['exe_SHA256']
 case=N/'observer-USE32-positive-control/386';certificate=case/'counter-positive-control.json'
 if certificate.exists():
  data=json.loads(certificate.read_text());assert data['passed'] and data['EXE_SHA256']==build['exe_SHA256']
  assert (case/'results.json').exists(),'do not reuse partial control'
  guard.assert_host_vm_available();return data
 assert not case.exists(),'unfinished bare control must be diagnosed, never duplicated'
 guard.assert_host_vm_available()
 s=(N/'source/generated_flags_pit.py').read_text()
 assert s.count("case=O/'timing-FLAGS-r1'/cpu")==1
 s=s.replace("case=O/'timing-FLAGS-r1'/cpu","case=O/'observer-USE32-positive-control'/cpu")
 needle="info=c.command('info');assert abs(info['cpu_hz']-hz)<2,info";assert s.count(needle)==1
 s=s.replace(needle,needle+"\n c.command('w9p reset');c.command(f'w9p watch 0 {DEST} 156 255');c.command('w9p on')")
 needle="    result={'cpu':cpu";assert s.count(needle)==1
 check='''    counter=c.command('w9p stats')
    expected_counter=sum(bytes.fromhex(raw).startswith(b'\\x9c') for _,old,new,_ in PAIRS for raw in [old,new])
    expected_counter+=sum(2+ITER*x['unroll'] for x in slots if bytes.fromhex(PAIRS[[p[0] for p in PAIRS].index(x['case'])][1+x['variant']]).startswith(b'\\x9c'))
    buckets=counter['buckets'];passed=(counter['overflow']==0 and len(buckets)==1 and buckets[0]['id']==0 and buckets[0]['cs']==8 and buckets[0]['cs_base']==0 and buckets[0]['retired_entries']==expected_counter and buckets[0]['aborted_opcode_attempts']==0)
    (case/'counter-positive-control.json').write_text(json.dumps({'EXE_SHA256':PINNED_EXE_SHA256,'expected_retired_entries':expected_counter,'actual':counter,'passed':passed,'USE32_real_emulator':True,'no_guest_or_CPU_model_changes':True},indent=2))
    assert passed,('USE32 native counter positive control failed',counter,expected_counter)
'''
 s=s.replace(needle,check+needle)
 # Definitions only. Original __main__ guard stays untriggered.
 ns={'__name__':'private_counter_control','__file__':str(__file__)};exec(compile(s,'fresh-bare-USE32-counter-control','exec'),ns)
 ns['PINNED_EXE']=exe;ns['PINNED_EXE_SHA256']=build['exe_SHA256']
 ns['run_common']('386')
 assert certificate.exists() and (case/'results.json').exists()
 data=json.loads(certificate.read_text());assert data['passed']
 # A normal quit may take a moment to finish; no process kill or reset.
 end=time.monotonic()+30
 while time.monotonic()<end:
  try:guard.assert_host_vm_available();return data
  except Exception:
   time.sleep(1)
 guard.assert_host_vm_available();return data
if __name__=='__main__':raise RuntimeError('Use sole guarded system controller; no independent VM launch.')
