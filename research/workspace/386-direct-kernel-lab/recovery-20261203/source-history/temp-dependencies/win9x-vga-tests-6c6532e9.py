from pathlib import Path
import json,struct,random,sys,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r5/vga-review'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16
from unicorn.x86_const import *
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP]
names=['eax','ecx','edx','ebx','esi','edi','ebp','esp'];initial=[0x89abcdef,0x10203040,0x99887766,0x76543210,0xa5a53141,0xc7c78765,0x55558888,0x80808000]
fields={'al':('eax',8,0),'ah':('eax',8,8),'bl':('ebx',8,0),'bh':('ebx',8,8),'cl':('ecx',8,0),'ch':('ecx',8,8),'dl':('edx',8,0),'dh':('edx',8,8)}
for word,full in [('ax','eax'),('bx','ebx'),('cx','ecx'),('dx','edx'),('si','esi'),('di','edi'),('bp','ebp'),('sp','esp')]:fields[word]=(full,16,0)
def cpu(code):
 u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x10000);u.mem_write(0x1000,code);return u
def init(u,reg,val,flags):
 v=list(initial);full,width,shift=fields[reg];idx=names.index(full);mask=((1<<width)-1)<<shift;v[idx]=(v[idx]&~mask)|((val<<shift)&mask)
 for r,n in zip(regs,v):u.reg_write(r,n)
 u.reg_write(UC_X86_REG_EFLAGS,flags)
def snapshot(u):return([u.reg_read(r)for r in regs],u.reg_read(UC_X86_REG_EFLAGS),u.reg_read(UC_X86_REG_IP))
build=json.loads((O/'build.json').read_text());shapes={}
for rec in build:
 for site in rec['sites']:
  shapes[(site['bytes'],site['replacement'],site['register'])]=site
tests=[];rng=random.Random(38605)
for (old,new,reg),site in sorted(shapes.items()):
 width=fields[reg][1];vals=list(range(256))if width==8 else list(range(65536))if reg=='ax'else[0,1,7,8,15,16,0x3fff,0x4000,0x7fff,0x8000,0xffff]+[rng.getrandbits(16)for _ in range(256)]
 a=cpu(bytes.fromhex(old)+b'\x39\xd2');b=cpu(bytes.fromhex(new)+b'\x39\xd2');count=0;afdiff=0
 for val in vals:
  for flags in [0x202,0xcd7]:
   init(a,reg,val,flags);init(b,reg,val,flags)
   a.emu_start(0x1000,0x1002,count=1);b.emu_start(0x1000,0x1002,count=1)
   x=snapshot(a);y=snapshot(b)
   assert x[0]==y[0]and x[2]==y[2]and(x[1]&~0x10)==(y[1]&~0x10),(reg,val,flags,x,y)
   afdiff+=int(x[1]!=y[1])
   a.emu_start(0x1002,0x1004,count=1);b.emu_start(0x1002,0x1004,count=1)
   assert snapshot(a)==snapshot(b),(reg,val,flags,'after defined AF overwrite')
   count+=1
 tests.append({'register':reg,'width':width,'original':old,'replacement':new,'comparisons':count,'AF_differences_before_overwrite':afdiff,'defined_flags_and_all_GPRs_equal':True,'all_flags_equal_after_defined_AF_overwrite':True})
 print('VGA opcode pair',reg,count,'passed',flush=True)
# Actual carry chains from the driver, through their original SBB AF-defining
# continuation. These test carry propagation across multiple changed sites.
blocks=[];rec=next(r for r in build if r['system']=='98fe');oldraw=Path(rec['source']).read_bytes();newraw=Path(rec['output']).read_bytes();h=int.from_bytes(oldraw[60:64],'little');t=h+int.from_bytes(oldraw[h+0x22:h+0x24],'little');sh=int.from_bytes(oldraw[h+0x32:h+0x34],'little');off,size,_,_=struct.unpack_from('<4H',oldraw,t);fileoff=off<<sh
for start,end,reg in [(0x7d0,0x7da,'bh'),(0x7da,0x7e4,'ah')]:
 oc=oldraw[fileoff+start:fileoff+end];nc=newraw[fileoff+start:fileoff+end];a,b=cpu(oc),cpu(nc);count=0
 for v in range(256):
  for flags in [0x202,0xcd7]:
   init(a,reg,v,flags);init(b,reg,v,flags);a.emu_start(0x1000,0x1000+len(oc),count=20);b.emu_start(0x1000,0x1000+len(nc),count=20)
   assert snapshot(a)==snapshot(b),(start,reg,v,flags)
   count+=1
 blocks.append({'system':'98fe','segment':1,'start':hex(start),'end':hex(end),'register':reg,'comparisons':count,'original_hex':oc.hex(),'patched_hex':nc.hex(),'scope':'Actual four-doubling carry chain through original SBB, not a full VGA/GDI invocation'})
# The AF constraint matters: copying the new arithmetic flags into AH can
# expose a difference. Such paths are not accepted by the static proof.
a,b=cpu(bytes.fromhex('d0e09f')),cpu(bytes.fromhex('00c09f'))
init(a,'al',8,0x202);init(b,'al',8,0x202);a.emu_start(0x1000,0x1003,count=2);b.emu_start(0x1000,0x1003,count=2)
assert snapshot(a)[0]!=snapshot(b)[0]
negative={'code':'SHL AL,1 / ADD AL,AL followed by LAHF','AL_input':8,'source_EAX':hex(a.reg_read(UC_X86_REG_EAX)),'candidate_EAX':hex(b.reg_read(UC_X86_REG_EAX)),'decision':'Reject if AF can be observed before a defined overwrite.'}
result={'unique_opcode_shapes':len(tests),'opcode_input_comparisons':sum(x['comparisons']for x in tests),'actual_driver_carry_chain_comparisons':sum(x['comparisons']for x in blocks),'opcode_tests':tests,'driver_blocks':blocks,'AF_observation_negative_control':negative,'files_patched':len(build),'sites_patched':sum(len(x['sites'])for x in build),'guest_graphics_benchmark':False,'scope':'Real 16-bit x86 arithmetic emulation, exhaustive 8-bit operands and exhaustive AX operands, other 16-bit register boundary/random inputs, full 32-bit parent-register preservation and flags. Static AF proof is separately recorded per applied site. No VGA memory/register I/O sequence is changed; no full Windows display test was performed.'}
(O/'tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:result[k]for k in ['opcode_input_comparisons','actual_driver_carry_chain_comparisons','sites_patched']}),flush=True)

