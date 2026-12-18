"""Offscreen single-VM dependency trace, no guest function hooks or broad RAM dump."""
from common import *
from resources import require,sample
import sys,types,socket,struct,gzip
sys.path.insert(0,str(B/'source'))
tag=sys.argv[1] if len(sys.argv)>1 else 'me-trace-1';case=O/'windows'/tag;prep=json.loads((case/'preparation.json').read_text());uid=bytes.fromhex(prep['run_id']);require('launch-Me-dependency-trace',30_000_000)
if '--retry-startup' in sys.argv[2:]:
 import ctypes
 state=json.loads((case/'process.json').read_text());k=ctypes.windll.kernel32;k.OpenProcess.restype=ctypes.c_void_p;k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)];k.CloseHandle.argtypes=[ctypes.c_void_p]
 handle=k.OpenProcess(0x1000,False,state['pid'])
 if handle:
  status=ctypes.c_ulong();assert k.GetExitCodeProcess(handle,ctypes.byref(status));k.CloseHandle(handle);assert status.value!=259,'Prior VM still active; do not launch another.'
 assert sha(case/'disk.img')==prep['initial_HDD_sha256'] and not (case/'results.json').exists()
 for name in ['run-started.json','process.json','86box.log','process-output.log','automation.token']:
  p=case/name
  if p.exists():p.rename(case/('unstepped-startup-attempt-'+name))
 write(f'windows/{tag}/startup-retry-classification.json',{'classification':'instrument_startup_timeout_not_Windows_failure','prior_PID_no_longer_active':state['pid'],'guest_disk_byte_exact_unchanged':True,'new_information':'Longer native startup budget; same not-yet-executed benchmark and input.'})
attach='--attach' in sys.argv[2:]
if attach:assert json.loads((case/'run-started.json').read_text())['UID']==uid.hex() and not (case/'results.json').exists()
else:
 with (case/'run-started.json').open('x') as f:json.dump({'UID':uid.hex(),'observer':sha(O/'emulator-api/app/86Box-win9x-profiler.exe'),'decision':'Identify missing native install dependency, not repeat the same error without new evidence.'},f)
vm=types.ModuleType('e_vm');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(O/'emulator-api/app/86Box-win9x-profiler.exe'))+')').replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS').replace('env=os.environ.copy()','env=os.environ.copy();env["PATH"]='+repr(str(D/'emulator/app')+';')+'+env["PATH"];env["QT_PLUGIN_PATH"]='+repr(str(D/'emulator/app/plugins'))).replace('range(120)','range(600)').replace('  time.sleep(.5)','  if _%40==0:print("Native startup pending",_,flush=True)\n  time.sleep(.5)');exec(compile(s,vm.__file__,'exec'),vm.__dict__)
mailmodule=types.ModuleType('e_mail');mailmodule.__name__='e_mail';sys.modules['e_mail']=mailmodule;s=(D/'source/mailbox_r10d.py').read_text().replace('not 1<=p<=16','not (1<=p<=16 or p==90)').replace('done!=phase-1','done!=(0 if phase==90 else phase-1)');exec(compile(s,'signed-phase90-mailbox','exec'),mailmodule.__dict__)
if not attach:vm.launch(case,False)
c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
if attach:
 info=c.command('info');assert info['ms']==0 and info['held'],'Only attach to same unstepped process.'
 write(f'windows/{tag}/startup-recovery.json',{'classification':'native_startup_timeout_not_Windows_failure','same_PID':json.loads((case/'process.json').read_text())['pid'],'UID':uid.hex(),'verified_ms':info['ms'],'new_VM_created':False})
def rpc(command):
 c.f.write((command+'\n').encode());c.f.flush();r=json.loads(c.f.readline());assert r.get('ok'),r;return r
class Back:
 def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
 def step(self,ms):return c.command(f'step {ms}')
b=Back();loc=mailmodule.Locator(b,uid);outcome='pending_initialization_not_OS_failure';armed=False;mail=None
try:
 for tick in range(450):
  b.step(1000)
  if tick%10==0:require('Me-trace-startup',0);print(tag,c.command('info')['ms'],'ms',flush=True)
  if tick>=30 and tick%10==0:
   mail=loc.locate(90);write(f'windows/{tag}/locator-progress.json',loc.events)
   if mail is not None:break
   if any(x.get('phase')==98 for x in loc.events):outcome='native_install_failed_before_trace_boundary';break
 if mail is not None:
  config=json.loads((O/'guest-me-trace/api-targets.json').read_text());targets=config['targets'];raw=b.read_phys(mail+config['table_mailbox_offset'],4*len(targets))
  addresses=struct.unpack('<'+'I'*len(targets),raw);resolved=[]
  for t,a in zip(targets,addresses):
   row={**t,'address':a};resolved.append(row)
   if a:rpc(f"eapi target {t['id']} {a} {t['argc']} {t['string_args'][0]} {t['string_args'][1]} {t['out_arg']}")
  assert any(r['address'] for r in resolved);write(f'windows/{tag}/resolved-API-targets.json',resolved);write(f'windows/{tag}/mailbox-proof.json',{'physical':mail,'UID':uid.hex(),'liveness_verified':True,'observer_reads_only':True,'host_writes_only_signed_command_word':True});rpc('w9f on');rpc('eapi on');armed=True;rpc(f'w9ram phase {mail} {uid.hex()} 90');outcome='tracing_native_installer'
  for tick in range(180):
   b.step(500);data=b.read_phys(mail,4096);phase=struct.unpack_from('<I',data,12)[0]
   if tick%10==0:
    require('Me-dependency-window',0);print('API',rpc('eapi metadata'),'phase',phase,flush=True)
   if phase in [98,99] or 1<=phase<=16:
    outcome='native_installer_error' if phase==98 else 'native_installer_returned_or_reboot_requested';write(f'windows/{tag}/guest-boundary.json',{'phase':phase,'stage':struct.unpack_from('<I',data,332)[0],'last_error':struct.unpack_from('<I',data,336)[0],'probe_attributes':struct.unpack_from('<I',data,0x540)[0],'probe_last_error':struct.unpack_from('<I',data,0x544)[0],'INF_preregistration_result':struct.unpack_from('<I',data,0x54c)[0],'INF_preregistration_error':struct.unpack_from('<I',data,0x550)[0],'INF_destination':data[0x900:0xa04].split(b'\0')[0].decode('cp1252',errors='replace')});break
   if rpc('eapi metadata')['dropped']:outcome='trace_capacity_reached_inconclusive';break
except Exception as e:outcome='instrument_error_not_OS_failure';write(f'windows/{tag}/instrument-error.json',{'type':type(e).__name__,'message':str(e)})
finally:
 try:
  rpc('eapi off');head=rpc('eapi metadata');write(f'windows/{tag}/API-trace-scope.json',head)
  with gzip.open(case/'API-trace.jsonl.gz','wt',encoding='utf-8') as out:
   for at in range(0,head['records'],8):
    for r in rpc(f'eapi records {at} 8')['records']:out.write(json.dumps(r)+'\n')
  with gzip.open(case/'API-trace.jsonl.gz','rt',encoding='utf-8') as verify:assert sum(1 for _ in verify)==head['records']
  write(f'windows/{tag}/results.json',{'outcome':outcome,'armed':armed,'info':c.command('info'),'UID':uid.hex(),'window_visible':False,'source_R10d_unchanged':sha(prep['source_snapshot'])==prep['source_snapshot_sha256'],'trace':head})
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close();sample('Me-trace-closed',True)
print('Me trace outcome',outcome,flush=True)
