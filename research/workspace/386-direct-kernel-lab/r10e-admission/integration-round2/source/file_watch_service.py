"""Observe asset-open progress through the same nonfaulting host API collector."""
import __main__ as main
assert main.tag=='me-apps-8' and main.uid.hex()=='e9e70eae3f9397e46dedcfaf0727faf6'
assert not(main.case/'file-watch-service-installed.json').exists()
code=r'''
_service_before_file_watch=service_control
def service_control():
 request=case/'file-watch-request.json'
 if request.exists():
  q=json.loads(request.read_text());assert q['UID']==uid.hex()
  preparation=read('integration-round2/Me8-CreateFileA-watch-preparation.json')
  assert preparation['live_prefix32_exact'] and not preparation['configured']
  assert all(row[0]!=6 for row in read(f'windows/{tag}/API-targets.json')['targets'])
  try:
   answer=c.command(f"eapi target 6 {preparation['address']} 7 0 -1 -1")
   assert answer['ok']
   write(f'windows/{tag}/file-watch-armed.json',{'UTC':now(),'UID':uid.hex(),'address':preparation['address'],'id':6,'argc':7,'ANSI_filename_argument':0,'file_contents_not_captured':True,'late_armed_no_prior_opens_claimed':True,'guest_code_or_registers_not_changed':True})
  except Exception as error:
   write(f'windows/{tag}/file-watch-error.json',{'UTC':now(),'UID':uid.hex(),'type':type(error).__name__,'error':str(error),'instrument_failure_not_Windows_failure':True})
  request.rename(case/'file-watch-processed.json')
 _service_before_file_watch()
'''
exec(compile(code,'Me8-private-asset-open-progress-watch','exec'),main.__dict__)
main.write(f'windows/{main.tag}/file-watch-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/file_watch_service.py'),'no_RPC_during_install':True,'no_new_optimization_candidate':True})
