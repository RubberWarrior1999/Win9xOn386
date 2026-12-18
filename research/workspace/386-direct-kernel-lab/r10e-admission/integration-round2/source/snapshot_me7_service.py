"""One-shot export through the existing controller at its held service boundary."""
import __main__ as main
assert main.tag == 'me-apps-7'
assert main.uid.hex() == '90988392aad08eb76fcced52ee7b17a3'
assert not (main.case/'generator-snapshot-service-installed.json').exists()
source = r'''
_service_before_generator_snapshot = _service_before_native_journal
def _generator_snapshot_service():
 _service_before_generator_snapshot()
 request=case/'generator-snapshot-request.json'
 if not request.exists(): return
 q=json.loads(request.read_text());assert q['UID']==uid.hex()
 assert not(case/'generator-snapshot-attempt.json').exists()
 require('bounded-Me7-current-workload-export',200_000_000)
 write(f'windows/{tag}/generator-snapshot-attempt.json',{'UTC':now(),'UID':uid.hex(),'one_controller':True,'no_CPU_steps_or_guest_writes':True})
 try:
  dump_api('API-before-native-recovery.json')
  stats=rpc('w9p stats')
  write(f'windows/{tag}/sites-before-native-recovery.json',{'UID':uid.hex(),'stats':stats,'sites':qualify(c,stats,watch)})
  dump_generator()
  write(f'windows/{tag}/generator-snapshot-result.json',{'UTC':now(),'UID':uid.hex(),'complete':True,'phase3_not_completed':True,'actual_game_not_launched':True})
 except Exception as error:
  write(f'windows/{tag}/generator-snapshot-result.json',{'UTC':now(),'UID':uid.hex(),'complete':False,'type':type(error).__name__,'error':str(error),'partial_files_retained':True,'not_Windows_failure':True})
 request.rename(case/'generator-snapshot-processed.json')
_service_before_native_journal=_generator_snapshot_service
'''
exec(compile(source, 'Me7-one-shot-preserved-workload-export', 'exec'), main.__dict__)
main.write(f'windows/{main.tag}/generator-snapshot-service-installed.json', {
    'UTC': main.now(), 'UID': main.uid.hex(),
    'source_SHA256': main.sha(main.E/'integration-round2/source/snapshot_me7_service.py'),
    'no_RPC_during_install': True, 'same_existing_controller': True,
})
