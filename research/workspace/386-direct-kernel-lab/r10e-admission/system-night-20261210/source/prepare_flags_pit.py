"""Generate a private bounded USE32/PIT experiment; prepare only, never launch."""
from pathlib import Path
import sys,json,hashlib,ast
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent
common=P/'r10d-session/source/common_caller_timing.py';original=common.read_text()
flags=json.loads((N/'FLAGS-contract-matrix.json').read_text());tests=flags['machine_tests']
pairs=[('AA_SAVE32',tests[0]['original_hex'],tests[0]['original_hex'],0)]
pairs += [(t['name'],t['original_hex'],t['alternative_hex'],0) for t in tests]
profiles={'386':('am386dx',40000000,1,'asus386'),'dx2':('i486dx2',66666666,2,'486sp3c'),
 'dx4':('idx4',100000000,3,'486sp3c'),'am5x86':('am5x86',133333333,4,'486sp3c'),
 'am5x86_160':('am5x86',160000000,4,'486sp3c')}
exe=E/'integration-round2/emulator-guid-bind/app/86Box-win9x-profiler.exe'
expected_exe='e8396f3342d5e0faab8b8ebdc785ae268790edc62e5202485a8ebbad43d2b7db'
with exe.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==expected_exe
vmctl=D/'86box-eisa-master-local/vmctl.py';vmtext=vmctl.read_text()
assert "exe=R/'app/86Box-EISA-master.exe'" in vmtext
preamble=f'''from pathlib import Path
import sys,json,struct,hashlib,types,shutil,statistics
R=Path({str(D)!r});P=R/'386-direct-kernel-lab';O=Path({str(N)!r})
sys.path.insert(0,str(P/'r10e-admission/source'))
from resources import require,sample
sys.path.insert(0,str(R/'nt4-386-audit/tools/python'))
import keystone
K32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
K16=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
PROFILES={profiles!r}
BASE=0x10000;MAIN=0x50000;MAIL=0x70000;COUNT=0x71000;DEST=0x11000;ITER=256
PINNED_EXE=Path({str(exe)!r});PINNED_EXE_SHA256={expected_exe!r}
PINNED_VMCTL_SHA256={hashlib.sha256(vmtext.encode()).hexdigest()!r}
'''
s=original.replace('from timing_v2 import *',preamble)
a=s.index('OLD2194=');z=s.index('TIMER=',a);s=s[:a]+f'PAIRS={pairs!r}\n'+s[z:]
s=s.replace("'mov ebp,0x1337fffe']","'mov ebp,0x1337fffe','push 0x8d7','popfd']")
a=s.index('def farcall(');z=s.index('\ndef run_common',a)
s=s[:a]+"def farcall(target):return f'call {target}'\n"+s[z:]
s=s.replace('timing-common-caller-r2','timing-FLAGS-r1').replace("b'\\x66\\xcb'","b'\\xc3'").replace("'std'","'cld'")
needle="exec(compile(s,vm.__file__,'exec'),vm.__dict__)"
assert s.count(needle)==1
replacement=("assert hashlib.sha256(Path(vm.__file__).read_text().encode()).hexdigest()==PINNED_VMCTL_SHA256;"
 "assert hashlib.sha256(PINNED_EXE.read_bytes()).hexdigest()==PINNED_EXE_SHA256;"
 "s=s.replace(\"exe=R/'app/86Box-EISA-master.exe'\",\"exe=Path(\"+repr(str(PINNED_EXE))+\")\");"+needle)
s=s.replace(needle,replacement)
s=s.replace("c=vm.Client(case)\n", "c=vm.Client(case)\n info=c.command('info');assert abs(info['cpu_hz']-hz)<2,info\n")
a=s.index('    for k,(name,old,new,alignment) in enumerate(PAIRS):',s.index("if raw[:4]"));z=s.index('    rows=',a)
controls='''
    contracts={t['name']:t for t in json.loads((O/'FLAGS-contract-matrix.json').read_text())['machine_tests']}
    for k,(name,old,new,alignment) in enumerate(PAIRS):
     snaps=[struct.unpack('<9I',read(MAIL+0x3000+(k*2+v)*64,36)) for v in [0,1]]
     amask=0xffffffff if name=='AA_SAVE32' else int(contracts[name]['EAX_live_mask'],16)
     fmask=0xcd5 if name=='AA_SAVE32' else int(contracts[name]['arithmetic_flags_live_mask'],16)
     assert snaps[0][:-1][:-1]==snaps[1][:-1][:-1]
     assert ((snaps[0][7]^snaps[1][7])&amask)==0
     assert ((snaps[0][8]^snaps[1][8])&(fmask|0x600))==0
     expected=(0x82003,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0xcdab6824,0x1357ffff,0x89abcdef)
     assert snaps[0][:8]==expected
     expected_new=expected[:-1]+((0x89abd7ef if name=='LAHF_AH_and_OF_dead' else 0x89abcdef),)
     assert snaps[1][:8]==expected_new,(name,snaps)
     snapshots.append({'case':name,'declared_live_GPR_flags_pair_match':True,'all_expected_GPRs_checked':True,
       'EAX_live_mask':hex(amask),'arithmetic_flags_live_mask':hex(fmask),'snapshots':snaps})
'''
s=s[:a]+controls+s[z:]
s=s.replace("'mode':16","'mode':32")
s=s.replace("'body contains only candidate bytes and common RETF32'","'body contains only candidate bytes and common near RET'")
s=s.replace('body contains only candidate bytes and common RETF32','USE32 body, common near RET, identical caller resets flags0x8d7')
s=s.replace("'model_only':True","'model_only':True,'body_mode':32,'conditional_flag_contracts_not_Windows_admission':True,'full_service_dispatch_cost_measured':False,'pinned_emulator_sha256':PINNED_EXE_SHA256")
s=s.replace("if __name__=='__main__':run_common(sys.argv[1])", "if __name__=='__main__':raise RuntimeError('Use the original shared-guard coordinator; no direct VM launch.')")
compile(s,'private-FLAGS-PIT','exec')
dest=N/'source/generated_flags_pit.py'
if dest.exists():assert dest.read_text(encoding='utf-8')==s,'Preserve divergent prepared source.'
else:dest.write_text(s,encoding='utf-8')
manifest={'source_common':str(common),'source_common_sha256':hashlib.sha256(common.read_bytes()).hexdigest(),
 'generated_source':str(dest),'generated_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),
 'pinned_exe':str(exe),'pinned_exe_sha256':expected_exe,'pairs':pairs,'profiles':profiles,
 'USE32':True,'A_A_and_ABBA_BAAB':True,'instructions_not_Windows_throughput':True,
 'no_NOP_padding_or_operation_selectors_added':True,'images_created':False,'VM_started':False}
(N/'FLAGS-PIT-preparation.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print('Prepared5 cases for5 profiles; no image or VM created.')
