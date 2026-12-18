from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"source"))
"""One private Me boot; actual installed driver fingerprints and12 pixel phases.

No claim that the FE-specific generated-code binding now works in Me.
"""
from common import *
from resources import require,sample
import sys,types,socket,struct
sys.path.insert(0,str(B/'source'));from display_watchpoints import qualify
tag=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('--') else 'me-graphics-1';assert tag.startswith('me-graphics-');case=O/'windows'/tag;prep=read(f'windows/{tag}/preparation.json');uid=bytes.fromhex(prep['run_id']);require('Me-native-driver-reboot-and-pixels',30_000_000)
resume='--resume-startup' in sys.argv;attach='--attach' in sys.argv or resume
if resume and (case/'phase-frequencies.json').exists():raise SystemExit('Refusing pre-phase handoff after workload start; original VM remains untouched.')
if attach:assert read(f'windows/{tag}/run-started.json')['UID']==uid.hex() and not (case/'results.json').exists()
else:
 with (case/'run-started.json').open('x') as f:json.dump({'UID':uid.hex(),'controller_sha256':sha(Path(__file__)),'observer_sha256':sha(O/'integration-round1/emulator-me-bind/app/86Box-win9x-profiler.exe'),'API_trace_enabled':False,'host_priority':'Normal, never above normal; one VM','new_information':'Bind Me-specific kernel anchors, DIBENG object identity, generated-code retirement and fault recovery in the existing qualified workload.'},f)
vm=types.ModuleType('e_graphics_vm');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(O/'integration-round1/emulator-me-bind/app/86Box-win9x-profiler.exe'))+')').replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.NORMAL_PRIORITY_CLASS').replace('env=os.environ.copy()','env=os.environ.copy();env["PATH"]='+repr(str(D/'emulator/app')+';')+'+env["PATH"];env["QT_PLUGIN_PATH"]='+repr(str(D/'emulator/app/plugins'))).replace('range(120)','range(600)').replace('  time.sleep(.5)','  if _%40==0:print("Native graphics startup pending",_,flush=True)\n  time.sleep(.5)');exec(compile(s,vm.__file__,'exec'),vm.__dict__)
mailmod=types.ModuleType('e_graphics_mail');sys.modules[mailmod.__name__]=mailmod;exec(compile((D/'source/mailbox_r10d.py').read_text(),'e-graphics-mailbox','exec'),mailmod.__dict__)
if not attach:vm.launch(case,False)
c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
if attach:
 state=c.command('info');assert state['held'];assert resume or state['ms']==0
def rpc(cmd):
 c.f.write((cmd+'\n').encode());c.f.flush();r=json.loads(c.f.readline());assert r.get('ok'),r;return r
def text_state():
 try:return c.command('text')
 except RuntimeError as e:return {'ok':False,'expected_if_graphics_mode':True,'error':str(e),'chars':[]}
def service_control():
 request=case/'control-request.json'
 if not request.exists():return
 import re
 assert request.stat().st_size<=4096
 data=json.loads(request.read_text());ident=data.get('id','');commands=data.get('commands',[])
 assert data.get('UID')==uid.hex() and re.fullmatch('[0-9a-f]{16}',ident) and 1<=len(commands)<=4
 replies=[]
 for command in commands:
  if command=='screenshot':replies.append(c.command('screenshot '+str(case/'control-screen.png')))
  elif command=='text':replies.append(text_state())
  elif command in ['w9p stats','w9f stats']:replies.append(rpc(command))
  elif command in ['info','regs'] or re.fullmatch(r'key (?:down|up) 0x[0-9a-fA-F]{1,3}',command):
   try:replies.append(c.command(command))
   except RuntimeError as e:replies.append({'ok':False,'error':str(e),'optional_control_rejected':True})
  else:replies.append({'ok':False,'rejected':'Only inspection and explicit keyboard input.'})
 write(f'windows/{tag}/control-response-{ident}.json',{'UTC':now(),'id':ident,'commands':commands,'responses':replies,'same_VM':True});request.rename(case/('control-processed-'+ident+'.json'))
class Back:
 def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
 def step(self,ms):return c.command(f'step {ms}')

def dump_generator():
 import gzip,collections
 write(f'windows/{tag}/Me-loader-binding-live.json',rpc('ml stats'))
 for command,name in [('w9g metadata','gangload-snapshots.json'),('w9t metadata','template-metadata.json'),('w9j metadata','recipe-profile.json'),('w9j coverage','copy-coverage.json'),('w9e metadata','buffer-contracts.json'),('w9h metadata','full-PF-scope.json')]:
  write(f'windows/{tag}/'+name,rpc(command))
 generated=rpc('w9u metadata');write(f'windows/{tag}/generated-objects.json',generated)
 # Compressed, content-addressed bytes: no duplicate object binaries or RAM dump.
 index={};pack=case/'generated-object-bytes.zlibpack';count=0
 with pack.open('xb')as packed:
  for row in generated['objects']:
   content=bytearray()
   for at in range(0,row['length'],8192):content.extend(bytes.fromhex(rpc(f"w9u read {row['index']} {at} {min(8192,row['length']-at)}")['data']))
   digest=hashlib.sha256(content).hexdigest()
   if digest not in index:
    compressed=zlib.compress(content,9);index[digest]={'pack_offset':packed.tell(),'compressed_bytes':len(compressed),'bytes':len(content)};packed.write(compressed);assert zlib.decompress(compressed)==content
   write(f"windows/{tag}/objects/retirement-{row['index']:04}.json",rpc(f"w9u retirement {row['index']}"))
   write(f"windows/{tag}/objects/frequency-{row['index']:04}.json",rpc(f"w9u frequencies {row['index']}"))
   row['content_sha256']=digest;count+=1
 write(f'windows/{tag}/generated-objects.json',generated);write(f'windows/{tag}/generated-object-index.json',{'hashes':index,'pack_sha256':sha(pack),'objects':count,'compression_verified':True})
 for command,field,name,batch in [('w9j copies','records','recipe-copies.jsonl.gz',32),('w9h events','records','full-generated-PF.jsonl.gz',16)]:
  scope=read(f'windows/{tag}/'+('recipe-profile.json'if command.startswith('w9j')else'full-PF-scope.json'));n=scope['records'];out=case/name;written=0
  with gzip.open(out,'wt',encoding='utf-8')as packed:
   for at in range(0,n,batch):
    for row in rpc(f'{command} {at} {batch}')[field]:packed.write(json.dumps(row)+'\n');written+=1
  with gzip.open(out,'rt',encoding='utf-8')as check:assert sum(1 for line in check)==n==written
 from export_handler_traces import export_handler_traces
 traces=export_handler_traces(rpc,case,read(f'windows/{tag}/full-PF-scope.json'))
 write(f'windows/{tag}/handler-trace-export.json',{'traces':traces,'export_complete':True,'UID':uid.hex()})
 write(f'windows/{tag}/generator-dump-complete.json',{'UID':uid.hex(),'compressed_streams_verified':True,'objects':count,'ISO_modified':False})

b=Back();loc=mailmod.Locator(b,uid);watch=read('Me-actual-module-watches.json')['targets'];mail=None;outcome='pending_initialization_not_OS_failure';phases=[];failure=None;shutdown={'requested':False,'verified':False}
def native_shutdown(command_phase):
 global shutdown
 assert loc.valid(mail,command_phase)
 c.command('screenshot '+str(case/'before-shutdown.png'))
 before=c.command('info');rpc(f'w9ram phase {mail} {uid.hex()} {command_phase}')
 shutdown={'requested':True,'verified':False,'UID':uid.hex(),'command_phase':command_phase,'before':before,'not_emulator_quit':True}
 write(f'windows/{tag}/native-shutdown.json',shutdown)
 for tick in range(180):
  b.step(1000);service_control()
  if tick%10==0:
   require('Me-native-shutdown',0);info=c.command('info');c.command('screenshot '+str(case/'shutdown-current.png'));screen=text_state();write(f'windows/{tag}/shutdown-screen.json',screen)
   write(f'windows/{tag}/shutdown-progress.json',{'UTC':now(),'UID':uid.hex(),'info':info,'wait_ms':info['ms']-before['ms']})
   print('Me native shutdown',info['ms'],flush=True)
   reference=O/'Me-native-shutdown-reference.json'
   if reference.exists():
    ref=json.loads(reference.read_text());frame=case/'shutdown-current.png'
    if sha(frame)==ref['screenshot_sha256'] and sha(ref['screenshot'])==ref['screenshot_sha256']:
     import shutil
     retained=case/'shutdown-confirmed.png';shutil.copy2(frame,retained)
     write(f'windows/{tag}/shutdown-observed.json',{'UTC':now(),'UID':uid.hex(),'safe_to_power_off_visible':True,'method':'Exact PNG match to independently visually certified native Me shutdown reference, after this run native shutdown request','screenshot':str(retained),'screenshot_sha256':sha(retained),'reference':str(reference)})
  proof=case/'shutdown-observed.json'
  if proof.exists():
   observed=json.loads(proof.read_text());assert observed['UID']==uid.hex() and observed['safe_to_power_off_visible'] is True
   frame=Path(observed['screenshot']);assert frame.is_relative_to(case) and sha(frame)==observed['screenshot_sha256']
   shutdown.update(verified=True,verification=observed);break
 c.command('screenshot '+str(case/'shutdown-final.png'))
 shutdown.update(after=c.command('info'),guest_fields=dict(zip(['RegFlushKey_HKLM_return','ExitWindowsEx_return','last_error'],struct.unpack_from('<3I',b.read_phys(mail+0xba0,12)))))
 write(f'windows/{tag}/native-shutdown.json',shutdown)
try:
 if resume:
  assert not (case/'phase-frequencies.json').exists(),'This handoff is scoped to pre-phase startup.'
  c.command('screenshot '+str(case/'handoff.png'));write(f'windows/{tag}/handoff-state.json',{'UTC':now(),'UID':uid.hex(),'info':c.command('info'),'text':text_state(),'regs':c.command('regs'),'same_VM_not_restarted':True,'watch_counters_not_reset':True})
  write(f'windows/{tag}/handoff-qualified-modules.json',qualify(c,rpc('w9p stats'),watch))
 else:
  for t in watch:rpc(f"w9p watch {t['id']} {t['offset']} {t['prefix']} {t['mask']}")
  rpc('w9p on')

  from ne_fastload import parse
  module=parse(Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes())
  rpc(f"w9g config {module['fastload_start']} {module['fastload_length'] if module['fastload_enabled'] else 0}")
  for sg in module['segments']:
   if sg['file_start']:rpc(f"w9g segment {sg['index']} {sg['file_start']} {sg['file_body_size']} {sg['fixup_bytes']}")
  rpc('ml on')

 for tick in range(900):
  b.step(1000);service_control()
  if tick%10==0:
   require('Me-graphics-startup',0);print('Me reboot',c.command('info')['ms'],flush=True);c.command('screenshot '+str(case/'current.png'));textscreen=text_state();write(f'windows/{tag}/startup-screen.json',textscreen)
   screen='\n'.join(bytes.fromhex(x).decode('cp437') for x in textscreen['chars']).lower()
   if 'fatal exception' in screen or 'windows protection error' in screen:outcome='observed_guest_fatal_screen_before_phase1';break
  if tick>=(0 if resume else 30) and tick%10==0:
   mail=loc.locate();write(f'windows/{tag}/locator-progress.json',loc.events)
   if mail is not None:break
 if mail is not None and prep.get('native_config_restore'):
  outcome='native_resource_configuration_requested_not_graphics_test';native_shutdown(1)
 if mail is not None and not prep.get('native_config_restore'):
  data=b.read_phys(mail,4096);caps=struct.unpack_from('<4I',data,32);write(f'windows/{tag}/display-caps.json',dict(zip(['bits_per_plane','width','height','planes'],caps)));write(f'windows/{tag}/mode-request.json',dict(zip(['EnumDisplaySettings_return','ChangeDisplaySettings_return_unsigned','last_error'],struct.unpack_from('<3I',data,0xb80))));startup=qualify(c,rpc('w9p stats'),watch);write(f'windows/{tag}/startup-qualified-modules.json',startup)
  mode=read(f'windows/{tag}/mode-request.json');mode['ChangeDisplaySettings_called']=bool(struct.unpack_from('<I',data,0xb8c)[0])
  if not mode['ChangeDisplaySettings_called']:mode.update(ChangeDisplaySettings_return_unsigned=None,last_error=None)
  write(f'windows/{tag}/mode-request.json',mode)
  if prep.get('CM_readonly_probe'):
   status=dict(zip(['device_set','enum_device_return','DevInst','unused','status','problem','CONFIGRET'],struct.unpack_from('<7I',data,0xb00)))
   if prep.get('CM_boot_probe'):status.update(dict(zip(['BOOT_LOG_CONFIGRET','BOOT_LOG_HANDLE','free_handle_CONFIGRET'],struct.unpack_from('<3I',data,0xb1c))))
   write(f'windows/{tag}/native-config-manager.json',status)
  if caps[0]*caps[3]!=8 or tuple(caps[1:3])!=(640,480):
   outcome='native_driver_installed_but_actual_8bpp_not_active';native_shutdown(1)
  else:
   outcome='graphics_workload_running'
   for phase in range(1,13):
    require('Me-graphics-phase-'+str(phase),2_000_000)
    for settle in range(30):
     if loc.valid(mail,phase):break
     b.step(20)
    if not loc.valid(mail,phase):outcome='pending_phase_transition_not_OS_failure';break
    rpc(f'w9j phase {phase}');rpc('w9p reset');rpc('w9p on');assert rpc('w9p stats')['enabled'];rpc(f'w9ram phase {mail} {uid.hex()} {phase}');done=False
    for tick in range(360):
     b.step(1000);service_control();data=b.read_phys(mail,4096);header=mailmod.header(data,uid)
     if not header:outcome='mailbox_lifetime_changed_not_OS_failure';break
     if tick%10==0:require('Me-graphics-progress',0)
     if header.done>=phase:done=True;break
    record=struct.unpack_from('<6I',data,64+(phase-1)*24 if phase<=8 else 0xa00+(phase-9)*24);stats=rpc('w9p stats');assert stats['enabled'];row={'phase':phase,'completed':done,'GetTickCount_start':record[0],'GetTickCount_end':record[1],'operations':record[2],'API_errors':record[4],'pixel':record[5],'counter_overflow':stats['overflow'],'profiler_enabled':True,'sites':qualify(c,stats,watch),'UID':uid.hex()};phases.append(row);write(f'windows/{tag}/phase-frequencies.json',phases);print('Me graphics phase',phase,'completed',done,'APIerrors',record[4],flush=True)
    if not done:outcome='pending_phase_timeout_not_OS_failure';break
   if len(phases)==12 and all(x['completed'] for x in phases):
    cirrus=sum(x['qualified_entries'] for row in phases for x in row['sites'] if x['module']=='cirrus.drv');initial=sum(x['qualified_entries'] for x in startup if x['module']=='cirrus.drv')
    outcome='Cirrus8bpp_graphics_12_phases_completed' if cirrus+initial>0 else '8bpp_graphics_12_phases_completed_Cirrus_identity_pending'
    write(f'windows/{tag}/driver-verification.json',{'UID':uid.hex(),'actual_bits_per_pixel':caps[0]*caps[3],'Cirrus_qualified_entries_during_startup':initial,'Cirrus_qualified_entries_during_phases':cirrus,'identity_verified':cirrus+initial>0,'startup_and_workload_frequencies_kept_separate':True,'no_weights_or_optimization_admission_from_unqualified_counts':True})
    for settle in range(30):
     if loc.valid(mail,13):break
     b.step(20)
    try:dump_generator()
    except Exception as ex:write(f'windows/{tag}/generator-dump-error.json',{'type':type(ex).__name__,'error':str(ex),'not_a_Windows_failure':True})
    native_shutdown(13)
except Exception as e:
 outcome='instrument_error_not_OS_failure';failure={'type':type(e).__name__,'message':str(e)};write(f'windows/{tag}/instrument-error.json',failure)
finally:
 try:
  if mail is not None:(case/'mailbox-final.bin').write_bytes(b.read_phys(mail,4096))
  write(f'windows/{tag}/results.json',{'outcome':outcome,'UID':uid.hex(),'info':c.command('info'),'completed_phases':len([x for x in phases if x['completed']]),'failure':failure,'window_visible':False,'Windows_optimizations_applied':False,'generated_object_binding':'Not claimed; this run verifies native driver identity and pixels only.','source_R10d_unchanged':sha(prep['source_snapshot'])==prep['source_snapshot_sha256'],'clean_guest_shutdown_verified':shutdown['verified'],'shutdown':shutdown})
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close();sample('Me-graphics-closed',True)
print('Me graphics outcome',outcome,flush=True)
