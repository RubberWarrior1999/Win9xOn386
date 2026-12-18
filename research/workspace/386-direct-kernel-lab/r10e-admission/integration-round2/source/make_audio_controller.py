from pathlib import Path
R=Path(__file__).resolve().parents[1];s=(R/'source/run_application.py').read_text()
needle="  assert done,'Native phase timeout; not automatically a Windows failure'"
assert s.count(needle)==1
insert=r'''
  if phase==1:
   screen('hardware-inspection');write(f'windows/{tag}/hardware-inspection-needed.json',{'UID':uid.hex(),'phase':1,'reason':'Inspect native PnP audio/drive initialization before proceeding. Use this single controller for any explicit keys; no second connection.'})
   for gate in range(900):
    flag=case/'hardware-inspected.json'
    if flag.exists():
     assert read(f'windows/{tag}/hardware-inspected.json')['UID']==uid.hex();break
    b.step(1000);service_control()
    if gate%20==0:screen('hardware-inspection-current');print('Hardware inspection gate',gate,flush=True);require('native-hardware-inspection',0)
   else:raise RuntimeError('Native hardware inspection not completed; no sound success claim')
'''
s=s.replace(needle,needle+insert)
out=R/'source/run_audio_application.py';assert not out.exists();compile(s,str(out),'exec');out.write_text(s,encoding='utf-8')
print('Prepared same-controller hardware inspection before audio/game phases.')
