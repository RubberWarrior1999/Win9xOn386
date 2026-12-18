"""Queue read-only API snapshots at the existing single-controller service boundary."""
import __main__ as main
from pathlib import Path
assert main.tag == 'me-apps-7' and main.uid.hex() == '90988392aad08eb76fcced52ee7b17a3'
assert Path(main.__file__).resolve().name == 'run_cx486_application.py'
assert not (main.case / 'API-snapshot-service-installed.json').exists()
code = r'''
_service_before_API_snapshot = service_control
def service_control():
 _service_before_API_snapshot()
 request = case/'API-snapshot-request.json'
 if not request.exists(): return
 q=json.loads(request.read_text())
 import re
 assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
 require('read-only-native-API-progress-snapshot',5_000_000)
 dump_api('API-progress-'+q['id']+'.json')
 request.rename(case/('API-snapshot-processed-'+q['id']+'.json'))
'''
exec(compile(code, 'Me7-queued-readonly-API-snapshot', 'exec'), main.__dict__)
main.write(f'windows/{main.tag}/API-snapshot-service-installed.json', {
    'UTC': main.now(), 'UID': main.uid.hex(),
    'source_sha256': main.sha(main.E/'integration-round2/source/api_snapshot_request_extension.py'),
    'no_RPC_during_install': True, 'existing_client_only': True,
    'guest_CPU_OS_game_unmodified': True,
})
