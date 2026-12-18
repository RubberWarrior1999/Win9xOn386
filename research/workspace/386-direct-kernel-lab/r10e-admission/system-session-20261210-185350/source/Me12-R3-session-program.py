assert 'HELD_GUARD' in globals(),'Use the sole new-session coordinator, not a direct launch'
"""One guarded, offscreen non-game Me baseline. --inspect never mutates a disk.

Run only after the existing PIT coordinator exits. A failure preserves the
paused private VM and its evidence; no host kill, reset or PTE repair.
"""
from pathlib import Path
import sys,json,os,time,socket,types,hashlib,struct,zlib,datetime,importlib.util,traceback,ctypes
S=Path(__file__).resolve().parents[1];N=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10e-admission\\system-night-20261210');E=N.parent;P=E.parent;D=P.parent
sys.path[:0]=[str(S/'source'),str(N/'source'),str(E/'source')]
from resources import require,sample
from system_profile_runtime import LinearReader,bind_parent,bind_kernel32,bind_vwin32,arm,record_interpretation
from prepare_me12_r3 import prepare
from process_context_reader import ProcessContextReader as LinearReader,bind_parent_with_context as bind_parent
def now():return datetime.datetime.now(datetime.timezone.utc)
def sha(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def write(p,r):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(r,indent=2),encoding='utf-8');os.replace(t,p)
def read_only_nmi_snapshot(label,cr3):
 from live_nmi_snapshot import capture
 try:
  data=capture(reader,cr3)
  write(case/(label+'.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'snapshot':data,
   'native_NMI_or_handler_write':False,'read_only':True})
 except (AssertionError,ValueError) as ex:
  write(case/(label+'-instrument-negative.json'),{'UTC':now().isoformat(),'UID':uid.hex(),
   'reason':str(ex),'classification':'NMI binding not certified; not Windows failure',
   'no_automatic_handler_repair_or_NMI_injection':True})

def save_initializer_observation(label,cr3,first_index=0):
 from early_initializer_observer import capture
 rows=[r for r in events() if r['id']==30 and r['index']>=first_index]
 result=capture(reader,cr3,rows)
 write(case/(label+'.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'observation':result,'raw_records':rows})
 rpc('eapi target 30 0 0 -1 -1 -1')

def save_vwin32_observation(label,cr3,vbound=None):
 from vwin32_indirect_snapshot import capture
 try:
  live=vbound if vbound is not None else bind_vwin32(reader,cr3)
  data=capture(reader,cr3,live)
  write(case/(label+'.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'snapshot':data,'fresh_VWIN32_binding':live if vbound is None else None})
 except (AssertionError,ValueError) as ex:
  write(case/(label+'-instrument-negative.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'reason':str(ex),'read_only':True,'not_Windows_failure':True})

def alive(pid):
 from ctypes import wintypes
 k=ctypes.windll.kernel32;k.OpenProcess.restype=wintypes.HANDLE;k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD]
 k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
 h=k.OpenProcess(0x1000,False,pid)
 if not h:return False
 try:
  code=wintypes.DWORD();assert k.GetExitCodeProcess(h,ctypes.byref(code));return code.value==259
 finally:k.CloseHandle(h)
def get_session():return json.loads((S/'SESSION.json').read_text())
session=get_session();closing=datetime.datetime.fromisoformat(session['closing_window_UTC']);deadline=datetime.datetime.fromisoformat(session['deadline_UTC'])
queue=json.loads((N/'FLAGS-PIT-queue-state.json').read_text())
inspection={'UTC':now().isoformat(),'PIT_queue':queue,'new_controller_started':False,'new_VM_started':False,
 'remaining_seconds_before_closeout':(closing-now()).total_seconds(),
 'minimum_start_budget_seconds':9000,'private_RAW_reuse_only':True}
if sys.argv[1:]==['--inspect']:
 print(json.dumps(inspection));raise SystemExit(0)
assert sys.argv[1:]==['--run'],'Use --inspect or explicitly --run.'
assert queue['kind']=='queue_finished'
assert json.loads((N/'component-PIT-coordinator-closed.json').read_text())['observed_tool_exit_code']==0,'Previous native coordinator must be certified closed'
assert now()+datetime.timedelta(seconds=9000)<closing,'Too little window for two native boots; continue offline.'
guardpath=Path(r'C:\Users\user\Downloads\Windows31-RealMode\tools\vm_guard.py')
sp=importlib.util.spec_from_file_location('original_shared_guard_system',guardpath);guard=importlib.util.module_from_spec(sp);sp.loader.exec_module(guard)
with __import__('contextlib').nullcontext(HELD_GUARD) as owned:
 guard.assert_host_vm_available()
 from run_use32_counter_control import run_control
 run_control(owned,guard)
 guard.assert_host_vm_available()
 assert now()+datetime.timedelta(seconds=9000)<closing,'Native control consumed minimum boot budget'
 case,prep=prepare(owned,guard);uid=bytes.fromhex(prep['UID']);build=json.loads((S/'guest-system-r3/build.json').read_text())
 assert not(case/'run-started.json').exists()
 manifest=json.loads((N/'emulator-use32-counters/build.json').read_text());exe=Path(manifest['exe']);assert sha(exe)==manifest['exe_SHA256']
 vm=types.ModuleType('system_private_vm');vm.__file__=str(D/'86box-eisa-master-local/vmctl.py')
 text=Path(vm.__file__).read_text()
 for old,new in [("str(R/'roms')",'str(Path('+repr(str(D/'winme-386-audit/emulator70/roms'))+'))'),
  ("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(exe))+')'),
  ('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS'),
  ("'Tyan S1437 EISA master test'","'Me12 native system baseline offscreen'"),
  ('env=os.environ.copy()', 'env=os.environ.copy();env["PATH"]='+repr(str(P/'r10d-session/emulator/app')+';')+'+env.get("PATH","");env["QT_PLUGIN_PATH"]='+repr(str(P/'r10d-session/emulator/app/plugins')))]:
  assert text.count(old)==1; text=text.replace(old,new)
 exec(compile(text,vm.__file__,'exec'),vm.__dict__)
 mailmod=types.ModuleType('preserved_signed_system_mailbox');sys.modules[mailmod.__name__]=mailmod
 exec(compile((P/'r10d-session/source/mailbox_r10d.py').read_text(),'preserved-signed-mailbox','exec'),mailmod.__dict__)
 started={'UTC':now().isoformat(),'UID':uid.hex(),'controller_pid':os.getpid(),'controller_SHA256':sha(Path(__file__)),
  'offscreen':True,'pinned_emulator_SHA256':sha(exe),'one_controller':True,'one_VM':True,
  'games_or_FPS_tests':False,'Windows_optimization_installed':False,'ISO_modified':False}
 write(case/'run-started.json',started)
 guard.assert_host_vm_available()
 try:
  process=vm.launch(case,visible=False)
  c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
 except Exception as ex:
  write(case/'launch-instrument-error.json',{'UTC':now().isoformat(),'UID':uid.hex(),
   'error':repr(ex),'traceback':traceback.format_exc(),
   'process_record':json.loads((case/'process.json').read_text()) if (case/'process.json').exists() else None,
   'no_automatic_relaunch_or_host_kill':True,'native_Windows_failure_not_inferred':True})
  raise
 def rpc(command):
  c.f.write((command+'\n').encode());c.f.flush();answer=json.loads(c.f.readline());assert answer.get('ok'),answer;return answer
 class Back:
  def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
  def step(self,ms):return c.command(f'step {ms}')
 back=Back();reader=LinearReader(back);loc=mailmod.Locator(back,uid);mail=None;phase=0;rows=[];intervals=[];targets=[]
 parent=None;shutdown=False;failure=None;start=time.monotonic();last_progress=0;steps=0
 def metadata():
  meta=rpc('eapi metadata');assert meta['dropped']==0,('instrument capacity loss, not Windows failure',meta)
  if meta['records']>6500:
   for t in targets:rpc(f"eapi target {t['id']} 0 {t['argc']} -1 -1 -1")
   write(case/'profiling-capacity-censored.json',{'UTC':now().isoformat(),'UID':uid.hex(),'metadata':meta,'future_entries_disabled_with_pending_argc_preserved':True})
  return meta
 def progress(label):
  write(case/'progress-state.json',{'UTC':now().isoformat(),'UID':uid.hex(),'phase':phase,'label':label,
   'info':c.command('info'),'API':metadata(),'host_elapsed_seconds':time.monotonic()-start,
   'VM_PID':process['pid'],'controller_pid':os.getpid()})
 def step(ms=200):
  global steps,last_progress
  answer=back.step(ms);steps+=1
  if steps%20==0:
   metadata()
   for name in ['86box.log','process-output.log']:
    f=case/name
    assert not f.exists() or f.stat().st_size<32_000_000,('bounded log reached limit, pause not truncate',name)
  if time.monotonic()-last_progress>60:
   progress('advancing');last_progress=time.monotonic();require('Me12-bounded-live-workload',5_000_000)
   print(json.dumps({'UTC':now().isoformat(),'Me12_phase':phase,'API':metadata()}),flush=True)
  return answer
 def screen(name):c.command('screenshot '+str(case/(name+'.png')))
 def events():
  meta=metadata();allrows=[]
  for a in range(0,meta['records'],16):allrows+=rpc(f'eapi records {a} 16')['records']
  assert len(allrows)==meta['records'];return allrows
 def wait_ready(p,host_seconds):
  global mail,phase
  phase=p;end=min(time.monotonic()+host_seconds,time.monotonic()+max(0,(closing-now()).total_seconds()-600))
  while time.monotonic()<end:
   if mail is not None:
    h=loc.valid(mail,p)
    if h:
     step(100);h2=loc.valid(mail,p)
     if h2 and h2.cookie==h.cookie and h2.heartbeat!=h.heartbeat:break
   elif steps%20==0:
    mail=loc.locate(p,200)
    if mail is not None:break
   step(200)
  else:raise TimeoutError(('native phase pending within bounded host window; no Windows failure inferred',p))
  data=back.read_phys(mail,4096);assert mailmod.header(data,uid,p)
  (case/f'phase{p}-ready-mailbox.bin').write_bytes(data)
  write(case/'mailbox-location.json',{'UTC':now().isoformat(),'UID':uid.hex(),'physical':mail,'phase':p,'events':loc.events[-16:]})
  progress('ready-'+str(p));return data
 def command(p):
  assert loc.valid(mail,p);return rpc(f'w9ram phase {mail} {uid.hex()} {p}')
 def journal(name,cr3):
  raw,walk=reader.read(cr3,build['symbols']['_J'],32768)
  assert raw[:4]==struct.pack('<I',0x10e512ab) and raw[16:32]==uid
  packed=zlib.compress(raw,9);assert zlib.decompress(packed)==raw
  (case/(name+'.zlib')).write_bytes(packed)
  write(case/(name+'.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'SHA256':hashlib.sha256(raw).hexdigest(),
    'compressed_SHA256':hashlib.sha256(packed).hexdigest(),'used_records':struct.unpack_from('<I',raw,8)[0],
    'errors':struct.unpack_from('<I',raw,12)[0],'walk':walk,'explicit_CR3':cr3})
 def save_api(name):
  rs=events();raw=json.dumps({'UID':uid.hex(),'metadata':metadata(),'records':rs,'intervals':intervals},separators=(',',':')).encode()
  packed=zlib.compress(raw,9);assert zlib.decompress(packed)==raw
  (case/(name+'.json.zlib')).write_bytes(packed)
  write(case/(name+'-certificate.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'records':len(rs),
   'uncompressed_bytes':len(raw),'compressed_bytes':len(packed),'raw_SHA256':hashlib.sha256(raw).hexdigest(),
   'compressed_SHA256':hashlib.sha256(packed).hexdigest(),'inclusive_durations_not_exclusive_CPU':True})
  return rs
 def native_shutdown_wait(host_seconds=900):
  reference=json.loads((E/'Me-native-shutdown-reference.json').read_text());end=time.monotonic()+host_seconds
  while time.monotonic()<end and now()<deadline-datetime.timedelta(minutes=2):
   step(200);screen('native-shutdown-current')
   if sha(case/'native-shutdown-current.png')==reference['screenshot_sha256']:return True
  return False
 try:
  initial=c.command('info');assert initial['cpu_family']=='Am386DX' and initial['cpu_hz']==40000000 and initial['mem_kb']==32768
  rpc('ml on');assert rpc('ml stats')['enabled']==1;rpc('w9p off')
  arm(rpc,[{'id':30,'address':0xbffb9f58,'argc':0},{'id':31,'address':build['symbols']['_entry@0'],'argc':0}]);rpc('eapi on')
  data=wait_ready(1,1800);screen('desktop-before-workload');command(1)
  data=wait_ready(2,900);assert struct.unpack_from('<I',data,24)[0]==0,'Native basic diagnostic has errors; do not assume a valid profiling foundation'
  parent=bind_parent(reader,events(),uid,mail,data,build);cr3=parent['accepted']['CR3']
  kb=bind_kernel32(reader,cr3,data);vb=bind_vwin32(reader,cr3)
  write(case/'runtime-binding.json',{'UTC':now().isoformat(),'UID':uid.hex(),'parent':parent,'KERNEL32':kb,'VWIN32':vb})
  save_initializer_observation('initializer-first-boot',cr3)
  save_vwin32_observation('VWIN32-first-boot-indirect',cr3,vb)
  read_only_nmi_snapshot('NMI-after-basic-binding',cr3)
  from system_instruction_profile import prepare as prepare_counts,delta as count_delta,compare_public_api
  count_sites=prepare_counts(reader,cr3,kb,vb,rpc)
  write(case/'instruction-counter-binding.json',{'UTC':now().isoformat(),'UID':uid.hex(),'sites':count_sites,'emulator_SHA256':sha(exe)})
  targets=kb['targets']+vb['accepted']['targets'];arm(rpc,targets);rpc('eapi target 31 0 0 -1 -1 -1')
  for p in range(2,14):
   start_index=metadata()['records'];count_before=rpc('w9p stats');command(p)
   data=wait_ready(p+1,2700 if p==6 else 1200)
   intervals.append({'phase':p,'first_entry_index':start_index,'next_entry_index':metadata()['records'],
    'cumulative_native_errors':struct.unpack_from('<I',data,24)[0],'scope':'entry interval includes workload and its native journal/ready transition; other Windows contexts are classified separately'})
   count_after=rpc('w9p stats');count_report=count_delta(count_before,count_after)
   if p==2:
    current=events();phase_rows=[r for r in current if start_index<=r['index']<metadata()['records']]
    count_report['native_public_entry_crosscheck']=compare_public_api(count_report,phase_rows,count_sites)
    count_report['functional_probe_errors']=struct.unpack_from('<I',data,24)[0]
   write(case/('instruction-counts-phase'+str(p)+'.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'phase':p,'counts':count_report,'inclusive_phase_scope':True})
   if struct.unpack_from('<I',data,390*4)[0]:raise RuntimeError('Worker join pending; preserve target, do not continue unrelated phases')
   if p in [3,5,7,9,13]:screen('after-phase-'+str(p));journal('journal-through-phase-'+str(p),cr3)
  save_vwin32_observation('VWIN32-before-native-reboot-indirect',cr3,vb)
  read_only_nmi_snapshot('NMI-before-native-reboot',cr3)
  rpc('w9p off')
  rows=save_api('API-first-boot');journal('journal-before-reboot',cr3)
  for t in targets:rpc(f"eapi target {t['id']} 0 {t['argc']} -1 -1 -1")
  arm(rpc,[{'id':30,'address':0xbffb9f58,'argc':0},{'id':31,'address':build['symbols']['_entry@0'],'argc':0}])
  reboot_initializer_first_index=metadata()['records']
  reader.drop_context(reboot_initializer_first_index)
  command(14);mail=None;data=wait_ready(15,1800);screen('native-reboot-persisted');command(15)
  data=wait_ready(16,900);parent2=bind_parent(reader,events(),uid,mail,data,build);cr32=parent2['accepted']['CR3']
  write(case/'reboot-runtime-binding.json',{'UTC':now().isoformat(),'UID':uid.hex(),'parent':parent2,
    'KERNEL32':bind_kernel32(reader,cr32,data),'new_native_boot_confirmed_by_phase15_and_unique_persisted_marker':True})
  save_initializer_observation('initializer-after-native-reboot',cr32,reboot_initializer_first_index)
  save_vwin32_observation('VWIN32-after-native-reboot-indirect',cr32)
  read_only_nmi_snapshot('NMI-after-native-reboot',cr32)
  journal('journal-second-boot',cr32);save_api('API-final');rpc('eapi off');command(16)
  shutdown=native_shutdown_wait();assert shutdown,'Native shutdown reference pending, no forced emulator shutdown'
 except Exception as ex:
  failure={'UTC':now().isoformat(),'phase':phase,'type':type(ex).__name__,'error':str(ex),'traceback':traceback.format_exc(),
   'classification':'instrument, bounded pending or native diagnostic result; classify causally before calling Windows failure'}
  write(case/'ordinary-error.json',failure)
  try:save_api('API-interrupted');screen('interrupted-current');progress('paused-for-same-controller-recovery')
  except Exception:pass
 finally:
  result={'UTC':now().isoformat(),'UID':uid.hex(),'native_shutdown_verified':shutdown,'failure':failure,'phases':intervals,
   'offscreen':True,'one_VM_one_controller':True,'ISO_modified':False,'Windows_optimization_installed':False,
   'game_or_FPS_tests':False,'exclusive_CPU_performance_gain_measured':False}
  write(case/'results.json',result)
  if shutdown:c.command('quit');c.close()
  else:
   write(case/'interrupted-live-state.json',{'UTC':now().isoformat(),'UID':uid.hex(),'process':process,
    'paused_automation_state_preserved':True,'no_reset_or_host_kill':True,'no_duplicate_VM_allowed':True,
    'same_profile_auth_required_for_readonly_attach':'automation.token; never publish token value'})
   c.close()
  sample('Me12-system-native-trial-returned',scan=True)
 print(json.dumps({'UID':uid.hex(),'shutdown':shutdown,'failure':failure}),flush=True)
