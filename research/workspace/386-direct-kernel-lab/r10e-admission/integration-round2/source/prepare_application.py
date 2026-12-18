"""Move/reuse one closed private image, keeping its fully verified delta."""
from pathlib import Path
import sys,struct,os
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
from graphics_template_inventory import pefile
case=E/'windows/me-apps-4';assert case.exists()and not(case/'run-started.json').exists()
meta=read('integration-round2/guest-apps-r2/build.json');exe=R/'guest-apps-r2/R10EUX.EXE';assert sha(exe)==meta['exe_sha256']
m=json.loads((P.parent/'nt4-386-audit/performance-v51/StreetChaves-payload.json').read_text());cab=Path(m['cabinet']);assert sha(cab)==m['cabinet_sha256']and m['expanded_bytes']==50116403 and len(m['files'])==355
require('Me-private-app-payload',90_000_000)
data_case=E/'windows/fe-appdata-1';assert data_case.exists()and(data_case/'disk.img').exists()
f=fat_class()(case/'disk.img',True);imports=[]
try:
 free=sum(struct.unpack_from('<H',f.fat,2*c)[0]==0 for c in range(2,f.count+2))*f.cb;assert free>cab.stat().st_size+20_000_000
 assert f.find('R10EU4')and f.find('R10ESC')is None
 game=pefile.PE(str(P.parent/'StreetChaves_1.5A/Chaves.exe'))
 for d in game.DIRECTORY_ENTRY_IMPORT:
  name=d.dll.decode();raw=None;path=None
  for prefix in ['WINDOWS/SYSTEM/','WINDOWS/','']:
   raw=f.read(prefix+name)
   if raw:path=prefix+name;break
  row={'DLL':name,'path':path,'present':bool(raw),'missing_imports':[]}
  if raw:
   row['sha256']=hashlib.sha256(raw).hexdigest();p=pefile.PE(data=raw);exports={e.name for e in p.DIRECTORY_ENTRY_EXPORT.symbols if e.name};ordinals={e.ordinal for e in p.DIRECTORY_ENTRY_EXPORT.symbols}
   row['missing_imports']=[i.name.decode()if i.name else'#'+str(i.ordinal)for i in d.imports if(i.name and i.name not in exports)or(not i.name and i.ordinal not in ordinals)];p.close()
  imports.append(row)
 game.close()
 for name in ['WINDOWS/SYSTEM.INI','WINDOWS/WIN.INI']:
  data=f.read(name);(case/(name.split('/')[-1]+'.before.zlib')).write_bytes(zlib.compress(data,9))
 assert b'shell=Explorer.exe'in f.read('WINDOWS/SYSTEM.INI')
 f.write('R10EUX.EXE',exe.read_bytes());f.write('R10ESC.CAB',cab.read_bytes());assert sha(exe)==hashlib.sha256(f.read('R10EUX.EXE')).hexdigest()and hashlib.sha256(f.read('R10ESC.CAB')).hexdigest()==m['cabinet_sha256']
finally:f.close()
cfg=(case/'86box.cfg').read_text();assert 'hdd_02_fn'not in cfg and cfg.rsplit('[',1)[1].startswith('Hard disks]');cfg+='\nhdd_02_fn = '+str(data_case/'disk.img')+'\nhdd_02_ide_channel = 0:1\nhdd_02_parameters = 63, 16, 1024, 0, ide\nhdd_02_speed = ramdisk\n';(case/'86box.cfg').write_text(cfg)
prep=read('windows/me-apps-4/preparation.json');prep.update(run_id=meta['UID'],benchmark_sha256=meta['exe_sha256'],guest_variant='integration-round2/guest-apps-r2',purpose='Delayed Explorer painting then unmodified Street Chaves launch with actual API observation; no new Windows optimization',Windows_binary_optimizations_applied=False,guest_free_bytes_before=free,local_game_CAB_sha256=m['cabinet_sha256'],game_manifest=str(P.parent/'nt4-386-audit/performance-v51/StreetChaves-payload.json'),initial_HDD_sha256=sha(case/'disk.img'),secondary_existing_private_image=str(data_case/'disk.img'),game_destination='D:\\R10ESC',guest_phases={'1':'folder at5s','2':'natural delayed paint30s','3':'explicit repaint10s and legitimate API preflight','7':'original game extraction/launch; phases4..6 unused, done marker advances explicitly for the existing generator observer','8':'native close and shutdown'})
write('windows/me-apps-4/preparation.json',prep);write('integration-round2/StreetChaves-Me-static-imports.json',{'UTC':now(),'imports':imports,'all_imports_present':all(r['present']and not r['missing_imports']for r in imports),'executable_not_modified':True,'transport':'Existing12.35MB CAB, verified against original355file manifest; no new media download','sound_configuration':'none retained for first actual launch; active-device audio trial remains separate'})
sample('application-private-prepared',True);print('Me application trial ready:',meta['UID'],'guest free',free,'static imports',all(r['present']and not r['missing_imports']for r in imports),flush=True)
