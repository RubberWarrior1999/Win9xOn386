"""Preserve a prolonged native test before the old inspection timeout can quit the VM."""
import __main__ as main
assert main.tag=='me-apps-8' and main.uid.hex()=='e9e70eae3f9397e46dedcfaf0727faf6'
assert not(main.case/'long-inspection-guard-installed.json').exists()
code=r'''
_service_before_long_inspection=service_control
def service_control():
 _service_before_long_inspection()
 if globals().get('phase')!=7 or globals().get('tick',0)<7500:return
 if not(case/'inspection-needed.json').exists()or(case/'inspected.json').exists():return
 flag=case/'inspection-limit-cleared.json'
 if flag.exists():
  assert json.loads(flag.read_text())['UID']==uid.hex();return
 if not(case/'long-inspection-paused.json').exists():
  screen('long-inspection-paused')
  write(f'windows/{tag}/long-inspection-paused.json',{'UTC':now(),'UID':uid.hex(),'gate_index':tick,'old_timeout':9000,'no_reset_or_termination':True,'manual_bounded_steps_still_available':True})
 while not flag.exists()and not(case/'inspected.json').exists():
  time.sleep(0.2);_service_before_long_inspection()
 if flag.exists():assert json.loads(flag.read_text())['UID']==uid.hex()
'''
exec(compile(code,'Me8-safe-prolonged-inspection-guard','exec'),main.__dict__)
main.write(f'windows/{main.tag}/long-inspection-guard-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/long_inspection_guard.py'),'same_controller_no_RPC_during_install':True,'prevents_unclean_old_inspection_timeout':True})
