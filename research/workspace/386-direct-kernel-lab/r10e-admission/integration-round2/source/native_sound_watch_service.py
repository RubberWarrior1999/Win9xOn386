"""Two passive native IDirectSound method watches, using observed vtable provenance."""
import __main__ as main
assert main.tag=='me-apps-8' and main.uid.hex()=='e9e70eae3f9397e46dedcfaf0727faf6'
assert not(main.case/'native-sound-watch-service-installed.json').exists()
code=r'''
_service_before_native_sound_watch=_service_before_long_inspection
def _native_sound_watch_service():
 request=case/'native-sound-watch-request.json'
 if request.exists():
  q=json.loads(request.read_text());assert q['UID']==uid.hex()
  preparation=read('integration-round2/Me8-native-sound-watch-preparation.json')
  assert preparation['UID']==uid.hex()and preparation['live_prefixes_exact']
  results=[]
  try:
   for row in preparation['rows']:
    assert row['id']in[7,8]
    answer=c.command(f"eapi target {row['id']} {row['address']} {row['argc']} -1 -1 {row['outarg']}")
    assert answer['ok'];results.append(row)
   write(f'windows/{tag}/native-sound-watch-armed.json',{'UTC':now(),'UID':uid.hex(),'targets':results,'no_guest_code_changes':True,'late_entry_scope_no_retroactive_calls':True,'not_a_buffer_or_playback_success_claim':True})
  except Exception as error:
   write(f'windows/{tag}/native-sound-watch-error.json',{'UTC':now(),'UID':uid.hex(),'type':type(error).__name__,'error':str(error),'partially_armed_targets':results,'instrument_error_not_Windows_failure':True})
  request.rename(case/'native-sound-watch-processed.json')
 _service_before_native_sound_watch()
_service_before_long_inspection=_native_sound_watch_service
'''
exec(compile(code,'Me8-two-observed-native-sound-methods','exec'),main.__dict__)
main.write(f'windows/{main.tag}/native-sound-watch-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/native_sound_watch_service.py'),'same_controller_no_RPC_on_install':True,'available_inside_prolonged_guard':True})
