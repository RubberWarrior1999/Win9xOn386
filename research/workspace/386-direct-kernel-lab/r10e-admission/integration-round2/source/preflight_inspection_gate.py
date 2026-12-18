"""Add a host-only inspection gate after real native preflight, before game extraction."""
import __main__ as main
from pathlib import Path
assert main.tag=='me-apps-7' and main.uid.hex()=='90988392aad08eb76fcced52ee7b17a3'
assert Path(main.__file__).resolve().name=='run_cx486_application.py'
code=r'''
_original_dump_api=dump_api
def dump_api(name):
 _original_dump_api(name)
 if name!='API-native-preflight.json':return
 # Let the helper finish save/FlushFileBuffers and enter ready(7), never command7.
 ready7=False
 for settle in range(250):
  if loc.valid(mail,7):ready7=True;break
  b.step(20)
 screen('preflight-inspection')
 write(f'windows/{tag}/preflight-inspection-needed.json',{'UTC':now(),'UID':uid.hex(),'ready7_after_native_save':ready7,'game_phase_not_released':True,'native_audio_success_not_yet_asserted':True,'one_TCP':True})
 for gate in range(9000):
  flag=case/'preflight-inspected.json'
  if flag.exists():
   assert json.loads(flag.read_text())['UID']==uid.hex();return
  time.sleep(0.2);service_control()
  if gate%100==0:
   print('Native preflight inspection gate',gate,flush=True)
   require('native-audio-API-control-inspection',0)
 raise RuntimeError('Preflight inspection not completed; no game success claim')
'''
exec(compile(code,'Me7-host-native-preflight-inspection-gate','exec'),main.__dict__)
main.write(f'windows/{main.tag}/preflight-gate-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source':str(main.E/'integration-round2/source/preflight_inspection_gate.py'),'source_sha256':main.sha(main.E/'integration-round2/source/preflight_inspection_gate.py'),'before_game_phase':True,'no_CPU_Guest_OS_or_game_code_change':True,'same_controller_TCP':True,'no_RPC_during_installation':True})
