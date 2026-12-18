"""Retrospective ABI proof of native counter windows; the integer field was not captured."""
from pathlib import Path
import sys,json,struct,hashlib,ast,datetime
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';C=E/'windows/me-apps-10'
sys.path.insert(0,str(E/'source'));from common import P
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import pefile
game=P.parent/'StreetChaves_1.5A/Chaves.exe';assert hashlib.sha256(game.read_bytes()).hexdigest()=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8'
pe=pefile.PE(str(game));pins={k.replace('\\','/'):v for k,v in json.loads((R/'Me10-validation-checkpoint-08-final.json').read_text())['files'].items()}
api=C/'API-final.json';assert hashlib.sha256(api.read_bytes()).hexdigest()==pins['windows/me-apps-10/API-final.json']
snap=json.loads(api.read_text());identity=json.loads((R/'Me10-game-native-identity.json').read_text());assert snap['UID']==identity['UID']
fn=next(x for x in ast.parse((R/'source/qualify_iid_calls.py').read_text()).body if isinstance(x,ast.FunctionDef)and x.name=='fingerprint')
exec(compile(ast.Module(body=[fn],type_ignores=[]),'shared-code-fingerprint','exec'))
# Exact original stack layout: OnIdle reserves8 bytes; calls446BB0, which pushesEBX then calls49ED44.
assert pe.get_data(0x46ab4,3).hex()=='83c4f8'
assert pe.get_data(0x46b06,3).hex()=='890424'
assert pe.get_data(0x46b2a,5).hex()=='8b08ff5138'
assert pe.get_data(0x46bb0,1).hex()=='53'
assert pe.get_data(0x46bc1,3).hex()=='ff5358'
good=[];bad=[];seen=set()
for row in snap['records']:
    if row['id']!=16 or not 1560569<=row['entry_ms']<=1692789:continue
    v=row['before'];proof=fingerprint(pe,0x49ed44,0x400000,v)
    ok=proof['pass'] and row['fs_base']==identity['FS_base'] and row['cr3']==identity['CR3']
    ok=ok and v[59]==row['retpc']==0x446bc4 and v[61]==0x446b2f and v[24]==v[25]==v[28]
    scaled,elapsed,tick=v[62],v[27],v[60]
    ok=ok and 0<scaled<0x80000000 and scaled%1000==0 and 1000<=elapsed<0x80000000
    if not ok:bad.append(row['index']);continue
    key=(v[28],tick)
    if key in seen:continue
    seen.add(key)
    good.append({'index':row['index'],'entry_ms':row['entry_ms'],'timer':v[28],
        'clock_start_ms':(tick-elapsed)&0xffffffff,'clock_end_ms':tick,'native_interval_ms':elapsed,
        'internal_dispatches':scaled//1000,'unrounded_internal_rate':scaled/elapsed,'code_fingerprint':proof})
stable=[x for n,x in enumerate(good)if n and x['clock_start_ms']==good[n-1]['clock_end_ms']]
count=sum(x['internal_dispatches']for x in stable);elapsed=sum(x['native_interval_ms']for x in stable)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'UID':snap['UID'],'CPU':'Am386DX40',
 'source_closed_checkpoint':'Me10-validation-checkpoint-08-final.json','API_final_SHA256':hashlib.sha256(api.read_bytes()).hexdigest(),
 'retrospective_not_new_Me11_data':True,'native_integer_counter_field_captured':False,
 'proof':'Original OnIdle stack locals at callback entry retain numerator*1000 atESP+12 and elapsed inEBP. ESP+4 is the original timeGetTime tick saved by446BB0 PUSH EBX; checked caller PCs446BC4/446B2F and original entry code/identity.',
 'first_post_transition_window_excluded':True,'qualified_combat_windows':stable,'rejected_indices':bad,
 'window_count':len(stable),'total_dispatches':count,'total_native_interval_ms':elapsed,
 'weighted_unrounded_internal_rate':count*1000/elapsed if elapsed else None,
 'min':min((x['unrounded_internal_rate']for x in stable),default=None),
 'max':max((x['unrounded_internal_rate']for x in stable),default=None),
 'native_FPS_integer':None,'not_an_independent_present_counter':True,'no_Quake_comparison':True,
 'Me11_current_native_counter_read_still_required':True,'Windows_optimizations':0,'ISO_changes':0}
dest=R/'Me10-retrospective-counter-windows.json';assert not dest.exists();dest.open('x').write(json.dumps(out,indent=2))
print(json.dumps({k:out[k]for k in ['window_count','total_dispatches','total_native_interval_ms','weighted_unrounded_internal_rate','min','max','native_FPS_integer']}))
