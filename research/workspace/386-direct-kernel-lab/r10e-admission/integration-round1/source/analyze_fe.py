"""Reuse finite pixel oracle on a current image or a verified delta view."""
from pathlib import Path
import sys,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
s=(E/'source/analyze_me_graphics.py').read_text().replace("tag.startswith('me-graphics-')","tag.startswith('fe-r10e-')")
needle="f=fat_class()(case/'disk.img')";assert needle in s
s=s.replace(needle,"f=fat_class()(case/'disk.img') if(case/'disk.img').exists() else fat_view(case)",1)
exec(compile(s,'FE-same-qualified-pixel-oracle','exec'))
data=(case/'mailbox-final.bin').read_bytes();assert data[0x3c0:0x3d0].hex()==uid
f=fat_class()(case/'disk.img') if(case/'disk.img').exists() else fat_view(case)
try:stored=f.read('R10ECUR.BIN')
finally:f.close()
assert stored==data[0x400:0x4c0]
names=['width','coloured','cursor_handle','cursor_last_error','class_atom','window_handle','mask_bitmap','colour_bitmap','register_last_error','window_last_error','moves_succeeded','moves_failed','messages_dispatched','unused','ShowCursor_count','unused2']
cursor=[dict(zip(names,struct.unpack_from('<16I',stored,64*k)))for k in range(3)]
assert all(r['cursor_handle'] and r['window_handle'] and r['class_atom'] and r['moves_succeeded']==72 and r['moves_failed']==0 for r in cursor)
write(f'windows/{tag}/cursor-analysis.json',{'UID':uid,'persisted_file_matches_fresh_signed_mailbox':True,'moves':sum(r['moves_succeeded']for r in cursor),'messages':sum(r['messages_dispatched']for r in cursor),'valid_windows':3,'cases':cursor,'pass':True})
print('Cursor:216 successful moves,3valid windows,persisted report verified',flush=True)
