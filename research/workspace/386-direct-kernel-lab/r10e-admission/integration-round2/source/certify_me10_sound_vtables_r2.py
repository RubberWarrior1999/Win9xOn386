"""Certify fresh native objects and method slots using held, read-only observations."""
from pathlib import Path
import sys,json,struct,hashlib,datetime
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';C=E/'windows/me-apps-10'
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
uid='422b1d819165bca5d22f0be982f1cd73';a=read(C/'control-response-76fc311314053025.json');b=read(C/'control-response-8d5c409c2066fa4a.json')
assert a['UID']==b['UID']==uid
assert a['responses'][0]==a['responses'][-1]==b['responses'][0]==b['responses'][-1]
identity=read(R/'Me10-game-native-identity.json');assert a['responses'][0]['fs_base']==identity['FS_base'] and a['responses'][0]['cr3']==identity['CR3']
bh=bytes.fromhex(a['responses'][1]['data']);sh=bytes.fromhex(a['responses'][2]['data']);assert bh[24:28]==b'DSBF' and sh[24:28]==b'DSND'
bvt=struct.unpack('<21I',bytes.fromhex(b['responses'][1]['data']));svt=struct.unpack('<8I',bytes.fromhex(b['responses'][2]['data']))
targets=dict((r[0],r[1]) for r in read(C/'API-targets.json')['targets']);layout=read(R/'R5-sound-method-layout.json');base=targets[2]-layout['DSCreate_RVA']
slots={7:('DSound',3),8:('DSound',6),9:('Buffer',12),10:('Buffer',4),11:('Buffer',9),12:('Buffer',11),13:('Buffer',19),14:('Buffer',18)}
rows=[]
for row in layout['rows']+layout['deferred_high_frequency_rows']:
 cls,slot=slots[row['id']];actual=(svt if cls=='DSound' else bvt)[slot];assert actual==base+row['RVA']
 rows.append({'id':row['id'],'name':row['name'],'class':cls,'slot':slot,'address':hex(actual)})
snap=read(C/'API-request-1b58387a1b30c5d6.json');assert snap['UID']==uid
calls={r['index']:r for r in snap['records']};qualified=read(R/'Me10-sound-qualified-API-request-1b58387a1b30c5d6.json')
for index in [1116,1493]:assert any(r['index']==index and r['qualified_return'] for r in qualified['rows'])
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'UID':uid,'DSOUND_base':base,'live_class_matches':True,'buffer_object':hex(calls[1493]['outvalue']),'DSound_object':hex(calls[1116]['outvalue']),'native_creation_records':[1116,1493],'source_API':'API-request-1b58387a1b30c5d6.json','source_reads':['control-response-76fc311314053025.json','control-response-8d5c409c2066fa4a.json'],'source_qualified_returns':'Me10-sound-qualified-API-request-1b58387a1b30c5d6.json','CPU_state_unchanged_across_reads':True,'fresh_game_identity_matches':True,'rows':rows,'playback_not_yet_confirmed':True,'no_guest_writes':True}
p=C/'sound-vtable-certified.json';assert not p.exists();p.open('x',encoding='utf-8').write(json.dumps(out,indent=2));print('Fresh Me10 DSND/DSBF objects and all8method slots certified; no playback claim.')
