"""API exports remain available inside the prolonged safe inspection hold."""
import __main__ as main
assert main.tag=='me-apps-8' and main.uid.hex()=='e9e70eae3f9397e46dedcfaf0727faf6'
assert hasattr(main,'_service_before_long_inspection')
assert not(main.case/'API-request-service-installed.json').exists()
code=r'''
_service_before_requested_API_snapshot=_service_before_long_inspection
def _service_requested_API_snapshot():
 _service_before_requested_API_snapshot()
 request=case/'API-snapshot-request.json'
 if not request.exists():return
 q=json.loads(request.read_text());import re
 assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
 try:
  if q.get('action','full')=='full':
   dump_api('API-request-'+q['id']+'.json')
  elif q['action']=='tail':
   metadata=rpc('eapi metadata');at=max(0,metadata['records']-16)
   rows=rpc(f'eapi records {at} 16')['records']if metadata['records']else []
   write(f'windows/{tag}/API-request-'+q['id']+'.json',{'UTC':now(),'UID':uid.hex(),'metadata':metadata,'first_exported_index':at,'tail_only':True,'records':rows})
  else:raise ValueError('Only full or tail API export')
 except Exception as error:
  write(f'windows/{tag}/API-request-error-'+q['id']+'.json',{'UTC':now(),'UID':uid.hex(),'type':type(error).__name__,'error':str(error),'instrument_observation_unavailable_not_Windows_failure':True})
 request.rename(case/('API-request-processed-'+q['id']+'.json'))
_service_before_long_inspection=_service_requested_API_snapshot
'''
exec(compile(code,'Me8-safe-held-API-request-export','exec'),main.__dict__)
main.write(f'windows/{main.tag}/API-request-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/api_snapshot_me8_service.py'),'same_controller_no_RPC_on_install':True,'available_inside_long_inspection_guard':True})
