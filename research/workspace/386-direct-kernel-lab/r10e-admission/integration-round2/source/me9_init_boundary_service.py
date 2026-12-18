"""One passive original TForm1.FormCreate final-RET marker, no guest code writes."""
import __main__ as main
assert main.tag=='me-apps-9' and main.uid.hex()=='28ffbfc002255206c5ab3a71abba01c7'
assert not(main.case/'init-boundary-service-installed.json').exists()
code=r'''
_ordinary_before_init_boundary=ordinary_service_control

def ordinary_service_control():
 qfile=case/'init-boundary-watch-request.json'
 if qfile.exists():
  q=json.loads(qfile.read_text());assert q['UID']==uid.hex()
  response=rpc('eapi target 15 4841245 0 -1 -1 -1')
  write(f'windows/{tag}/init-boundary-watch-armed.json',{'UTC':now(),'UID':uid.hex(),'address':4841245,'RVA':646941,'id':15,'name':'Original TForm1.FormCreate final RET','argc':0,'stack_contract':'Entry at finalRET: ESP points to ordinary return address; observe nextPC/ESP+4 with sameCS/FS/CR3. No HRESULT interpretation.','response':response,'byte_fingerprint_still_required_at_observation':True,'guest_code_unmodified':True})
  qfile.rename(case/'init-boundary-watch-processed.json')
 _ordinary_before_init_boundary()
'''
exec(compile(code,'Me9-passive-FormCreate-completion-marker','exec'),main.__dict__)
main.write(f'windows/{main.tag}/init-boundary-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/me9_init_boundary_service.py'),'same_controller_no_RPC_on_install':True})
