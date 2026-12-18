from pathlib import Path
E=Path(__file__).resolve().parents[2];I=E/'integration-round1';R=E/'integration-round2'
base=(I/'source/run_folder_identity.py').read_text();cut=base.index("try:\n initial=c.command('info')")
prefix=base[:cut].replace("tag.startswith('me-explorer-')","tag.startswith('me-apps-')").replace("E/'emulator-api/app/86Box-win9x-profiler.exe'","E/'integration-round1/emulator-me-bind/app/86Box-win9x-profiler.exe'")
prefix=prefix.replace('Me-native-Explorer-two-boots','Me-original-application-and-delayed-paint').replace('Actual Explorer shell and DirectX interfaces; native reboot and persistence, no optimization installed','Delayed painting, original Street Chaves, actual call HRESULTs and generated-code observation; no Windows optimization')
gen=(I/'source/run_me_binding_v2.py').read_text();a=gen.index('def dump_generator():');z=gen.index('\nb=Back();',a);prefix+=gen[a:z]+'\n'
prefix=prefix.replace('from export_handler_traces import export_handler_traces',"sys.path.insert(0,str(E/'integration-round1/source'));from export_handler_traces import export_handler_traces")
body=r'''
def dump_api(name):
 meta=rpc('eapi metadata');rows=[]
 for at in range(0,meta['records'],16):rows.extend(rpc(f'eapi records {at} 16')['records'])
 write(f'windows/{tag}/'+name,{'UID':uid.hex(),'metadata':meta,'records':rows})
try:
 initial=c.command('info');assert initial['cpu_family']=='Am386DX'and initial['mem_kb']==32768 and len(initial['hdd'])==2
 from ne_fastload import parse
 mod=parse(Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes())
 rpc(f"w9g config {mod['fastload_start']} {mod['fastload_length']if mod['fastload_enabled']else 0}")
 for sg in mod['segments']:
  if sg['file_start']:rpc(f"w9g segment {sg['index']} {sg['file_start']} {sg['file_body_size']} {sg['fixup_bytes']}")
 rpc('ml on')
 loc=mailmod.Locator(b,uid)
 for tick in range(900):
  b.step(1000);service_control()
  if tick%10==0:
   require('apps-startup',0);screen('startup-current');mail=loc.locate();write(f'windows/{tag}/locator.json',loc.events);print('Me app startup',c.command('info')['ms'],flush=True)
   if mail is not None:break
 if mail is None:raise RuntimeError('Native worker/mailbox not reached; classify startup/instrument before inferring Windows failure')
 phases=[]
 for phase in [1,2,3,7]:
  for settle in range(120):
   if loc.valid(mail,phase):break
   b.step(20)
  assert loc.valid(mail,phase),'Native phase transition not ready'
  if phase==7:
   addresses=struct.unpack('<6I',b.read_phys(mail+400*4,24));targets=[(0,addresses[0],4,1,2,-1),(1,addresses[1],3,-1,-1,1),(2,addresses[2],3,-1,-1,1),(3,addresses[3],4,-1,-1,-1),(4,addresses[4],3,-1,-1,2)]
   for ident,addr,argc,s0,s1,out in targets:
    if addr:rpc(f'eapi target {ident} {addr} {argc} {s0} {s1} {out}')
   write(f'windows/{tag}/API-targets.json',{'UID':uid.hex(),'targets':targets,'names':['MessageBoxA','DirectDrawCreate','DirectSoundCreate','MessageBoxW','IDirectDraw.QueryInterface'],'provider_addresses_from_native_preflight':True,'guest_hooks':False})
   rpc('eapi on')
  rpc(f'w9j phase {phase}');rpc('w9p reset');rpc('w9p on');assert rpc('w9p stats')['enabled'];rpc(f'w9ram phase {mail} {uid.hex()} {phase}');done=False;last_stage=-1
  for tick in range(800):
   b.step(1000);service_control();data=b.read_phys(mail,4096);h=mailmod.header(data,uid);assert h,'Mailbox lifetime/identity changed'
   stage=struct.unpack_from('<I',data,330*4)[0]
   if phase==7 and stage!=last_stage:screen('game-stage'+str(stage));last_stage=stage
   if h.done>=phase:done=True;break
   if tick%20==0:
    require('application-phase'+str(phase),0);print('Application phase',phase,'emu_seconds',tick,'stage',stage,flush=True);screen('active-current')
  stats=rpc('w9p stats');assert stats['enabled'];screen('phase'+str(phase));(case/f'phase{phase}-mailbox.bin').write_bytes(data);phases.append({'phase':phase,'completed':done,'native_diagnostic_errors':struct.unpack_from('<I',data,24)[0],'counters':stats,'sites':qualify(c,stats,watch)});write(f'windows/{tag}/phase-results.json',phases);print('Application phase',phase,'completed',done,flush=True)
  assert done,'Native phase timeout; not automatically a Windows failure'
 # Wait for model inspection through a file, using this same client for any inputs.
 screen('game-inspection');write(f'windows/{tag}/inspection-needed.json',{'UID':uid.hex(),'instruction':'Inspect game-inspection.png and earlier phase screenshots; release by matching inspected.json, or use the existing single-controller request queue for explicit keys.','phase':7})
 for tick in range(900):
  p=case/'inspected.json'
  if p.exists():
   decision=read(f'windows/{tag}/inspected.json');assert decision['UID']==uid.hex();break
  b.step(1000);service_control()
  if tick%20==0:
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
  screen('final');result={'UTC':now(),'UID':uid.hex(),'outcome':outcome,'failure':failure,'native_shutdown_verified':shutdown,'one_VM_one_controller':True,'window_visible':False,'Windows_optimizations_applied':False,'game_binary_modified':False,'phases':locals().get('phases',[]),'two_existing_images_no_new_raw':True};write(f'windows/{tag}/results.json',result)
  write('windows/fe-appdata-1/results.json',{'UTC':now(),'role':'Data volume in the Me test, not an FE boot','native_shutdown_verified':shutdown,'same_VM_result':str(case/'results.json'),'FE_functional_validation':False,'no_FE_Windows_binary_optimization':True})
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close();sample('application-trial-closed',True)
print('Application outcome',outcome,flush=True)
'''
out=R/'source/run_application.py';assert not out.exists();source=prefix+body;compile(source,str(out),'exec');out.write_text(source,encoding='utf-8');print('Single-controller offscreen application trial prepared.')
