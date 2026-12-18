"""Observe only future existing-controller commands; never issue or cancel a VM command."""
import __main__ as main
import time
assert main.tag=='me-apps-8' and main.uid.hex()=='e9e70eae3f9397e46dedcfaf0727faf6'
assert not(main.case/'command-progress-service-installed.json').exists()
code=r'''
_original_observed_command=c.command
_command_progress_count=0
_command_progress_tail=[]
def _observe_existing_command(command):
 global _command_progress_count
 _command_progress_count+=1
 serial=_command_progress_count;started=time.monotonic()
 event={'UTC':now(),'serial':serial,'command':command,'complete':False}
 _command_progress_tail.append(event)
 if len(_command_progress_tail)>16:del _command_progress_tail[:-16]
 write(f'windows/{tag}/command-progress-current.json',{'UID':uid.hex(),'total_observed_commands':serial,'tail':_command_progress_tail,'no_additional_RPC':True})
 try:
  answer=_original_observed_command(command)
  event.update(complete=True,wall_seconds=time.monotonic()-started,ok=answer.get('ok'),emulated_ms=answer.get('ms'))
  return answer
 except Exception as error:
  event.update(complete=True,wall_seconds=time.monotonic()-started,type=type(error).__name__,error=str(error))
  raise
 finally:
  write(f'windows/{tag}/command-progress-current.json',{'UID':uid.hex(),'total_observed_commands':serial,'tail':_command_progress_tail,'no_additional_RPC':True})
c.command=_observe_existing_command
'''
exec(compile(code,'Me8-host-existing-command-progress-only','exec'),main.__dict__)
main.write(f'windows/{main.tag}/command-progress-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/command_progress_service.py'),'no_RPC_during_install':True,'no_extra_commands_resets_or_guest_changes':True})
