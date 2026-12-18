"""Read-only original game asset-open timeline with provider/caller fingerprints."""
from pathlib import Path
import sys,json,struct,hashlib,ast,collections
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import pefile
src=(R/'source/qualify_iid_calls.py').read_text(encoding='utf-8');fn=next(n for n in ast.parse(src).body if isinstance(n,ast.FunctionDef)and n.name=='fingerprint');exec(compile(ast.Module(body=[fn],type_ignores=[]),'same-fingerprint','exec'))
from fingerprint_memo import wrap
fingerprint=wrap(fingerprint,fn)
filename=sys.argv[1];assert Path(filename).name==filename
case=E/'windows/me-apps-10';snap=json.loads((case/filename).read_text());assert snap['UID']=='422b1d819165bca5d22f0be982f1cd73'
fat=fat_view(E/'windows/me-apps-7')
try:raw=fat.read('WINDOWS/SYSTEM/KERNEL32.DLL')
finally:fat.close()
pe=pefile.PE(data=raw);addr=next(v[1]for v in json.loads((case/'API-targets.json').read_text())['targets']if v[0]==6);rva=next(v.address for v in pe.DIRECTORY_ENTRY_EXPORT.symbols if v.name==b'CreateFileA');base=addr-rva
game=P.parent/'StreetChaves_1.5A/Chaves.exe';assert sha(game)=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8';gp=pefile.PE(str(game))
rows=[];seen=set();counts=collections.Counter()
for r in snap['records']:
 if r['id']!=6:continue
 a=fingerprint(pe,addr,base,r['before']);b=fingerprint(gp,r['retpc'],gp.OPTIONAL_HEADER.ImageBase,r['after'])if r['returned']else {'pass':False}
 good=bool(r['returned']and not r['unreadable']and a['pass']and b['pass']and r.get('return_event',0)>r.get('entry_event',0)>0)
 key=(r['return_event'],r['cr3'],r['fs_base'],r['esp'],r['retpc'],r['s0']);duplicate=good and key in seen
 if good and not duplicate:seen.add(key);counts[r['s0'].replace('\\','/').split('/')[0]]+=1
 rows.append({'index':r['index'],'filename':r['s0'],'entry_ms':r['entry_ms'],'return_ms':r['return_ms'],'handle':hex(r['retval'])if r['returned']else None,'qualified_return':good,'duplicate_retry_return':duplicate,'open_succeeded':good and r['retval']!=0xffffffff,'provider_fingerprint':a,'game_caller_fingerprint':b})
unique_assets={}
for row in rows:
 if row['open_succeeded'] and not row['duplicate_retry_return']:
  normalized=row['filename'].replace(chr(92),'/').lower();directory=normalized.split('/')[0];unique_assets.setdefault(directory,set()).add(normalized)
out={'UTC':now(),'UID':snap['UID'],'snapshot':filename,'metadata':snap['metadata'],'provider_SHA256':hashlib.sha256(raw).hexdigest(),'qualified_counts_by_first_path_component':dict(counts),'unique_successful_paths_by_directory':{k:len(v)for k,v in unique_assets.items()},'rows':rows,'asset_open_is_not_full_decode_or_menu_evidence':True,'preferred_base_two_module_scope':True}
dest=R/('Me10-qualified-file-progress-'+Path(filename).stem+'.json');assert not dest.exists();dest.write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps({'output':str(dest),'counts':dict(counts),'last_qualified':[r for r in rows if r['qualified_return']][-3:]},indent=2))
