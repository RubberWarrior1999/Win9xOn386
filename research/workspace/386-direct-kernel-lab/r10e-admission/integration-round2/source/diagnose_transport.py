from pathlib import Path
import sys,json,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
rows=[]
for tag in ['me-apps-4','fe-appdata-1']:
 f=fat_class()(E/'windows'/tag/'disk.img')
 try:
  cab=f.read('R10ESC.CAB');directory=f.find('R10ESC');rows.append({'case':tag,'CAB_present':cab is not None,'CAB_bytes':len(cab)if cab else 0,'CAB_sha256':hashlib.sha256(cab).hexdigest()if cab else None,'game_directory':directory,'root_game_names':[r['name']for r in f.directory()if r['name'].startswith('R10E')]})
 finally:f.close()
nv=E/'windows/me-apps-4/nvr/asus386.nvr';b=nv.read_bytes();out={'UTC':now(),'closed_disk_checks':rows,'CMOS_hdd_type_12':hex(b[0x12]),'CMOS_extended_C_19':b[0x19],'CMOS_extended_D_1A':b[0x1a],'CMOS_C_1B_23':b[0x1b:0x24].hex(),'CMOS_D_24_2C':b[0x24:0x2d].hex(),'conclusion':'Compare actual disk availability and BIOS geometry before blaming SetupIterateCabinet or game'}
write('integration-round2/game-transport-diagnosis.json',out);print(json.dumps(out,indent=2,default=str))
