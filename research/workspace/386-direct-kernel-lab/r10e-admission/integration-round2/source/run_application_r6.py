"""One offscreen Me VM, Explorer shell, two native boots, one TCP client."""
from pathlib import Path
import sys,types,socket,struct,secrets,time
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
sys.path.insert(0,str(B/'source'));from display_watchpoints import qualify
tag=sys.argv[1];assert tag=='me-apps-10';case=E/'windows'/tag;prep=read(f'windows/{tag}/preparation.json');uid=bytes.fromhex(prep['run_id'])
require('Me-original-application-and-delayed-paint',30_000_000)
data_case=Path(prep['secondary_existing_private_image']).resolve().parent
assert data_case.is_relative_to((E/'windows').resolve()) and not(data_case/'results.json').exists()
assert not(case/'results.json').exists()
with(case/'run-started.json').open('x')as f:json.dump({'UID':uid.hex(),'observer_sha256':sha(E/'integration-round2/emulator-guid-bind/app/86Box-win9x-profiler.exe'),'controller_sha256':sha(Path(__file__)),'one_VM':True,'new_information':'Delayed painting, original Street Chaves, actual call HRESULTs and generated-code observation; no Windows optimization'},f)
vm=types.ModuleType('explorer_vm');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py')
s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(E/'integration-round2/emulator-guid-bind/app/86Box-win9x-profiler.exe'))+')').replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.NORMAL_PRIORITY_CLASS').replace('env=os.environ.copy()','env=os.environ.copy();env["PATH"]='+repr(str(D/'emulator/app')+';')+'+env["PATH"];env["QT_PLUGIN_PATH"]='+repr(str(D/'emulator/app/plugins'))).replace('range(120)','range(600)');exec(compile(s,vm.__file__,'exec'),vm.__dict__)
mailmod=types.ModuleType('explorer_mail');sys.modules[mailmod.__name__]=mailmod;exec(compile((D/'source/mailbox_r10d.py').read_text(),'same-signed-live-mailbox','exec'),mailmod.__dict__)
vm.launch(case,False);c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
def rpc(cmd):
 c.f.write((cmd+'\n').encode());c.f.flush();r=json.loads(c.f.readline());assert r.get('ok'),r;return r
class Back:
 def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
 def step(self,ms):return c.command(f'step {ms}')
b=Back();watch=read('Me-actual-module-watches.json')['targets'];boots=[];outcome='pending_initialization';failure=None;shutdown=False;mail=None
def screen(name):c.command('screenshot '+str(case/(name+'.png')))
def ordinary_service_control():
 req=case/'control-request.json'
 if not req.exists():return
 import re
 q=json.loads(req.read_text());assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id']);ans=[]
 for cmd in q['commands']:
  if cmd=='screenshot':screen('control-screen');ans.append({'ok':True})
  elif re.fullmatch(r'mouse -?[0-9]{1,3} -?[0-9]{1,3} [0-7]',cmd)or re.fullmatch(r'audio level (?:[1-9][0-9]{0,2}|1000)',cmd)or cmd in['info','regs']or re.fullmatch(r'step (?:[1-9][0-9]{0,2}|1000)',cmd)or re.fullmatch(r'key (?:down|up) 0x[0-9a-fA-F]{1,3}',cmd):ans.append(c.command(cmd))
  else:ans.append({'ok':False,'rejected':cmd})
 write(f'windows/{tag}/control-response-'+q['id']+'.json',{'UTC':now(),'commands':q['commands'],'responses':ans});req.rename(case/('control-processed-'+q['id']+'.json'))

def diagnostic_rpc(command):
 # Unlike c.command/rpc, unmapped reads are a returned observation, not an exception.
 c.f.write((command+'\n').encode());c.f.flush();return json.loads(c.f.readline())

def context_commands(r):
    mask = 4294967295 if r['ss_ar'] & 16384 else 65535
    sp = r['esp'] & mask
    frame = (r['ebp'] & mask) - 64 & mask
    pc = r['cs_base'] + r['eip'] & 4294967295
    stack = r['ss_base'] + sp & 4294967295
    fp = r['ss_base'] + frame & 4294967295
    return [f'memr {pc} 128 linear 1', f'memr {stack} {min(512, mask - sp + 1)} linear 1', f'memr {fp} {min(256, mask - frame + 1)} linear 1', 'regs']

def service_control():
 req=case/'control-request.json'
 if req.exists():
  q=json.loads(req.read_text())
  if q.get('mode')in ['read-only-diagnostic','capture-current-context']:
   import re
   assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id']);ans=[];commands=[]
   if q['mode']=='capture-current-context':
    r=diagnostic_rpc('regs');ans.append(r);commands.append('regs');assert r.get('ok')
    q['commands']=context_commands(r)
   for cmd in q['commands']:
    match=re.fullmatch(r'memr (0x[0-9a-fA-F]+|[0-9]+) ([0-9]+) linear 1',cmd)
    if cmd in ['info','regs','w9f stats']or(match and 1<=int(match[2])<=4096):ans.append(diagnostic_rpc(cmd));commands.append(cmd)
    else:ans.append({'ok':False,'rejected':cmd});commands.append(cmd)
   write(f'windows/{tag}/control-response-'+q['id']+'.json',{'UTC':now(),'UID':uid.hex(),'read_only':True,'commands':commands,'responses':ans,'expected_unmapped_reads_not_fatal':True,'context_capture_version':2,'SS_DB_controls_SP_width':True})
   req.rename(case/('control-processed-'+q['id']+'.json'))
  else:ordinary_service_control()
 flag=case/'stop-after-native-shutdown.json'
 if flag.exists():
  decision=json.loads(flag.read_text());assert decision['UID']==uid.hex()
  ref=read('Me-native-shutdown-reference.json');assert sha(ref['screenshot'])==ref['screenshot_sha256'];screen('explicit-native-shutdown-check')
  if sha(case/'explicit-native-shutdown-check.png')==ref['screenshot_sha256']:
   global shutdown,outcome
   shutdown=True;outcome='native_shutdown_certified_after_installation_diagnostic_without_worker_result'
   write(f'windows/{tag}/explicit-native-shutdown.json',{'UTC':now(),'UID':uid.hex(),'reference':ref,'worker_phases':globals().get('phases',[]),'no_hard_reset':True})
   raise SystemExit('Exact native safe-shutdown image verified; preserving results and quitting.')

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

 sys.path.insert(0,str(E/'integration-round1/source'));from export_handler_traces import export_handler_traces
 traces=export_handler_traces(rpc,case,read(f'windows/{tag}/full-PF-scope.json'))
 write(f'windows/{tag}/handler-trace-export.json',{'traces':traces,'export_complete':True,'UID':uid.hex()})
 write(f'windows/{tag}/generator-dump-complete.json',{'UID':uid.hex(),'compressed_streams_verified':True,'objects':count,'ISO_modified':False})




def dump_api(name):
 meta=rpc('eapi metadata');rows=[]
 for at in range(0,meta['records'],16):rows.extend(rpc(f'eapi records {at} 16')['records'])
 write(f'windows/{tag}/'+name,{'UID':uid.hex(),'metadata':meta,'records':rows})

_original_dump_api=dump_api
def dump_api(name):
 _original_dump_api(name)
 if name!='API-native-preflight.json':return
 # Let the helper finish save/FlushFileBuffers and enter ready(7), never command7.
 ready7=False
 for settle in range(250):
  if loc.valid(mail,7):ready7=True;break
  b.step(20)
 screen('preflight-inspection')
 write(f'windows/{tag}/preflight-inspection-needed.json',{'UTC':now(),'UID':uid.hex(),'ready7_after_native_save':ready7,'game_phase_not_released':True,'native_audio_success_not_yet_asserted':True,'one_TCP':True})
 for gate in range(9000):
  flag=case/'preflight-inspected.json'
  if flag.exists():
   assert json.loads(flag.read_text())['UID']==uid.hex();return
  time.sleep(0.2);service_control()
  if gate%100==0:
   print('Native preflight inspection gate',gate,flush=True)
   require('native-audio-API-control-inspection',0)
 raise RuntimeError('Preflight inspection not completed; no game success claim')


def phase_limit_gate(current_phase, current_tick):
 if current_tick < 700: return
 flag=case/f'phase{current_phase}-limit-cleared.json'
 if flag.exists():
  assert json.loads(flag.read_text())['UID']==uid.hex();return
 screen(f'phase{current_phase}-limit-inspection')
 write(f'windows/{tag}/phase{current_phase}-limit-paused.json',{'UTC':now(),'UID':uid.hex(),'tick':current_tick,'not_Windows_failure':True,'no_reset_or_termination':True})
 while not flag.exists():
  time.sleep(0.2);service_control()
 assert json.loads(flag.read_text())['UID']==uid.hex()


_base_service_control=service_control
def _export_requested_api():
 qfile=case/'API-snapshot-request.json'
 if not qfile.exists():return
 q=json.loads(qfile.read_text());import re
 assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
 try:dump_api('API-request-'+q['id']+'.json')
 except Exception as error:write(f'windows/{tag}/API-request-error-'+q['id']+'.json',{'error':str(error),'instrument_error_not_Windows_failure':True})
 qfile.rename(case/('API-request-processed-'+q['id']+'.json'))
def service_control():
 _base_service_control();_export_requested_api()
 if not(case/'inspection-needed.json').exists()or(case/'inspected.json').exists()or globals().get('tick',0)<7000:return
 if not(case/'long-inspection-paused.json').exists():write(f'windows/{tag}/long-inspection-paused.json',{'UID':uid.hex(),'tick':tick,'no_reset':True})
 while not(case/'inspected.json').exists() and not(case/'inspection-limit-cleared.json').exists():
  time.sleep(0.2);_base_service_control();_export_requested_api()

from application_r6_services import install as install_R6_services
install_R6_services(globals())

try:
 initial=c.command('info');assert initial['cpu_family']=='Am386DX'and initial['mem_kb']==32768 and len(initial['hdd'])==2
 from ne_fastload import parse
 mod=parse(Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes())
 rpc(f"w9g config {mod['fastload_start']} {mod['fastload_length']if mod['fastload_enabled']else 0}")
 for sg in mod['segments']:
  if sg['file_start']:rpc(f"w9g segment {sg['index']} {sg['file_start']} {sg['file_body_size']} {sg['fixup_bytes']}")
 for t in watch:rpc(f"w9p watch {t['id']} {t['offset']} {t['prefix']} {t['mask']}")
 rpc('w9p on');assert rpc('w9p stats')['enabled']
 write(f'windows/{tag}/instrument-startup.json',{'UTC':now(),'UID':uid.hex(),'watches_registered':len(watch),'w9p_enabled_before_ml_and_steps':True,'observer_sha256':sha(E/'integration-round2/emulator-guid-bind/app/86Box-win9x-profiler.exe')})
 rpc('ml on')
 loc=mailmod.Locator(b,uid)
 for tick in range(3600):
  b.step(1000);service_control()
  if tick%60==0:
   require('apps-startup',0);screen('startup-current');
   if tick%60==0:screen('startup-'+str(tick));write(f'windows/{tag}/startup-progress.json',{'UTC':now(),'tick':tick,'info':c.command('info'),'regs':c.command('regs')})
   mail=loc.locate();write(f'windows/{tag}/locator.json',loc.events);print('Me app startup',c.command('info')['ms'],flush=True)
   if mail is not None:break
 if mail is None:raise RuntimeError('Native worker/mailbox not reached; classify startup/instrument before inferring Windows failure')
 phases=[]
 for phase in [1,2,3,7]:
  for settle in range(120):
   if loc.valid(mail,phase):break
   b.step(20)
  assert loc.valid(mail,phase),'Native phase transition not ready'
  if phase in [3,7]:
   if phase==3: addresses=struct.unpack_from('<6I',(E/'windows/me-apps-4/phase3-mailbox.bin').read_bytes(),400*4)
   else: addresses=struct.unpack('<6I',b.read_phys(mail+400*4,24))
   targets=[(0,addresses[0],4,1,2,-1),(1,addresses[1],3,-1,-1,1),(2,addresses[2],3,-1,-1,1),(3,addresses[3],4,-1,-1,-1),(4,addresses[4],3,-1,-1,2)]
   if phase==7:
    layout=read('integration-round2/R5-sound-method-layout.json');soundbase=addresses[2]-layout['DSCreate_RVA']
    targets += [(row['id'],soundbase+row['RVA'],row['argc'],-1,-1,row['outarg'])for row in layout['rows']]
    targets += [(15,0x49df1d,0,-1,-1,-1)]
    extra=read('integration-round2/R5-graphics-file-targets.json');targets += [(row['id'],row['address'],row['argc'],row['s0'],-1,-1)for row in extra['rows']]
   for ident,addr,argc,s0,s1,out in targets:
    if addr:rpc(f'eapi target {ident} {addr} {argc} {s0} {s1} {out}')
   write(f'windows/{tag}/API-targets.json',{'UID':uid.hex(),'targets':targets,'names':['MessageBoxA','DirectDrawCreate','DirectSoundCreate','MessageBoxW','IDirectDraw.QueryInterface'],'provider_addresses_from_native_preflight':True,'provisional_historical_addresses_require_phase3_validation':phase==3,'guest_hooks':False})
   rpc('eapi on')
  rpc(f'w9j phase {phase}');rpc('w9p reset');rpc('w9p on');assert rpc('w9p stats')['enabled'];rpc(f'w9ram phase {mail} {uid.hex()} {phase}');done=False;last_stage=-1
  for tick in range(800):
   phase_limit_gate(phase,tick)
   b.step(1000);service_control();data=b.read_phys(mail,4096);h=mailmod.header(data,uid);assert h,'Mailbox lifetime/identity changed'
   stage=struct.unpack_from('<I',data,330*4)[0];native_substage=struct.unpack_from('<I',data,331*4)[0]
   if phase==7 and stage!=last_stage:screen('game-stage'+str(stage));last_stage=stage
   if h.done>=phase:done=True;break
   if tick%20==0:
    require('application-phase'+str(phase),0);print('Application phase',phase,'emu_seconds',tick,'stage',stage,'native_substage',native_substage,flush=True);screen('active-current')
  stats=rpc('w9p stats');assert stats['enabled'];screen('phase'+str(phase));(case/f'phase{phase}-mailbox.bin').write_bytes(data);phases.append({'phase':phase,'completed':done,'native_diagnostic_errors':struct.unpack_from('<I',data,24)[0],'counters':stats,'sites':qualify(c,stats,watch)});write(f'windows/{tag}/phase-results.json',phases);print('Application phase',phase,'completed',done,flush=True)
  assert done,'Native phase timeout; not automatically a Windows failure'
  if phase==3:
   actual=struct.unpack_from('<6I',data,400*4);dump_api('API-native-preflight.json')
   write(f'windows/{tag}/API-positive-control-addresses.json',{'UID':uid.hex(),'provisional':list(addresses),'actual_native':list(actual),'addresses_match':list(addresses)==list(actual),'record_HRESULT_validation_still_required':True})
  if phase==1:
   screen('hardware-inspection');write(f'windows/{tag}/hardware-inspection-needed.json',{'UID':uid.hex(),'phase':1,'reason':'Inspect native PnP audio/drive initialization before proceeding. Use this single controller for any explicit keys; no second connection.'})
   for gate in range(9000):
    flag=case/'hardware-inspected.json'
    if flag.exists():
     assert read(f'windows/{tag}/hardware-inspected.json')['UID']==uid.hex();break
    time.sleep(0.2);service_control()
    if gate%20==0:screen('hardware-inspection-current');print('Hardware inspection gate',gate,flush=True);require('native-hardware-inspection',0)
   else:raise RuntimeError('Native hardware inspection not completed; no sound success claim')

 # Wait for model inspection through a file, using this same client for any inputs.
 screen('game-inspection');write(f'windows/{tag}/inspection-needed.json',{'UID':uid.hex(),'instruction':'Inspect game-inspection.png and earlier phase screenshots; release by matching inspected.json, or use the existing single-controller request queue for explicit keys.','phase':7})
 for tick in range(9000):
  p=case/'inspected.json'
  if p.exists():
   decision=read(f'windows/{tag}/inspected.json');assert decision['UID']==uid.hex();break
  time.sleep(0.2);service_control()
  if tick%100==0:
   require('application-inspection-gate',0);screen('game-inspection-current');dump_api('API-inspection-current.json');print('Application inspection gate',tick,flush=True)
 else:raise RuntimeError('Model inspection gate timed out, preserving evidence; no game success claim')
 dump_api('API-final.json');rpc('eapi off');write(f'windows/{tag}/post-inspection-sites.json',{'stats':rpc('w9p stats'),'sites':qualify(c,rpc('w9p stats'),watch)});dump_generator()
 assert loc.valid(mail,8);rpc(f'w9ram phase {mail} {uid.hex()} 8');ref=read('Me-native-shutdown-reference.json');assert sha(ref['screenshot'])==ref['screenshot_sha256']
 for tick in range(240):
  b.step(1000);service_control()
  if tick%5==0:
   screen('shutdown-current')
   if sha(case/'shutdown-current.png')==ref['screenshot_sha256']:shutdown=True;break
 outcome='application_trial_native_shutdown_verified'if shutdown else'native_shutdown_requested_not_verified'
except Exception as ex:
 failure={'type':type(ex).__name__,'error':str(ex)};outcome='instrument_or_native_test_pending_not_automatic_OS_failure';write(f'windows/{tag}/instrument-error.json',failure)
finally:
 try:
  screen('final');write(f'windows/{tag}/fault-statistics.json',rpc('w9f stats'));result={'UTC':now(),'UID':uid.hex(),'outcome':outcome,'failure':failure,'native_shutdown_verified':shutdown,'one_VM_one_controller':True,'window_visible':False,'Windows_optimizations_applied':False,'game_binary_modified':False,'phases':locals().get('phases',[]),'two_existing_images_no_new_raw':True};write(f'windows/{tag}/results.json',result)
  write(str(data_case.relative_to(E)/'results.json'),{'UTC':now(),'role':'Data volume in the Me test, not an FE boot','native_shutdown_verified':shutdown,'same_VM_result':str(case/'results.json'),'FE_functional_validation':False,'no_FE_Windows_binary_optimization':True})
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close();sample('application-trial-closed',True)
print('Application outcome',outcome,flush=True)
