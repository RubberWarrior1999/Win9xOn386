"""Qualify original FormCreate completion, not a synthetic return or breakpoint."""
from pathlib import Path
import sys,json,struct,ast,hashlib
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';sys.path.insert(0,str(E/'source'));from common import *
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import pefile
src=(R/'source/qualify_iid_calls.py').read_text(encoding='utf-8');fn=next(v for v in ast.parse(src).body if isinstance(v,ast.FunctionDef)and v.name=='fingerprint');exec(compile(ast.Module(body=[fn],type_ignores=[]),'same-byte-fingerprint','exec'))
from fingerprint_memo import wrap
fingerprint=wrap(fingerprint,fn)
f=sys.argv[1];assert Path(f).name==f and f.startswith('API-')and f.endswith('.json')
s=json.loads((E/'windows/me-apps-10'/f).read_text());assert s['UID']=='422b1d819165bca5d22f0be982f1cd73';p=P.parent/'StreetChaves_1.5A/Chaves.exe';assert sha(p)=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8';pe=pefile.PE(str(p));rows=[]
native_id=read('integration-round2/Me10-game-native-identity.json');assert native_id['UID']==s['UID']
for r in s['records']:
 if r['id']!=15:continue
 before=fingerprint(pe,0x49df1d,0x400000,r['before']);after=fingerprint(pe,r['retpc'],0x400000,r['after'])if r['returned']else {'pass':False}
 identity=r['fs_base']==native_id['FS_base'] and r['cr3']==native_id['CR3']
 stack=bool(r['returned']and r['after'][26]==(r['esp']+4)&0xffffffff)
 good=bool(identity and before['pass']and after['pass']and stack and r['returned']and not r['unreadable']and r.get('return_event',0)>r.get('entry_event',0)>0)
 rows.append({'index':r['index'],'qualified_original_initialization_return':good,'provider_entry_fingerprint':before,'game_caller_fingerprint':after,'matches_current_game_identity':identity,'return_stack_plus4':stack,'entry_ms':r['entry_ms'],'return_ms':r['return_ms'],'entry_event':r['entry_event'],'return_event':r['return_event'],'return_PC':hex(r['retpc']),'not_HRESULT':True})
out={'UTC':now(),'UID':s['UID'],'snapshot':f,'original_FormCreate_return_observed':any(v['qualified_original_initialization_return']for v in rows),'rows':rows,'game_or_guest_code_not_modified':True,'menu_not_implied_by_initialization_return':True};dest=R/('Me10-init-qualified-'+Path(f).stem+'.json');assert not dest.exists();dest.write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
