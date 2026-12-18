"""One offscreen Me VM, Explorer shell, two native boots, one TCP client."""
from pathlib import Path
import sys,types,socket,struct,secrets,time
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
sys.path.insert(0,str(B/'source'));from display_watchpoints import qualify
tag=sys.argv[1];assert tag.startswith('me-explorer-');case=E/'windows'/tag;prep=read(f'windows/{tag}/preparation.json');uid=bytes.fromhex(prep['run_id'])
require('Me-native-Explorer-two-boots',30_000_000)
with(case/'run-started.json').open('x')as f:json.dump({'UID':uid.hex(),'observer_sha256':sha(E/'emulator-api/app/86Box-win9x-profiler.exe'),'controller_sha256':sha(Path(__file__)),'one_VM':True,'new_information':'Actual Explorer shell and DirectX interfaces; native reboot and persistence, no optimization installed'},f)
vm=types.ModuleType('explorer_vm');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py')
s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(E/'emulator-api/app/86Box-win9x-profiler.exe'))+')').replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.NORMAL_PRIORITY_CLASS').replace('env=os.environ.copy()','env=os.environ.copy();env["PATH"]='+repr(str(D/'emulator/app')+';')+'+env["PATH"];env["QT_PLUGIN_PATH"]='+repr(str(D/'emulator/app/plugins'))).replace('range(120)','range(600)');exec(compile(s,vm.__file__,'exec'),vm.__dict__)
mailmod=types.ModuleType('explorer_mail');sys.modules[mailmod.__name__]=mailmod;exec(compile((D/'source/mailbox_r10d.py').read_text(),'same-signed-live-mailbox','exec'),mailmod.__dict__)
vm.launch(case,False);c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
def rpc(cmd):
 c.f.write((cmd+'\n').encode());c.f.flush();r=json.loads(c.f.readline());assert r.get('ok'),r;return r
class Back:
 def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
 def step(self,ms):return c.command(f'step {ms}')
b=Back();watch=read('Me-actual-module-watches.json')['targets'];boots=[];outcome='pending_initialization';failure=None;shutdown=False;mail=None
def screen(name):c.command('screenshot '+str(case/(name+'.png')))
def service_control():
 req=case/'control-request.json'
 if not req.exists():return
 import re
 q=json.loads(req.read_text());assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id']);ans=[]
 for cmd in q['commands']:
  if cmd=='screenshot':screen('control-screen');ans.append({'ok':True})
  elif cmd in['info','regs']or re.fullmatch(r'key (?:down|up) 0x[0-9a-fA-F]{1,3}',cmd):ans.append(c.command(cmd))
  else:ans.append({'ok':False,'rejected':cmd})
 write(f'windows/{tag}/control-response-'+q['id']+'.json',{'UTC':now(),'commands':q['commands'],'responses':ans});req.rename(case/('control-processed-'+q['id']+'.json'))
try:
 initial=c.command('info');assert initial['cpu_family']=='Am386DX'and initial['mem_kb']==32768
 for t in watch:rpc(f"w9p watch {t['id']} {t['offset']} {t['prefix']} {t['mask']}")
 rpc('w9p on')
 for boot in[1,2]:
  loc=mailmod.Locator(b,uid);mail=None
  for tick in range(900):
   b.step(1000);service_control()
   if tick%10==0:
    require('Explorer-startup-boot'+str(boot),0);print('Explorer boot',boot,c.command('info')['ms'],flush=True);screen('startup-current')
    mail=loc.locate();write(f'windows/{tag}/boot{boot}-locator.json',loc.events)
    if mail is not None:
     data=b.read_phys(mail,4096)
     if struct.unpack_from('<I',data,1200)[0]==boot:break
     mail=None
  if mail is None:outcome='pending_worker_autostart_or_boot_timeout_not_Windows_crash';break
  start=c.command('info');row={'boot':boot,'UID':uid.hex(),'mail_physical':mail,'start_info':start,'phases':[]};boots.append(row);outcome='Explorer_native_workload_running'
  for phase in[1,2,3]:
   for settle in range(60):
    if loc.valid(mail,phase):break
    b.step(20)
   assert loc.valid(mail,phase),'Worker transition not ready'
   rpc('w9p reset');rpc('w9p on');assert rpc('w9p stats')['enabled'];rpc(f'w9ram phase {mail} {uid.hex()} {phase}');done=False
   for tick in range(600):
    b.step(1000);service_control();data=b.read_phys(mail,4096);h=mailmod.header(data,uid)
    if not h:raise RuntimeError('Worker mailbox lifetime changed; not a Windows failure classification')
    if h.done>=phase:done=True;break
    if tick%20==0:require('Explorer-active-phase'+str(phase),0);print('Explorer boot',boot,'phase',phase,'working',tick,flush=True)
   stats=rpc('w9p stats');assert stats['enabled'];screen(f'boot{boot}-phase{phase}');(case/f'boot{boot}-phase{phase}-mailbox.bin').write_bytes(data)
   row['phases'].append({'phase':phase,'completed':done,'guest_errors':struct.unpack_from('<I',data,24)[0],'profiler_enabled':stats['enabled'],'overflow':stats['overflow'],'sites':qualify(c,stats,watch)})
   write(f'windows/{tag}/boot-results.json',boots);print('Explorer boot',boot,'phase',phase,'done',done,'errors',struct.unpack_from('<I',data,24)[0],flush=True)
   if not done:outcome='pending_native_application_or_instrument_timeout';break
  if len(row['phases'])!=3 or not all(r['completed']for r in row['phases']):break
  # Finite idle responsiveness sample, explicitly not prolonged stability.
  for tick in range(30):b.step(1000);service_control()
  assert loc.valid(mail,4);before=c.command('info');rpc(f'w9ram phase {mail} {uid.hex()} 4');row['native_exit_request']={'kind':'reboot'if boot==1 else'shutdown','before_info':before};write(f'windows/{tag}/boot-results.json',boots)
  if boot==1:
   # The next iteration must discover a live phase1 frame with bootpass2.
   # No host reset command is sent; stale boot1 frames remain phase14.
   continue
  ref=read('Me-native-shutdown-reference.json');assert sha(ref['screenshot'])==ref['screenshot_sha256']
  for tick in range(180):
   b.step(1000);service_control()
   if tick%5==0:
    screen('shutdown-current')
    if sha(case/'shutdown-current.png')==ref['screenshot_sha256']:
     row['shutdown_verified']=True;shutdown=True;row['shutdown_info']=c.command('info');break
  outcome='Explorer_two_boots_completed_native_shutdown_verified'if shutdown else'native_shutdown_requested_not_yet_verified'
except Exception as ex:
 failure={'type':type(ex).__name__,'error':str(ex)};outcome='instrument_error_not_OS_failure';write(f'windows/{tag}/instrument-error.json',failure)
finally:
 try:
  screen('final');write(f'windows/{tag}/results.json',{'UTC':now(),'UID':uid.hex(),'outcome':outcome,'failure':failure,'native_shutdown_verified':shutdown,'native_reboot_requested':len(boots)>0 and 'native_exit_request'in boots[0],'second_native_boot_observed':len(boots)==2,'no_host_reset_commands':True,'window_visible':False,'Windows_optimizations_applied':False,'source_R10d_unchanged':sha(prep['source_snapshot'])==prep['source_snapshot_sha256'],'boots':boots})
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close();sample('Me-Explorer-trial-closed',True)
print('Explorer outcome',outcome,flush=True)
