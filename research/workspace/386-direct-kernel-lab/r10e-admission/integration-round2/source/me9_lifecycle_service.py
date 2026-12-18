"""Bounded passive original VCL/game lifecycle markers, existing controller only."""
import __main__ as main
assert main.tag=='me-apps-9' and main.uid.hex()=='28ffbfc002255206c5ab3a71abba01c7'
assert not(main.case/'lifecycle-service-installed.json').exists()
code=r'''
_ordinary_before_lifecycle=ordinary_service_control

def ordinary_service_control():
 qfile=case/'lifecycle-watch-request.json'
 if qfile.exists():
  q=json.loads(qfile.read_text());assert q['UID']==uid.hex() and q['enabled']in[True,False]
  targets=[(16,0x49ed44,'Original TForm1.DXTimer1Timer'),(17,0x443da4,'Original VCL application Run entry'),(18,0x443c10,'Original VCL HandleMessage')];answers=[]
  for ident,addr,name in targets:answers.append({'id':ident,'name':name,'address':addr if q['enabled'] else 0,'argc':0,'response':rpc(f'eapi target {ident} {addr if q["enabled"] else 0} 0 -1 -1 -1')})
  write(f'windows/{tag}/lifecycle-watch-'+('armed'if q['enabled']else'disabled')+'.json',{'UTC':now(),'UID':uid.hex(),'targets':answers,'no_guest_code_changes':True,'entry_and_return_fingerprints_still_required':True,'not_HRESULT_calls':True})
  qfile.rename(case/('lifecycle-watch-processed-'+('on'if q['enabled']else'off')+'.json'))
 _ordinary_before_lifecycle()
'''
exec(compile(code,'Me9-passive-original-lifecycle-markers','exec'),main.__dict__)
main.write(f'windows/{main.tag}/lifecycle-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/me9_lifecycle_service.py'),'same_controller_no_RPC_on_install':True})
