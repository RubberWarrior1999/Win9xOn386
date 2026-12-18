"""Single-boot exact-folder proof; other components retain their own reports."""
from pathlib import Path
import sys,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
case=E/'windows/me-explorer-3';prep=read('windows/me-explorer-3/preparation.json');res=read('windows/me-explorer-3/results.json');uid=bytes.fromhex(prep['run_id']);f=fat_class()(case/'disk.img')
try:
 raw=f.read('R10U31.BIN');assert raw and raw[16:32]==uid;magic,n,errors,boot=struct.unpack_from('<4I',raw);assert magic==0x10e0da7a and boot==1
 rows=[list(struct.unpack_from('<8I',raw,256+32*j))for j in range(n)];folder=next(r[1:]for r in rows if r[0]==22);close=next(r[1:]for r in rows if r[0]==26);title=raw[128:256].split(b'\0')[0].decode('cp1252');fixtures=[]
 for name in ['ONE.TXT','TWO.TXT','THREE.TXT']:
  data=f.read('R10EU4/'+name);assert data==b'Private R10e folder fixture.\r\n';fixtures.append({'name':name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
finally:f.close()
comp=zlib.compress(raw,9);assert zlib.decompress(comp)==raw;(case/'native-folder-report.zlib').write_bytes(comp)
menu=None
if(case/'menu-visual-boot1.json').exists():
 menu=read('windows/me-explorer-3/menu-visual-boot1.json');assert menu['UID']==uid.hex()and sha(menu['screenshot'])==menu['screenshot_sha256']
out={'UTC':now(),'UID':uid.hex(),'native_errors':errors,'folder_title':title,'folder_runtime':{'WinExec':folder[0],'window':folder[1],'list_control':folder[2],'item_count':folder[3],'message_timeouts':folder[4],'visible':folder[5]},'fixtures_verified_from_closed_disk':fixtures,'exact_private_folder_pass':errors==0 and 'R10EU4'in title.upper()and folder[3]==3 and bool(folder[5])and close[0]==0,'native_shutdown_verified':res['native_shutdown_verified'],'Start_menu_visual_proof':menu,'source_report_sha256':hashlib.sha256(raw).hexdigest(),'not_a_DirectX_or_native_reboot_repetition':True,'raw_rows':rows}
visual=read('windows/me-explorer-3/folder-visual-boot1.json');assert visual['UID']==uid.hex()and sha(visual['screenshot'])==visual['screenshot_sha256']
out.update(folder_visual_proof=visual,file_content_painting_validated=visual['file_icons_or_names_painted'],full_Explorer_validation_complete=False,remaining='Folder is identified and enumerated, but file icons/names are not painted in the observed screenshot. No prolonged stability or game validation.')
write('integration-round1/Me-exact-folder-validation.json',out);write('windows/me-explorer-3/native-analysis.json',out)
print(json.dumps({k:v for k,v in out.items()if k not in['raw_rows','Start_menu_visual_proof']},indent=2),flush=True)
