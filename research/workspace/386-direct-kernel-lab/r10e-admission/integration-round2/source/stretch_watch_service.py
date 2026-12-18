"""Arm one already supported read-only API observer target at a safe service boundary."""
import __main__ as main
assert main.tag=='me-apps-8' and main.uid.hex()=='e9e70eae3f9397e46dedcfaf0727faf6'
assert not(main.case/'stretch-watch-service-installed.json').exists()
code=r'''
_service_before_stretch_watch=service_control
def service_control():
 _service_before_stretch_watch()
 request=case/'stretch-watch-request.json'
 if not request.exists():return
 q=json.loads(request.read_text());assert q['UID']==uid.hex()
 preparation=read('integration-round2/Me8-StretchBlt-watch-preparation.json')
 assert preparation['live_prefix32_exact'] and not preparation['configured']
 assert all(row[0]!=5 for row in read(f'windows/{tag}/API-targets.json')['targets'])
 try:
  answer=c.command(f"eapi target 5 {preparation['address']} 11 -1 -1 -1")
  assert answer['ok']
  write(f'windows/{tag}/stretch-watch-armed.json',{'UTC':now(),'UID':uid.hex(),'address':preparation['address'],'id':5,'argc_for_stdcall_return':11,'recorded_arguments':10,'argument11_ROP_not_captured':True,'earlier_inflight_calls_not_retroactively_observed':True,'guest_code_or_registers_not_changed':True})
 except Exception as error:
  write(f'windows/{tag}/stretch-watch-error.json',{'UTC':now(),'UID':uid.hex(),'type':type(error).__name__,'error':str(error),'instrument_failure_not_Windows_failure':True})
 request.rename(case/'stretch-watch-processed.json')
'''
exec(compile(code,'Me8-one-readonly-graphics-watch','exec'),main.__dict__)
main.write(f'windows/{main.tag}/stretch-watch-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/stretch_watch_service.py'),'no_RPC_during_install':True,'no_new_optimization_candidate':True})
