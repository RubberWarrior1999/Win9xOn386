"""Separate observed lifecycle entries, qualified returns and actual visible gameplay."""
from pathlib import Path
import sys,json,ast,struct,hashlib,collections
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';sys.path.insert(0,str(E/'source'));from common import *
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import pefile
src=(R/'source/qualify_iid_calls.py').read_text(encoding='utf-8');fn=next(v for v in ast.parse(src).body if isinstance(v,ast.FunctionDef)and v.name=='fingerprint');exec(compile(ast.Module(body=[fn],type_ignores=[]),'same-byte-fingerprint','exec'))
from fingerprint_memo import wrap
fingerprint=wrap(fingerprint,fn)
f=sys.argv[1];assert Path(f).name==f and f.startswith('API-')and f.endswith('.json')
s=json.loads((E/'windows/me-apps-10'/f).read_text());assert s['UID']=='422b1d819165bca5d22f0be982f1cd73';p=P.parent/'StreetChaves_1.5A/Chaves.exe';assert sha(p)=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8';pe=pefile.PE(str(p));targets={16:(0x49ed44,'TForm1.DXTimer1Timer'),17:(0x443da4,'VCL application Run'),18:(0x443c10,'VCL HandleMessage')};rows=[]
native_id=read('integration-round2/Me10-game-native-identity.json');assert native_id['UID']==s['UID']
for r in s['records']:
 if r['id']not in targets:continue
 address,name=targets[r['id']];before=fingerprint(pe,address,0x400000,r['before']);after=fingerprint(pe,r['retpc'],0x400000,r['after'])if r['returned']else {'pass':False}
 identity=r['fs_base']==native_id['FS_base'] and r['cr3']==native_id['CR3'];stack_return=r['before'][59]==r['retpc'];caller_section=any(v.Characteristics&0x20000000 and v.VirtualAddress<=r['retpc']-0x400000<v.VirtualAddress+v.Misc_VirtualSize for v in pe.sections)
 entry=bool(before['pass']and identity and not r['unreadable']and stack_return and caller_section and r['entry_event']>0)
 returned=bool(entry and r['returned']and after['pass']and r['after'][26]==(r['esp']+4)&0xffffffff and r['return_event']>r['entry_event'])
 rows.append({'index':r['index'],'id':r['id'],'name':name,'qualified_entry_only':entry,'qualified_return':returned,'provider_entry_fingerprint':before,'caller_return_fingerprint':after,'live_stack_return_matches':stack_return,'caller_in_original_game_CODE_section':caller_section,'current_game_identity_matches':identity,'entry_ms':r['entry_ms'],'return_ms':r['return_ms'],'entry_event':r['entry_event'],'return_event':r['return_event'],'Self_EAX':hex(r['before'][22]),'Sender_EDX':hex(r['before'][24]),'return_PC':hex(r['retpc']),'not_HRESULT':True})
out={'UTC':now(),'UID':s['UID'],'snapshot':f,'metadata':s['metadata'],'rows':rows,'qualified_entries_by_name':dict(collections.Counter(v['name']for v in rows if v['qualified_entry_only'])),'scope':'Entries require original entry-code fingerprint,currentgame identity and matching live stack return to its executable CODE. Full caller-byte fingerprint is available only after a qualified return. Retry attempts retained; no FPS, menu or audio conclusion from method entry alone.'};dest=R/('Me10-lifecycle-qualified-'+Path(f).stem+'.json');assert not dest.exists();dest.write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps({'output':str(dest),'entries':out['qualified_entries_by_name'],'rows':len(rows)}))
