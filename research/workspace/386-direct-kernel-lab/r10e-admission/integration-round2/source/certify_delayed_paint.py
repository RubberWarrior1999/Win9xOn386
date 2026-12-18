"""Manual observations recorded after both phase images were inspected."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
case=E/'windows/me-apps-4';uid=read('windows/me-apps-4/preparation.json')['run_id']
rows=[]
for phase,obs in [(1,'R10EU4 caption and 3objects/90bytes status present, white content pane; toolbar/address initialization incomplete.'),(2,'R10EU4 caption/address visible; three document icons with labels ONE, THREE, TWO; folder task pane and toolbar fully painted.')]:
 p=case/f'phase{phase}.png';rows.append({'phase':phase,'screenshot':str(p),'sha256':sha(p),'manual_observation':obs})
write('integration-round2/Explorer-delayed-paint-visual.json',{'UTC':now(),'UID':uid,'observations':rows,'phase1_wait_ms':5000,'phase2_additional_wait_ms':30000,'explicit_RedrawWindow_before_phase2':False,'three_file_icons_and_names_visually_confirmed':True,'DLL_or_graphics_configuration_changes_for_this_effect':False,'classification':'Delayed initialization/painting under ordinary message processing, finite same-Am386 test; not proof of exact scheduler cause or prolonged stability','old_white_screenshot_retained':True,'phase3_explicit_repaint_remains_a_separate_control':True})
print('Natural delayed painting visually confirmed before explicit redraw.',flush=True)
