"""Adopt the one paused Me12 VM and resume at phase2, without reboot or replay."""
from pathlib import Path
import sys,json,datetime,time,msvcrt,importlib.util,hashlib,subprocess,textwrap,types,os,ctypes
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210';P=E.parent
sys.path[:0]=[str(S/'source'),str(N/'source'),str(E/'source')]
from resources import require
from process_context_reader import ProcessContextReader,bind_parent_with_context
case=E/'windows/me-system-12';record=json.loads((case/'process.json').read_text())
assert record['pid']==15436 and str(case) in record['args']
assert json.loads((S/'Me12-native-context-binding-qualification.json').read_text())['passed']
assert json.loads((S/'process-context-reader-qualification.json').read_text())['passed']==16
program=(S/'source/Me12-session-program.py').read_text()
header=program[:program.index('queue=json.loads')]
runtime=textwrap.dedent(program[program.index(' def rpc(command):'):program.index(" try:\n  initial=c.command('info')")])
tail=textwrap.dedent(program[program.index('  parent=bind_parent(reader,events(),uid,mail,data,build);cr3='):])
needle=" reboot_initializer_first_index=metadata()['records']";assert tail.count(needle)==1
tail=tail.replace(needle,needle+'\n reader.drop_context(reboot_initializer_first_index)')
resumable=header+'\n'+runtime+'\n'+"mail=RESUME_MAIL;phase=2;data=back.read_phys(mail,4096)\nassert mailmod.header(data,uid,2)\nassert struct.unpack_from('<I',data,24)[0]==0\ntry:\n"+tail
assert 'vm.launch(' not in resumable and 'case,prep=prepare(' not in resumable
compile(resumable,'Me12-existing-instance-phase2-continuation','exec')
if '--run' not in sys.argv:
 print(json.dumps(dict(inspect_only=True,attach_existing_PID=15436,no_launch_or_reset=True,no_phase1_or_basic_replay=True,
                       context_source_SHA256=hashlib.sha256((S/'source/process_context_reader.py').read_bytes()).hexdigest())));raise SystemExit(0)
lock=(S/'.session-coordinator.lock').open('a+b');lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
guardfile=Path(r'C:\Users\user\Downloads\Windows31-RealMode\tools\vm_guard.py')
sp=importlib.util.spec_from_file_location('existing_own_Me12_guard',guardfile);guard=importlib.util.module_from_spec(sp);sp.loader.exec_module(guard)
now=lambda:datetime.datetime.now(datetime.timezone.utc)
def event(kind,**data):
 row=dict(UTC=now().isoformat(),controller_pid=os.getpid(),kind=kind,existing_VM_PID=15436,**data)
 (S/'system-coordinator-state.json').write_text(json.dumps(row,indent=2))
 with (S/'system-coordinator.jsonl').open('a') as f:f.write(json.dumps(row)+'\n')
 print(json.dumps(row),flush=True)
owned=None
try:
 event('existing_Me12_recovery_waiting_for_guard')
 end=now()+datetime.timedelta(minutes=10)
 while now()<end:
  owned=guard.VMGuard();entered=False
  try:
   owned.__enter__();entered=True
   listing=subprocess.check_output(['tasklist','/fo','csv','/nh'],text=True,creationflags=subprocess.CREATE_NO_WINDOW)
   vms=guard.vm_processes_from_tasklist(listing)
   assert any(int(r['pid'])==15436 for r in vms),'Preserved own VM not found; never relaunch automatically'
   foreign=[r for r in vms if int(r['pid'])!=15436]
   if foreign:raise RuntimeError('Foreign VM still active; do not advance ours: '+json.dumps(foreign))
   break
  except (RuntimeError,OSError) as ex:
   if entered:owned.__exit__(None,None,None)
   owned=None;event('existing_Me12_guard_pending',reason=str(ex));time.sleep(5)
 else:raise TimeoutError('Existing VM preserved; shared guard not available for recovery')
 require('Me12-existing-VM-phase2-context-recovery',10_000_000)
 sp=importlib.util.spec_from_file_location('Me12_existing_vm_client',P.parent/'86box-eisa-master-local/vmctl.py');vm=importlib.util.module_from_spec(sp);sp.loader.exec_module(vm)
 c=vm.Client(case);c.sock.setsockopt(__import__('socket').IPPROTO_TCP,__import__('socket').TCP_NODELAY,1)
 def initial_rpc(cmd):
  c.f.write((cmd+'\n').encode());c.f.flush();r=json.loads(c.f.readline());assert r.get('ok'),r;return r
 info=initial_rpc('info');assert info['hard_resets']==1 and info['soft_resets']==0 and info['ms']==116700 and info['paused']
 assert info['cpu_family']=='Am386DX' and info['cpu_hz']==40000000 and info['mem_kb']==32768
 archive=(S/'recovery-evidence-r1').resolve();archive.mkdir(exist_ok=False);root=E.resolve();moved=[]
 for name in ['ordinary-error.json','results.json','interrupted-live-state.json','API-interrupted-certificate.json','API-interrupted.json.zlib','interrupted-current.png']:
  src=(case/name).resolve();dest=(archive/name).resolve();assert src.is_relative_to(root) and dest.is_relative_to(root)
  if src.exists():
   assert not dest.exists();digest=hashlib.sha256(src.read_bytes()).hexdigest();src.rename(dest);assert hashlib.sha256(dest.read_bytes()).hexdigest()==digest
   moved.append(dict(old=str(src),preserved=str(dest),SHA256=digest))
 (archive/'preservation-manifest.json').write_text(json.dumps(moved,indent=2))
 mailmod=types.ModuleType('Me12_signed_mailbox_recovery');sys.modules[mailmod.__name__]=mailmod
 exec(compile((P/'r10d-session/source/mailbox_r10d.py').read_text(),'preserved-signed-mailbox','exec'),mailmod.__dict__)
 build=json.loads((N/'guest-system-r2/build.json').read_text());uid=bytes.fromhex(build['UID'])
 mail=json.loads((case/'mailbox-location.json').read_text())['physical']
 ns=dict(__file__=str(__file__),__name__='Me12_same_instance_recovery',HELD_GUARD=owned,owned=owned,guard=guard,case=case,
         c=c,process=record,build=build,uid=uid,mailmod=mailmod,RESUME_MAIL=mail)
 # Header imports the historical reader; replace only those two bindings with
 # the qualified per-process PDE-aware reader before runtime helper creation.
 exec(compile(header,'same-Me12-declarations','exec'),ns)
 ns['LinearReader']=ProcessContextReader;ns['bind_parent']=bind_parent_with_context
 event('existing_Me12_phase2_recovery_started',guest_ms=info['ms'],reset_counts_unchanged=True,old_failures_preserved=len(moved))
 actual=runtime+'\n'+"mail=RESUME_MAIL;phase=2;data=back.read_phys(mail,4096)\nassert mailmod.header(data,uid,2)\nassert struct.unpack_from('<I',data,24)[0]==0\ntry:\n"+tail
 exec(compile(actual,'Me12-resume-existing-instance-after-basic','exec'),ns)
 event('Me12_recovery_protocol_returned',shutdown=ns.get('shutdown'),failure=ns.get('failure'))
finally:
 if owned is not None:owned.__exit__(None,None,None)
 lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
