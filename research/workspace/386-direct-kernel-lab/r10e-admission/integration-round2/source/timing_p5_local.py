"""USE32 P5 and USE32/address16 REP cost probes; never Windows throughput.

Run only with no project Windows VM active. Reuses the bounded PIT ROM driver.
"""
from pathlib import Path
import sys,types,re
E=Path(__file__).resolve().parents[2];D=E.parent/'r10d-session';sys.path.insert(0,str(E/'source'))
base=types.ModuleType('r2_cost_base');sys.modules[base.__name__]=base
t=(D/'source/timing_v2.py').read_text().replace("O=P/'r10d-session'","O=P/'r10e-admission/integration-round2'")
exec(compile(t,'same-ROM-primitives','exec'),base.__dict__)
s=(D/'source/common_caller_timing.py').read_text().replace('from timing_v2 import *','from r2_cost_base import *').replace('timing-common-caller-r2','timing-P5-local-r1')
a=s.index("OLD2194=");z=s.index('TIMER=',a)
s=s[:a]+"PAIRS=[('AA_P5','6626890783c70281c770020000','6626890783c70281c770020000',9),('P5','6626890783c70281c770020000','66ab81c770020000',9),('AA_COPY7','f367a4','f367a4',3),('COPY7_to2','f367a4','f367a4',3)]\n"+s[z:]
a=s.index('INPUTS=');z=s.index('\ndef run_common',a)
s=s[:a]+r'''
GEN_N=0x74000
P5_INPUTS=['mov eax,0x89abcdef','mov esi,0x80000','mov edi,0x82003','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov ebx,0x1234ffff','mov ebp,0x1337fffe']
COPY_INPUTS=['mov eax,0x89abcdef','mov esi,0xabcd3376','mov edi,0x12340979',f'mov ecx,[{GEN_N}]','mov edx,0x2468abcd','mov ebx,0x1234ffff','mov ebp,0x1337fffe']
def inputs_for(name):return COPY_INPUTS if 'COPY'in name else P5_INPUTS
def farcall(target):return f'call {target}'
def setup(name,variant):
 n=2 if name=='COPY7_to2'and variant else 7
 return [f'mov dword ptr [{GEN_N}],{0x13570000+n}','mov dword ptr [0x3376],0x07892666','mov dword ptr [0x337a],0x0002c783',f'mov word ptr [0x3376],{0xab66 if n==2 else 0x2666}','mov dword ptr [0x979],0xcccccccc','mov dword ptr [0x97d],0xcccccccc','mov word ptr [0x82003],0x1111']
''' +s[z:]
s=s.replace('INPUTS+[farcall','inputs+[farcall').replace('(INPUTS+[farcall','(inputs+[farcall')
# Every relevant loop picks initializers by the existing case, with identical
# caller bytes across variants. Only the generator input count/payload changes.
pattern=r'(?m)^([ \t]*)for k,\(name,old,new,alignment\) in enumerate\(PAIRS\):\n'
s,n=re.subn(pattern,lambda m:m.group(0)+m.group(1)+' inputs=inputs_for(name)\n',s);assert n==4,n
s=s.replace("b'\\x66\\xcb'","b'\\xc3'").replace("'std'","'cld'")
s=s.replace('code+=copy(source,DEST+alignment,n)','code+=setup(name,variant)+copy(source,DEST+alignment,n)')
needle="'popad','popfd']";assert s.count(needle)==1
extra="\n   code += ['mov eax,[0x82003]',f'mov [{MAIL+0x3800+(k*2+variant)*12}],eax','mov eax,[0x979]',f'mov [{MAIL+0x3804+(k*2+variant)*12}],eax','mov eax,[0x97d]',f'mov [{MAIL+0x3808+(k*2+variant)*12}],eax']"
s=s.replace(needle,needle+extra)
s=s.replace("('stack',0x8f000,0x90000)","('stack',0x8f000,0x90000),('copy_source',0x3376,0x337e),('copy_destination',0x979,0x981),('copy_count',GEN_N,GEN_N+4),('memory_controls',MAIL+0x3800,MAIL+0x3800+len(PAIRS)*24)")
a=s.index('    for k,(name,old,new,alignment) in enumerate(PAIRS):',s.index('if raw[:4]'))
z=s.index('    rows=',a)
controls=r'''
    for k,(name,old,new,alignment) in enumerate(PAIRS):
     snaps=[struct.unpack('<9I',read(MAIL+0x3000+(k*2+v)*64,36))for v in [0,1]];mem=[read(MAIL+0x3800+(k*2+v)*12,12)for v in [0,1]]
     for v,state in enumerate(snaps):
      n=2 if name=='COPY7_to2'and v else 7
      if 'COPY'in name:
       expected=(0x12340979+n,0xabcd3376+n,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x13570000,0x89abcdef)
       payload=bytes.fromhex('66ab')if n==2 else bytes.fromhex('6626890783c702')
       assert mem[v][4:12]==payload+bytes([0xcc])*(8-n)
      else:
       expected=(0x82275,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x89abcdef);assert mem[v][:2]==bytes.fromhex('efcd')
      assert state[:8]==expected,(name,v,state,expected)
      assert not state[8]&0x400
     assert not(snaps[0][8]^snaps[1][8])&0xcd5
     snapshots.append({'case':name,'full_GPR_flags_pair_match':name!='COPY7_to2','expected_full_registers_and_memory_verified':True,'DF0_verified':True,'different_generation_count_is_intentional':name=='COPY7_to2','snapshots':snaps,'memory':[m.hex()for m in mem]})
'''
s=s[:a]+controls+s[z:]
s=s.replace("'mode':16","'mode':32").replace("'data_preparation':'USE32 caller inside timed loop, identical between variants; body contains only candidate bytes and common RETF32'","'data_preparation':'USE32 near-call body; P5 register initializers identical; REP uses identical caller with count/payload set outside timer; DF0; source3376/destination0979/address16.'")
s=s.replace("'model_only':True","'model_only':True,'Windows_performance_or_full_generator_cost':False,'body_mode':32,'DF':0,'REP_address_size':16,'P5_RAM_store_alignment':3")
out=E/'integration-round2/source/generated_timing_p5_local.py';compile(s,str(out),'exec')
if '--prepare-only'in sys.argv:
 assert not out.exists();out.write_text(s,encoding='utf-8');print('Prepared four bounded USE32/PIT cases, no VM started.')
else:
 assert out.read_text()==s,'Retain the exact prepared experiment source';exec(compile(s,str(out),'exec'),{'__name__':'__main__','__file__':str(out)})
