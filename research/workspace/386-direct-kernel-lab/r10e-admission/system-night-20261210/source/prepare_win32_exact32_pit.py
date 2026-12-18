"""Prepare exact-size VWIN32 compare worker PIT, equal/unequal, native alignments.
No VM or image; generated source can only run under the original shared guard.
"""
from pathlib import Path
import json,hashlib
N=Path(__file__).resolve().parents[1]
r=json.loads((N/'Win32-compare-exact32-local-proof.json').read_text());bodies={(m['original_bytes'],m['compact_bytes']) for m in r['modules']};assert len(bodies)==1
old,new=next(iter(bodies));assert len(bytes.fromhex(old))==len(bytes.fromhex(new))==32
pairs=[]
for align in [0,8]:
 for path in ['EQ','NEQ']:
  pairs.append((f'AA_{path}_align{align}',old,old,align));pairs.append((f'AB_{path}_align{align}',old,new,align))
s=(N/'source/generated_flags_pit.py').read_text();a=s.index('PAIRS=');z=s.index('\nTIMER=',a);s=s[:a]+'PAIRS='+repr(pairs)+s[z:]
s=s.replace('timing-FLAGS-r1','timing-Win32-exact32-r1')
a=s.index('def farcall(');z=s.index('\ndef run_common',a)
s=s[:a]+"""def farcall(target):
 return f'push 0x1357ffff;push 0x12345678;push 0x80000;push 0x76543210;push 0x82000;call {target}'

"""+s[z:]
# Every actual worker RET14h consumes the five caller parameters. Appended
# near RET is unreachable; retained only by the common image-source layout.
needle=' for k,(name,old,new,alignment) in enumerate(PAIRS):';assert s.count(needle)==3
s=s.replace(needle,needle+"\n  INPUTS=BASE_INPUTS+[('mov dword ptr [0x80000],0x1357ffff' if '_EQ_' in name else 'mov dword ptr [0x80000],0x1357fffe')]")
needle='INPUTS=[';assert s.count(needle)==1;s=s.replace(needle,'BASE_INPUTS=[')
# Resetting target is MOV and preserves the flags initialized by BASE_INPUTS.
needle="'popad','popfd']";assert s.count(needle)==1
s=s.replace(needle,"'mov eax,[0x80000]',f'mov [{MAIL+0x3000+(k*2+variant)*64+40}],eax','mov eax,[0x8201c]',f'mov [{MAIL+0x3000+(k*2+variant)*64+44}],eax','popad','popfd']")
s=s.replace("('body',DEST,DEST+32)","('body',DEST,DEST+64),('target',0x80000,0x80004),('client_frame',0x82000,0x82040)")
a=s.index("    contracts={t['name']:");z=s.index('    rows=',a)
controls="""    for k,(name,old,new,alignment) in enumerate(PAIRS):
     snaps=[struct.unpack('<9I',read(MAIL+0x3000+(k*2+v)*64,36)) for v in [0,1]]
     eq='_EQ_' in name;value=0x1357ffff if eq else 0x1357fffe
     expected=(0x82003,0x80000,0x1337fffe,0x8fffc,0x12345678,0x82000,0x1357ffff,value)
     expected_flags=0x46 if eq else 0x97
     assert snaps[0][:8]==snaps[1][:8]==expected,(name,snaps)
     assert snaps[0][8]==snaps[1][8]==expected_flags,(name,snaps)
     mems=[struct.unpack('<2I',read(MAIL+0x3000+(k*2+v)*64+40,8)) for v in [0,1]]
     assert mems[0]==mems[1]==(0x12345678 if eq else value,value),(name,mems)
     snapshots.append({'case':name,'all_GPR_FLAGS_and_target_client_checked':True,'snapshots':snaps,'memory':mems})
"""
s=s[:a]+controls+s[z:]
s=s.replace("'conditional_flag_contracts_not_Windows_admission':True","'exact32_worker_not_Windows_admission':True,'unchanged_faulting_instruction_addresses':True,'equal_and_unequal_paths_separate':True")
s=s.replace('USE32 body, common near RET, identical caller resets flags0x8d7','Actual USE32 worker RET14h, same five PUSH arguments and resets; appended near RET unreachable; no per-operation CPU selector')
compile(s,'prepared-Win32-exact32-PIT','exec')
p=N/'source/generated_win32_exact32_pit.py';assert not p.exists();p.write_text(s,encoding='utf-8')
r={'generated_source':str(p),'SHA256':hashlib.sha256(p.read_bytes()).hexdigest(),'pairs':pairs,'profiles':['386','dx2','dx4','am5x86','am5x86_160'],
 'USE32':True,'equal_and_unequal_paths':True,'alignments':[0,8],'both_actual_bodies_32bytes':True,'actual_RET14h_included':True,
 'same_five_PUSH_caller_and_target_reset':True,'A_A_ABBA_BAAB':True,'images_created':False,'VM_started':False,'native_and_memory_fixture_controls_pending':True,
 'priority':'Existing FLAGS queue, USE32 observer control and native Windows baseline precede this new component bank. No second waiting coordinator.'}
(N/'Win32-exact32-PIT-preparation.json').write_text(json.dumps(r,indent=2),encoding='utf-8');print('Prepared8cases x5profiles; no VM/image created')
