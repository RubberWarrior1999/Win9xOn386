"""Mount only our certified tiny data floppy, using the paused controller's existing client."""
import __main__ as main
from pathlib import Path
assert main.tag == 'me-apps-7' and main.uid.hex() == '90988392aad08eb76fcced52ee7b17a3'
assert not (main.case/'native-health-media-service-installed.json').exists()
code = r'''
_service_before_health_media = _service_before_native_journal
def _health_media_service():
 _service_before_health_media()
 request=case/'native-health-media-request.json'
 if not request.exists():return
 q=json.loads(request.read_text());import re
 assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
 media=read('integration-round2/native-health-floppy-preparation.json')
 assert media['parent_run_UID']==uid.hex() and q['probe_UID']==media['probe_UID']
 path=Path(media['image']).resolve();assert path.is_relative_to((E/'integration-round2/guest-native-health-r1').resolve())
 before=c.command('info')
 if q['action']=='load':
  assert sha(path)==media['initial_image_SHA256']
  assert not before['floppy'],'Refuse to replace any existing floppy medium'
  response=c.command('fdd load 0 '+str(path))
 elif q['action']=='eject':
  assert any(x['drive']==0 and Path(x['file']).resolve()==path for x in before['floppy'])
  response=c.command('fdd eject 0')
 else:raise ValueError('Only certified health data load/eject is allowed')
 after=c.command('info');assert before['ms']==after['ms'] and before['cdrom']==after['cdrom'] and before['hdd']==after['hdd']
 write(f'windows/{tag}/native-health-media-response-'+q['id']+'.json',{'UTC':now(),'UID':uid.hex(),'probe_UID':media['probe_UID'],'action':q['action'],'response':response,'before':before,'after':after,'no_reset_or_guest_step':True,'ISO_and_hard_disk_media_unchanged':True})
 request.rename(case/('native-health-media-processed-'+q['id']+'.json'))
_service_before_native_journal=_health_media_service
'''
compile(code, 'Me7-certified-native-health-data-floppy-service', 'exec')
exec(compile(code, 'Me7-certified-native-health-data-floppy-service', 'exec'), main.__dict__)
main.write(f'windows/{main.tag}/native-health-media-service-installed.json', {
    'UTC': main.now(), 'UID': main.uid.hex(),
    'source_sha256': main.sha(main.E/'integration-round2/source/native_health_media_service.py'),
    'same_TCP_controller': True, 'no_RPC_during_install': True,
    'one_certified_diagnostic_floppy_only': True,
})
