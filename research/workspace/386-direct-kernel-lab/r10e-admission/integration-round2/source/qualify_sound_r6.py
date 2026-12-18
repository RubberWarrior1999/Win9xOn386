"""Read-only R5 DSOUND qualification; native calls are not playback evidence."""
from pathlib import Path
import ast,sys,struct,json,hashlib
E=Path(__file__).resolve().parents[2];R=E/'integration-round2'
sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import pefile
src=(R/'source/qualify_iid_calls.py').read_text(encoding='utf-8')
fn=next(n for n in ast.parse(src).body if isinstance(n,ast.FunctionDef) and n.name=='fingerprint')
exec(compile(ast.Module(body=[fn],type_ignores=[]),'shared-fingerprint','exec'))
from fingerprint_memo import wrap
fingerprint=wrap(fingerprint,fn)
filename=sys.argv[1];assert Path(filename).name==filename and filename.endswith('.json')
case=E/'windows/me-apps-10';prep=json.loads((case/'preparation.json').read_text());snap=json.loads((case/filename).read_text());assert snap['UID']==prep['run_id']
fat=fat_view(E/'windows/me-apps-7')
try:raw=fat.read('WINDOWS/SYSTEM/DSOUND.DLL')
finally:fat.close()
pe=pefile.PE(data=raw);layout=json.loads((R/'R5-sound-method-layout.json').read_text());assert hashlib.sha256(raw).hexdigest()==layout['provider_SHA256']
targets={v[0]:v[1] for v in json.loads((case/'API-targets.json').read_text())['targets']};base=targets[2]-layout['DSCreate_RVA']
game=P.parent/'StreetChaves_1.5A/Chaves.exe';assert sha(game)=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8';gpe=pefile.PE(str(game))
names={2:'DirectSoundCreate',**{v['id']:v['name'] for v in layout['rows']+layout['deferred_high_frequency_rows']}}
rows=[];groups=set();counts={}
for r in snap['records']:
 if r['id'] not in names:continue
 before=fingerprint(pe,targets[r['id']],base,r['before']);after=fingerprint(gpe,r['retpc'],gpe.OPTIONAL_HEADER.ImageBase,r['after']) if r['returned'] else {'pass':False}
 good=bool(r['returned'] and not r['unreadable'] and before['pass'] and after['pass'] and r.get('return_event',0)>r.get('entry_event',0)>0)
 key=(r['id'],r['fs_base'],r['cr3'],r['retpc'],r['esp'],r.get('return_event'),tuple(r['args']))
 duplicate=good and key in groups
 if good and not duplicate:groups.add(key);counts[names[r['id']]]=counts.get(names[r['id']],0)+1
 rows.append({'index':r['index'],'method':names[r['id']],'provider_fingerprint':before,'game_return_fingerprint':after,'qualified_return':good,'duplicate_retry_return':duplicate,'HRESULT':hex(r['retval']) if r['returned'] else None,'outvalue':hex(r['outvalue']),'entry_ms':r.get('entry_ms'),'return_ms':r.get('return_ms'),'entry_event':r.get('entry_event'),'return_event':r.get('return_event'),'args':r.get('args'),'FS_base':hex(r['fs_base']),'CR3':hex(r['cr3']),'return_PC':hex(r['retpc'])})
out={'UTC':now(),'UID':snap['UID'],'snapshot':filename,'metadata':snap['metadata'],'provider_SHA256':hashlib.sha256(raw).hexdigest(),'base':hex(base),'qualified_unique_return_counts':counts,'qualified_unique_S_OK_counts':{name:sum(v['method']==name and v['qualified_return'] and not v['duplicate_retry_return'] and v['HRESULT']=='0x0' for v in rows)for name in counts},'qualified_failures':[v for v in rows if v['qualified_return'] and not v['duplicate_retry_return'] and v['HRESULT']!='0x0'],'rows':rows,'native_playback_not_implied_by_successful_APIs':True,'late_outvalue_not_entry_time_descriptor':True}
dest=R/('Me10-sound-qualified-'+Path(filename).stem+'.json');assert not dest.exists();dest.write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps({'file':str(dest),'counts':counts,'records':len(rows)}))
