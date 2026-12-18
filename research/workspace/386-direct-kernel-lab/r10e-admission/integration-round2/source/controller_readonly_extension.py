"""CPython remote-exec extension for our own controller. No VM RPC during installation.

RPC work is queued and executed only at its existing service_control boundary,
after a prior command response has been consumed. No second TCP connection.
"""
import __main__ as main
from pathlib import Path
assert main.tag=='me-apps-6' and main.uid.hex()=='1cb5bfb2df475865eca0dd00ad5bd810'
assert Path(main.__file__).resolve().name=='run_recovery_application.py'
code=r'''
_previous_service_control=service_control
def service_control():
 req=case/'control-request.json'
 if req.exists():
  q=json.loads(req.read_text())
  if q.get('mode')=='read-only-diagnostic':
   import re
   assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
   ans=[]
   for cmd in q['commands']:
    match=re.fullmatch(r'memr (0x[0-9a-fA-F]+|[0-9]+) ([0-9]+) linear 1',cmd)
    if cmd in ['info','regs','w9f stats']:ans.append(c.command(cmd))
    elif match and 1<=int(match[2])<=4096:ans.append(c.command(cmd))
    else:ans.append({'ok':False,'rejected':cmd})
   write(f'windows/{tag}/control-response-'+q['id']+'.json',{'UTC':now(),'UID':uid.hex(),'read_only':True,'commands':q['commands'],'responses':ans})
   req.rename(case/('control-processed-'+q['id']+'.json'))
   return
 _previous_service_control()
 # Optional explicit clean-stop gate: exact safe-shutdown reference required.
 flag=case/'stop-after-native-shutdown.json'
 if flag.exists():
  decision=json.loads(flag.read_text());assert decision['UID']==uid.hex()
  ref=read('Me-native-shutdown-reference.json');assert sha(ref['screenshot'])==ref['screenshot_sha256']
  screen('explicit-native-shutdown-check')
  if sha(case/'explicit-native-shutdown-check.png')==ref['screenshot_sha256']:
   global shutdown,outcome
   shutdown=True;outcome='native_shutdown_certified_after_installation_diagnostic_without_worker_result'
   write(f'windows/{tag}/explicit-native-shutdown.json',{'UTC':now(),'UID':uid.hex(),'reference':ref,'native_worker_phases_completed':locals().get('phases',[]),'no_hard_reset':True})
   raise SystemExit('Exact native safe-shutdown image verified; controller finally preserves results and quits.')

_previous_mailbox_locate=loc.locate
_mailbox_poll_calls=0
def _less_frequent_mailbox_locate(*args,**kwargs):
 global _mailbox_poll_calls
 _mailbox_poll_calls+=1
 if (_mailbox_poll_calls-1)%6:
  loc.events.append({'status':'scan_throttled_by_controller_policy','phase':kwargs.get('phase',1)})
  return None
 return _previous_mailbox_locate(*args,**kwargs)
loc.locate=_less_frequent_mailbox_locate
write(f'windows/{tag}/controller-readonly-extension-installed.json',{'UTC':now(),'UID':uid.hex(),'source':str(E/'integration-round2/source/controller_readonly_extension.py'),'source_sha256':sha(E/'integration-round2/source/controller_readonly_extension.py'),'mechanism':'CPython3.14official remote_exec into own controller; only service_control function and locator polling wrapper changed','one_TCP_client':True,'no_RPC_during_extension_installation':True,'new_read_only_commands':['regs','info','w9f stats','memr address1..4096bytes linear1'],'mailbox_physical_scan_period_emulated_seconds':60,'old_period':10,'guest_waits_indefinitely_at_ready1':True,'retirement_observer_kept_enabled':True,'Windows_CPU_or_game_code_changed':False})
'''
exec(compile(code,'Me6-owned-controller-readonly-extension','exec'),main.__dict__)
