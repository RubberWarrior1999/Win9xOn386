"""Record manual observations only after the images were inspected."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
case=E/'windows/me-explorer-3';uid=read('windows/me-explorer-3/preparation.json')['run_id']
for phase,name,obs in [
 (1,'menu-visual-boot1.json',{'Start_menu_visible':True,'observations':'Start menu visibly open above Start button; Windows Me sidebar, Programs, Documents, Settings, Search, Help, Run, Log Off and Shut Down visible.'}),
 (2,'folder-visual-boot1.json',{'exact_folder_caption_visible':True,'caption':'R10EU4','status_item_count':3,'status_bytes':90,'file_icons_or_names_painted':False,'observations':'Caption and address show R10EU4 and status shows 3 objects/90 bytes. The content area is white. This is NOT proof of correctly painted file icons or names.'})]:
 p=case/f'boot1-phase{phase}.png';out=case/name;assert not out.exists()
 write('windows/me-explorer-3/'+name,{'UTC':now(),'UID':uid,'screenshot':str(p),'screenshot_sha256':sha(p),'method':'manual inspection of emitted PNG before this certificate was written',**obs})
print('Start visibly open; exact folder bound, contents painting unresolved.',flush=True)
