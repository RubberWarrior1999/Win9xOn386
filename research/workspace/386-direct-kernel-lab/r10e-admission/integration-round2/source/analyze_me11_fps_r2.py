"""Certify original integer FPS and its native numerator/window; never estimate from video refresh."""
from pathlib import Path
import sys,json,struct,ast,math,hashlib,datetime,zlib
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';C=E/'windows/me-apps-11'
sys.path.insert(0,str(E/'source'));from common import P
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import pefile
UID='b6c909e32ffb44c78c293b3b318f5d7a'
game=P.parent/'StreetChaves_1.5A/Chaves.exe'
assert hashlib.sha256(game.read_bytes()).hexdigest()=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8'
pe=pefile.PE(str(game))
fn=next(x for x in ast.parse((R/'source/qualify_iid_calls.py').read_text()).body if isinstance(x,ast.FunctionDef)and x.name=='fingerprint')
exec(compile(ast.Module(body=[fn],type_ignores=[]),'same-original-code-fingerprint','exec'))
def stream(name):
    f=C/name
    if not f.exists():return []
    return [json.loads(x)for x in f.read_text().splitlines(keepends=True)if x.endswith('\n')]
events=stream('API-entry-events.jsonl');states=stream('FPS-timer-states.jsonl')
assert all(x['UID']==UID for x in events+states)
first=[x for x in events if x['id']==16 and fingerprint(pe,0x49ed44,0x400000,x['before'])['pass']]
identity=(first[0]['fs_base'],first[0]['cr3'])if first else None
producers={x['index']:x for x in events if x['id']==21}
seen=set();approved=[];rejected=[]
for state in states:
    row=producers.get(state['producer_index']);reasons=[]
    if row is None:rejected.append({'state':state,'reason':'Producer entry not yet completely serialized'});continue
    v=row['before'];raw=bytes.fromhex(state['timer_bytes']);words=struct.unpack('<24I',raw)
    proof=fingerprint(pe,0x446b06,0x400000,v)
    if not proof['pass'] or ((v[1]+v[5])&0xffffffff)!=0x446b06:reasons.append('Original producer code/PC not proved')
    if v[0]&3!=3 or not(v[4]&0x40) or v[9]&0x80000001!=0x80000001:reasons.append('Not original paged Ring3 USE32 context')
    if v[13]!=0:reasons.append('Native DS base for the unmodified publisher is not zero')
    if identity is None or (row['fs_base'],row['cr3'])!=identity:reasons.append('Not fresh original game timer context')
    if first and v[28]!=first[0]['before'][24]:reasons.append('Producer object is not the original game callback Sender')
    if state['CR3']!=row['cr3'] or state['FS_base']!=row['fs_base'] or state['timer_address']!=v[28]:reasons.append('Read context/object mismatch')
    if words[0]!=0x4464fc:reasons.append('Original TDXTimer VMT mismatch')
    if first and (words[22]!=0x49ed44 or words[23]!=first[0]['before'][22]):reasons.append('Original OnTimer callback and owner mismatch')
    if any(w['PDE']&5!=5 or w['PTE']&5!=5 or w['PDE']&0x80 for w in state['walk']):reasons.append('Native user-readable 386 paging contract not proved')
    if not state['counter_commit_tick_matches_producer_EBX'] or words[16]!=v[25]:reasons.append('Publication not yet committed or superseded')
    scaled,elapsed,tick=v[22],v[27],v[25]
    if not(0<scaled<0x80000000 and scaled%1000==0 and 1000<=elapsed<0x80000000):reasons.append('Unsupported overflow/range or invalid native window')
    key=(identity,v[28],tick)
    if key in seen:continue
    if reasons:
        rejected.append({'producer_index':row['index'],'reasons':reasons});continue
    fps=words[10];rate=scaled/elapsed
    if fps not in {math.floor(rate),math.ceil(rate)}:
        rejected.append({'producer_index':row['index'],'reasons':['Native integer not consistent with the original FISTP conversion range']});continue
    seen.add(key)
    approved.append({'producer_index':row['index'],'entry_event':row['entry_event'],
       'entry_emu_ms':row['entry_ms'],'stage':row['stage_at_observation'],'stage_at_read':state['stage_at_read'],
       'FS_base':row['fs_base'],'CR3':row['cr3'],'timer':v[28],
       'clock_start_ms':(tick-elapsed)&0xffffffff,'clock_end_ms':tick,'elapsed_ms':elapsed,
       'internal_dispatch_count':scaled//1000,'native_FPS_integer':fps,
       'same_counter_fractional_rate':rate,'original_code_fingerprint':proof,'DS_selector':v[12],'DS_reported_limit':v[14],
       'live_counter_commit_proved':True,'independent_presented_frame_FPS':False})
combat=[x for x in approved if x['stage']=='combat' and x['stage_at_read']=='combat']
stable=[]
for n,x in enumerate(combat):
    if n and x['clock_start_ms']==combat[n-1]['clock_end_ms'] and x['timer']==combat[n-1]['timer']:
        stable.append(x)
counts=sum(x['internal_dispatch_count']for x in stable);elapsed=sum(x['elapsed_ms']for x in stable)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'UID':UID,
 'CPU':'Am386DX40,32MB,CirrusGD5422 ISA,windowed400x300,desktop640x480x8',
 'segment_scope':'No new guest memory access is issued. Original producer memory read and committed native counter write are required; do not treat raw DS.limit as an expand-up upper bound without access type. This is an observation proof, not permission to rewrite memory instructions.',
 'native_counter_definition':'TDXTimer callback-dispatch count per winmm.timeGetTime window, integer x87 FISTP result; not an independent present count.',
 'original_game_SHA256':hashlib.sha256(game.read_bytes()).hexdigest(),'fresh_game_context':identity,
 'approved_publications':approved,'rejected_or_pending_reads':rejected,
 'stable_combat_samples_after_transition':stable,'stable_sample_count':len(stable),
 'native_integer_FPS_values':[x['native_FPS_integer']for x in stable],
 'same_internal_counter_fractional_min':min((x['same_counter_fractional_rate']for x in stable),default=None),
 'same_internal_counter_fractional_max':max((x['same_counter_fractional_rate']for x in stable),default=None),
 'same_internal_counter_weighted_rate':1000*counts/elapsed if elapsed else None,
 'total_internal_dispatches':counts,'total_native_interval_ms':elapsed,
 'target_five_stable_publications_obtained':len(stable)>=5,
 'first_publication_after_combat_transition_excluded':True,
 'guest_clock_not_host_wall_time':True,'Quake_comparison':False,
 'no_numeric_FPS_from_emulated_refresh_or_screenshot_timer':True,
 'native_trial_closed':(C/'results.json').exists() and json.loads((C/'results.json').read_text()).get('native_shutdown_verified',False)}
dest=R/'Me11-FPS-analysis-current.json'
if dest.exists():
    old=dest.read_bytes();h=hashlib.sha256(old).hexdigest();p=R/'document-history'/(dest.name+'.'+h+'.zlib')
    if not p.exists():p.open('xb').write(zlib.compress(old,9))
dest.write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({k:out[k] for k in ['stable_sample_count','native_integer_FPS_values','same_internal_counter_weighted_rate','same_internal_counter_fractional_min','same_internal_counter_fractional_max','native_trial_closed']}))
