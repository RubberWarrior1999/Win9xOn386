"""Install bounded host observers before a single Am386 controller starts stepping."""
from pathlib import Path
import ast

def install(g):
 assert g['tag']=='me-apps-10' and g['uid'].hex()=='422b1d819165bca5d22f0be982f1cd73'
 case=g['case'];R=g['E']/'integration-round2'
 assert not(case/'R6-services-installed.json').exists()
 names=['command_progress_service.py','me9_bounded_observation_service.py','me9_bounded_loading_service.py','me9_init_boundary_service.py','me9_lifecycle_service.py']
 origins=[]
 for name in names:
  path=R/'source'/name;tree=ast.parse(path.read_text(encoding='utf-8'))
  node=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='code' for t in n.targets))
  code=ast.literal_eval(node.value)
  if name=='me9_bounded_loading_service.py':
   old="row['id'] in [0,3,9,16,18]";assert code.count(old)==1;code=code.replace(old,"row['id'] in [0,3,9,15,16,18,19,20]")
  exec(compile(code,'R6-reused-bounded-host-service:'+name,'exec'),g)
  origins.append({'path':str(path),'SHA256':g['sha'](path),'outer_old_process_assertions_not_executed':True})
 code=r'''
_ordinary_before_R6_probes=ordinary_service_control
def ordinary_service_control():
 request=case/'profile-snapshot-request.json'
 if request.exists():
  import re
  q=json.loads(request.read_text());assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
  stats=rpc('w9p stats')
  write(f"windows/{tag}/profile-snapshot-{q['id']}.json",{'UID':uid.hex(),'UTC':now(),'label':str(q.get('label',''))[:120],'stats':stats,'sites':qualify(c,stats,watch),'no_counter_reset':True,'no_CPU_steps':True})
  request.rename(case/f"profile-snapshot-processed-{q['id']}.json")
 request=case/'close-watch-request.json'
 if request.exists():
  q=json.loads(request.read_text());assert q['UID']==uid.hex() and q['enabled'] in [True,False]
  answers=[]
  for ident,address,name in [(19,0x49e27c,'Original FormClose'),(20,0x449f54,'Original wave-list indexed getter')]:
   answers.append({'id':ident,'name':name,'address':address if q['enabled'] else 0,'response':rpc(f"eapi target {ident} {address if q['enabled'] else 0} 0 -1 -1 -1")})
  write(f"windows/{tag}/close-watch-{'armed' if q['enabled'] else 'disabled'}.json",{'UID':uid.hex(),'UTC':now(),'targets':answers,'code_fingerprints_and_runtime_collection_count_still_required':True,'guest_code_modified':False})
  request.rename(case/f"close-watch-processed-{'on' if q['enabled'] else 'off'}.json")
 _ordinary_before_R6_probes()
'''
 exec(compile(code,'R6-bounded-profile-and-close-observers','exec'),g)
 g['write'](f"windows/{g['tag']}/R6-services-installed.json",{'UID':g['uid'].hex(),'UTC':g['now'](),'source_SHA256':g['sha'](Path(__file__)),'reused_code':origins,'RPCs_on_install':0,'new_TCP_or_VM':False,'no_guest_patches':True,'max_audio_milliseconds':1000,'max_loading_native_seconds':120,'command_progress_tail_limit':16})
