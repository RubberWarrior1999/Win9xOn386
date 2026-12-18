"""Prepare isolated cost of actual Me ISO's duplicated CPU guard, not API cost.
Only fallback-exit displacement and terminal operation are adapted to a local RET.
"""
from pathlib import Path
import json,hashlib,struct
N=Path(__file__).resolve().parents[1]
r=json.loads((N/'KERNEL32-active-ISO-native-route-review.json').read_text());m=next(x for x in r['modules'] if x['system']=='me');assert len(m['helpers'])==4
assert len({x['selector_prefix_normalized_SHA256'] for x in m['helpers']})==1
raw=bytes.fromhex(m['helpers'][0]['helper_bytes_0x90']);guard=bytearray(raw[:0x80]);assert guard[0x5c]==0xe9 and guard[0x58:0x5a]==bytes.fromhex('eb26')
struct.pack_into('<i',guard,0x5d,0x80-(0x5c+5));guard+=b'\xc3'
pairs=[('AA_actual_CPU_guard',guard.hex(),guard.hex(),0),('CPU_guard_vs_empty_RET',guard.hex(),'c3',0),('AA_empty_RET','c3','c3',0)]
s=(N/'source/generated_flags_pit.py').read_text();a=s.index('PAIRS=');z=s.index('\nTIMER=',a);s=s[:a]+'PAIRS='+repr(pairs)+s[z:];s=s.replace('timing-FLAGS-r1','timing-CPU-guard-r1')
s=s.replace("('body',DEST,DEST+32)","('body',DEST,DEST+160)")
a=s.index("    contracts={t['name']:");z=s.index('    rows=',a)
controls="""    for k,(name,old,new,alignment) in enumerate(PAIRS):
     snaps=[struct.unpack('<9I',read(MAIL+0x3000+(k*2+v)*64,36)) for v in [0,1]]
     expected=(0x82003,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x89abcdef)
     assert snaps[0][:8]==snaps[1][:8]==expected,(name,snaps)
     assert snaps[0][8]==snaps[1][8]==0x8d7,(name,snaps)
     snapshots.append({'case':name,'full_GPR_and_FLAGS_checked':True,'snapshots':snaps})
"""
s=s[:a]+controls+s[z:]
s=s.replace("'conditional_flag_contracts_not_Windows_admission':True","'isolated_guard_cost_not_API_or_Windows_speedup':True,'actual_ISO_source_guard':True,'fallback_exit_adapted_to_local_RET':True")
compile(s,'prepared-actual-CPU-guard-cost-ROM','exec')
p=N/'source/generated_cpu_guard_cost_pit.py';assert not p.exists();p.write_text(s,encoding='utf-8')
r={'source_ISO_K32_SHA256':m['payload_SHA256'],'source_helper_RVA':m['helpers'][0]['helper_RVA'],'normalized_selector_SHA256':m['helpers'][0]['selector_prefix_normalized_SHA256'],
 'generated_source':str(p),'generated_source_SHA256':hashlib.sha256(p.read_bytes()).hexdigest(),'pairs':pairs,'profiles':['386','dx2','dx4','am5x86','am5x86_160'],
 'modified_for_fixture':['Fallback rel32 now lands at local RET instead of original VxD slow service','Native atomic operation replaced by RET to isolate CPU selector cost'],
 'does_not_measure':['Actual KERNEL32 entry detour','VxD slow dispatch','XADD/CMPXCHG','Windows integrated throughput or real invocation frequency'],
 'unexecuted_NOP_padding_retained_not_counted_as_executed_work':True,'new_per_operation_selectors_added_to_Windows':False,'images_created':False,'VM_started':False,
 'priority':'Do not launch another coordinator. Existing FLAGS queue and eligible native Windows baseline retain priority.'}
(N/'CPU-guard-cost-PIT-preparation.json').write_text(json.dumps(r,indent=2));print('Prepared isolated guard cost,3cases x5profiles; no image/VM')
