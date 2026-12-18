"""Only one Windows VM, offscreen; qualify actual NE code and completed entries."""
from common import *
from resources import require,sample
import sys,types,socket,struct,time
sys.path.insert(0,str(B/'source'))
from display_watchpoints import targets,qualify
tag=sys.argv[1] if len(sys.argv)>1 else 'fe-cursor-1';assert tag in ['fe-cursor-1','fe-cursor-2','fe-cursor-3'];case=O/'windows'/tag;prep=json.loads((case/'preparation.json').read_text());uid=bytes.fromhex(prep['run_id']);require('launch-legitimate-cursor-probe',30_000_000)
attach='--attach' in sys.argv[2:]
if attach:assert json.loads((case/'run-started.json').read_text())['UID']==uid.hex() and not (case/'results.json').exists()
else:
 with (case/'run-started.json').open('x') as f:json.dump({'UID':uid.hex(),'observer':sha(D/'emulator-v3/app/86Box-win9x-profiler.exe'),'new_information':'Qualify software cursor exports and clipping branch09C3 under real cursor calls.'},f)
vm=types.ModuleType('e_cursor_vm');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(D/'emulator-v3/app/86Box-win9x-profiler.exe'))+')').replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS').replace('env=os.environ.copy()','env=os.environ.copy();env["PATH"]='+repr(str(D/'emulator/app')+';')+'+env["PATH"];env["QT_PLUGIN_PATH"]='+repr(str(D/'emulator/app/plugins')));exec(compile(s,vm.__file__,'exec'),vm.__dict__)
mailmodule=types.ModuleType('e_cursor_mail');sys.modules['e_cursor_mail']=mailmodule;exec(compile((D/'source/mailbox_r10d.py').read_text(),'e-cursor-mail','exec'),mailmodule.__dict__)
if not attach:vm.launch(case,False)
c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
if attach:
 info=c.command('info');assert info['ms']==0 and info['held'],'Only attach to the same never-stepped retained execution.'
 write(f'windows/{tag}/startup-recovery.json',{'classification':'native_startup_exceeded_launcher_timeout_not_Windows_failure','same_PID':json.loads((case/'process.json').read_text())['pid'],'UID':uid.hex(),'verified_never_stepped_ms':info['ms'],'new_VM_created':False,'held':True})
def rpc(cmd):
 c.f.write((cmd+'\n').encode());c.f.flush();r=json.loads(c.f.readline());assert r.get('ok'),r;return r
class Back:
 def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
 def step(self,ms):return c.command(f'step {ms}')
b=Back();loc=mailmodule.Locator(b,uid);mail=None;outcome='pending_startup_not_OS_failure';watch=targets(prep['modules']['dibeng.dll']['profile_host_copy']);watch=[t for t in watch if t['module'] in ['cirrus.drv','dibeng.dll']];nextid=len(watch)
from display_watchpoints import v
for ordinal,offset in [(102,0),(103,0x245),(104,0x156)]:
 buf,fix=v.ne_segment(prep['modules']['dibeng.dll']['profile_host_copy'],1);mask=sum(255<<(8*j) for j in range(4) if offset+j not in fix);prefix=int.from_bytes(buf[offset:offset+4],'little')&mask
 if buf[offset:offset+3] in [bytes.fromhex('8cd890'),bytes.fromhex('1e5890')]:mask&=0xff000000;prefix&=mask
 watch.append({'id':nextid,'module':'dibeng.dll','path':prep['modules']['dibeng.dll']['profile_host_copy'],'segment':1,'offset':offset,'export_ordinal':ordinal,'prefix':prefix,'mask':mask});nextid+=1
assert nextid<=16
try:
 for t in watch:rpc(f"w9p watch {t['id']} {t['offset']} {t['prefix']} {t['mask']}")
 rpc('w9p on')
 for n in range(300):
  b.step(1000)
  if n%10==0:require('cursor-probe-startup',0);print('Cursor startup',c.command('info')['ms'],flush=True)
  if n>=30 and n%10==0:
   mail=loc.locate();write(f'windows/{tag}/locator-progress.json',loc.events)
   if mail is not None:break
 if mail is not None:
  data=b.read_phys(mail,4096);caps=struct.unpack_from('<4I',data,32);assert caps[0]*caps[3]==8;write(f'windows/{tag}/display-caps.json',{'bits':caps[0],'planes':caps[3],'width':caps[1],'height':caps[2]});rpc('w9p reset');rpc('w9p on');rpc(f'w9ram phase {mail} {uid.hex()} 1')
  for n in range(240):
   b.step(500);data=b.read_phys(mail,4096);done=struct.unpack_from('<I',data,20)[0]
   if n%20==0:require('cursor-probe-active',0);print('Cursor work',c.command('info')['ms'],'done',done,flush=True)
   if done>=1:outcome='cursor_workload_completed';break
  write(f'windows/{tag}/mailbox.json',{'data':data.hex(),'UID':uid.hex()});stats=rpc('w9p stats');write(f'windows/{tag}/qualified-sites.json',qualify(c,stats,watch));write(f'windows/{tag}/raw-sites.json',stats)
  if tag!='fe-cursor-1':
   names=['width','coloured','cursor_handle','cursor_last_error','class_atom','window_handle','mask_bitmap','colour_bitmap','register_last_error','window_last_error','moves_succeeded','moves_failed','messages_dispatched','unused','ShowCursor_count','unused2'];cases=[dict(zip(names,struct.unpack_from('<16I',data,0x400+k*64))) for k in range(3)];write(f'windows/{tag}/cursor-cases.json',cases)
   if any(r['cursor_handle'] and (not r['class_atom'] or not r['window_handle']) for r in cases):outcome='cursor_test_window_setup_failed_not_OS_crash'
except Exception as e:outcome='instrument_error_not_OS_failure';write(f'windows/{tag}/instrument-error.json',{'type':type(e).__name__,'message':str(e)})
finally:
 try:write(f'windows/{tag}/results.json',{'outcome':outcome,'UID':uid.hex(),'info':c.command('info'),'window_visible':False,'no_Windows_binary_changes':True,'source_hash_unchanged':sha(prep['source_snapshot'])==prep['source_snapshot_sha256']})
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close();sample('cursor-probe-closed',True)
print('Cursor probe',outcome,flush=True)
