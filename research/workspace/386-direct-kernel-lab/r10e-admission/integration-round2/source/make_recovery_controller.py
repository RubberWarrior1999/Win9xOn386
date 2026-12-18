"""Retain the controller used for Me5; create a corrected independent revision."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=(R/'source/run_audio_application.py').read_text()
s=s.replace('integration-round1/emulator-me-bind/app/86Box-win9x-profiler.exe','integration-round2/emulator-app-bind/app/86Box-win9x-profiler.exe')
needle="require('Me-original-application-and-delayed-paint',30_000_000)"
s=s.replace(needle,needle+"\ndata_case=Path(prep['secondary_existing_private_image']).resolve().parent\nassert data_case.is_relative_to((E/'windows').resolve()) and not(data_case/'results.json').exists()\nassert not(case/'results.json').exists()")
s=s.replace("rpc('ml on')","for t in watch:rpc(f\"w9p watch {t['id']} {t['offset']} {t['prefix']} {t['mask']}\")\n rpc('w9p on');assert rpc('w9p stats')['enabled']\n write(f'windows/{tag}/instrument-startup.json',{'UTC':now(),'UID':uid.hex(),'watches_registered':len(watch),'w9p_enabled_before_ml_and_steps':True,'observer_sha256':sha(E/'integration-round2/emulator-app-bind/app/86Box-win9x-profiler.exe')})\n rpc('ml on')",1)
s=s.replace('range(900):\n  b.step','range(3600):\n  b.step',1)
s=s.replace("require('apps-startup',0);screen('startup-current');mail=loc.locate();", "require('apps-startup',0);screen('startup-current');\n   if tick%60==0:screen('startup-'+str(tick));write(f'windows/{tag}/startup-progress.json',{'UTC':now(),'tick':tick,'info':c.command('info'),'regs':c.command('regs')})\n   mail=loc.locate();")
s=s.replace("if phase==7:\n   addresses=", "if phase in [3,7]:\n   if phase==3: addresses=struct.unpack_from('<6I',(E/'windows/me-apps-4/phase3-mailbox.bin').read_bytes(),400*4)\n   else: addresses=")
s=s.replace("'provider_addresses_from_native_preflight':True", "'provider_addresses_from_native_preflight':True,'provisional_historical_addresses_require_phase3_validation':phase==3")
s=s.replace("if phase==1:\n   screen", "if phase==3:\n   actual=struct.unpack_from('<6I',data,400*4);dump_api('API-native-preflight.json')\n   write(f'windows/{tag}/API-positive-control-addresses.json',{'UID':uid.hex(),'provisional':list(addresses),'actual_native':list(actual),'addresses_match':list(addresses)==list(actual),'record_HRESULT_validation_still_required':True})\n  if phase==1:\n   screen")
s=s.replace("b.step(1000);service_control()\n    if gate%20", "time.sleep(0.2);service_control()\n    if gate%20")
s=s.replace('for gate in range(900):','for gate in range(9000):')
s=s.replace("b.step(1000);service_control()\n  if tick%20==0:\n   require('application-inspection-gate'", "time.sleep(0.2);service_control()\n  if tick%100==0:\n   require('application-inspection-gate'")
s=s.replace('for tick in range(900):\n  p=case', 'for tick in range(9000):\n  p=case')
# A paused inspection gate accepts only explicitly queued bounded steps.
s=s.replace("cmd in['info','regs']or re.fullmatch", "cmd in['info','regs']or re.fullmatch(r'step (?:[1-9][0-9]{0,2}|1000)',cmd)or re.fullmatch")
s=s.replace("write('windows/fe-appdata-1/results.json'", "write(str(data_case.relative_to(E)/'results.json')")
s=s.replace("screen('final');result=", "screen('final');write(f'windows/{tag}/fault-statistics.json',rpc('w9f stats'));result=")
out=R/'source/run_recovery_application.py';assert not out.exists();compile(s,str(out),'exec');out.write_text(s)
print('Corrected controller created; startup watches, API positive control and volume association guarded.')
