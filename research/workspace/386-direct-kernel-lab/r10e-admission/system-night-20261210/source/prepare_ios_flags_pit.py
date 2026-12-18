"""Prepare a second bank without touching the active FLAGS bank/coordinator."""
from pathlib import Path
import json,hashlib
N=Path(__file__).resolve().parents[1]
proof=json.loads((N/'IOS-FLAGS-derived-semantic-proof.json').read_text());local=json.loads((N/'IOS-FLAGS-local-contract.json').read_text())
assert len(proof['queries'])==3
site=local['sites'][0];old=site['original'];new=site['exact_size_alternative'];compact=site['compact_alternative']
source=N/'source/generated_flags_pit.py';s=source.read_text()
a=s.index('PAIRS=');z=s.index('\nTIMER=',a)
pairs=[('AA_IOS_flags',old,old,0),('IOS_exact7_LEA',old,new,0),('IOS_compact5_MOV',old,compact,0)]
s=s[:a]+'PAIRS='+repr(pairs)+s[z:]
s=s.replace('timing-FLAGS-r1','timing-IOS-FLAGS-r1')
a=s.index('    contracts=');z=s.index('    rows=',a)
controls='''    for k,(name,old,new,alignment) in enumerate(PAIRS):
     snaps=[struct.unpack('<9I',read(MAIL+0x3000+(k*2+v)*64,36)) for v in [0,1]]
     expected=(0x82003,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,1)
     assert snaps[0][:8]==expected and snaps[1][:8]==expected,(name,snaps)
     assert ((snaps[0][8]^snaps[1][8])&0x7fd7)==0
     assert (snaps[0][8]&0x7fd7)==0x8d7
     snapshots.append({'case':name,'all_GPRs_and_386_defined_FLAGS_match':True,'snapshots':snaps})
'''
s=s[:a]+controls+s[z:]
needle='exec(compile(s,vm.__file__,\'exec\'),vm.__dict__)';assert s.count(needle)==1
env='s=s.replace(\'env=os.environ.copy()\',\'env=os.environ.copy();env["PATH"]=\'+repr(str(P/"r10d-session/emulator/app")+";")+\'+env.get("PATH","");env["QT_PLUGIN_PATH"]=\'+repr(str(P/"r10d-session/emulator/app/plugins")));'
s=s.replace(needle,env+needle)
compile(s,'IOS-PIT-private-preparation','exec')
dest=N/'source/generated_ios_flags_pit.py';assert not dest.exists();dest.write_text(s,encoding='utf-8')
r={'source':str(dest),'source_file_SHA256':hashlib.sha256(dest.read_bytes()).hexdigest(),
 'parent_source':str(source),'parent_source_SHA256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'pairs':pairs,'profiles':['386','dx2','dx4','am5x86','am5x86_160'],'mode':32,
 'common_initial_FLAGS':'0x8d7','AA_ABBA_BAAB':True,'unroll':[1,4,16],
 'actual_PIT_results':False,'VM_started':False,'images_created':False,'active_queue_modified':False,
 'launch_rule':'Only after the current sole coordinator exits and the original shared guard is acquired; native Windows workload has priority while its start budget permits.'}
(N/'IOS-FLAGS-PIT-preparation.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
print('Prepared3 IOS cases; no image, VM or second coordinator.')
