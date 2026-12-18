"""Read-only attribution of the original game's close-time exception dialog."""
from pathlib import Path
import ast, hashlib, json, struct, sys, datetime
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';C=E/'windows/me-apps-9'
sys.path.insert(0,str(E/'source'))
from common import P
from checkpoint_view import fat_view
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import pefile
tree=ast.parse((R/'source/qualify_iid_calls.py').read_text(encoding='utf-8'))
fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='fingerprint')
exec(compile(ast.Module(body=[fn],type_ignores=[]),'shared-read-only-fingerprint','exec'))
snap=json.loads((C/'API-request-068a982424d5ee46.json').read_text())
assert snap['UID']=='28ffbfc002255206c5ab3a71abba01c7'
fat=fat_view(E/'windows/me-apps-7')
try:raw=fat.read('WINDOWS/SYSTEM/USER32.DLL')
finally:fat.close()
provider=pefile.PE(data=raw)
game=P.parent/'StreetChaves_1.5A/Chaves.exe';payload=game.read_bytes()
assert hashlib.sha256(payload).hexdigest()=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8'
gpe=pefile.PE(data=payload)
addr=dict((r[0],r[1]) for r in json.loads((C/'API-targets.json').read_text())['targets'])[0]
rva=next(s.address for s in provider.DIRECTORY_ENTRY_EXPORT.symbols if s.name==b'MessageBoxA')
rows=[]
for row in snap['records']:
 if row['id']!=0:continue
 before=fingerprint(provider,addr,addr-rva,row['before'])
 after=fingerprint(gpe,row['retpc'],gpe.OPTIONAL_HEADER.ImageBase,row['after']) if row['returned'] else {'pass':False}
 qualified=bool(before['pass'] and after['pass'] and row['returned'] and not row['unreadable'] and row['return_event']>row['entry_event']>0)
 rows.append({'index':row['index'],'provider':before,'game_return':after,'qualified':qualified,'text':row['s0'],'caption':row['s1'],'flags':row['args'][3],'return_value':row['retval'],'entry_ms':row['entry_ms'],'return_ms':row['return_ms'],'return_PC':hex(row['retpc']),'FS_base':hex(row['fs_base']),'CR3':hex(row['cr3'])})
original=Path('C:/Users/user/Downloads/StreetChaves_1.5A/analisis_estatico_20260929/resultados/formulario.json')
obj=json.loads(original.read_text())
def named(x,name):
 if isinstance(x,dict):
  if x.get('name')==name:return x
  for v in x.values():
   found=named(v,name)
   if found is not None:return found
 elif isinstance(x,list):
  for v in x:
   found=named(v,name)
   if found is not None:return found
music=named(obj,'DXWaveListMusica');assert music
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'UID':snap['UID'],'snapshot':'API-request-068a982424d5ee46.json','rows':rows,'game_SHA256':hashlib.sha256(payload).hexdigest(),'USER32_SHA256':hashlib.sha256(raw).hexdigest(),'original_close_candidate':{'entry':'0x49E27C','index_instruction':'0x49E294 MOV EDX,1','indexed_call':'0x49E299 CALL 0x449F54','component_field':'TForm1+0x318 DXWaveListMusica, collection +0x28','serialized_music_item_count':len(music['properties']['Items']),'normal_music_load_uses_index':0,'runtime_count_at_throw_not_captured':True,'causal_classification':'Strong static candidate matching the close-time range error; throw-site stack/count not captured, so not a fully traced first cause'},'normal_exit_not_certified_by_this_dialog':True,'game_patch_applied':False,'ISO_modified':False}
dest=R/'Me9-close-dialog-qualified.json'
with dest.open('x',encoding='utf-8') as f:json.dump(out,f,indent=2)
print(json.dumps({'dialogs':len(rows),'qualified':[r['qualified'] for r in rows],'original_serialized_music_items':len(music['properties']['Items']),'no_guest_changes':True}))
