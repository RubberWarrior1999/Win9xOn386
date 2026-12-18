"""Build fixed-length DOS loader patch; test AC semantics explicitly modeled."""
from pathlib import Path
import struct,sys,json,hashlib
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
sys.path[:0]=[str(ROOT/'nt4-386-audit/tools/python'),str(ROOT/'xp486-cpuid/tools/python')]
from keystone import Ks,KS_ARCH_X86,KS_MODE_16
from capstone import Cs,CS_ARCH_X86,CS_MODE_16
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16,UC_HOOK_CODE
from unicorn.x86_const import *
old=(OUT/'VMM32-before.VXD').read_bytes()
assert old[0x107c:0x1081]==bytes.fromhex('830ef60001')
assert struct.unpack_from('<HH',old,2)==(0,0x67)
assert struct.unpack_from('<H',old,8)[0]==0x20
assert struct.unpack_from('<H',old,22)[0]==0
assert struct.unpack_from('<I',old,0x3c)[0]==0xd000
stack_top=0x200+struct.unpack_from('<H',old,14)[0]*16+struct.unpack_from('<H',old,16)[0]
assert stack_top==0xcfd0
asm='''pushfd; push eax; cli;
and word ptr [0xf6],0xfffe;
pushfd; pop eax; or eax,0x40000; push eax; popfd;
pushfd; pop eax; test eax,0x40000; jz done;
or word ptr [0xf6],1;
done: pop eax; popfd; ret'''
stub=bytes(Ks(KS_ARCH_X86,KS_MODE_16).asm(asm,addr=0xcdd0)[0])
assert stub.endswith(b'\x66\xc3')
# Keystone emits a 32-bit near return in mode 16; our E8 call pushes IP16.
stub=stub[:-2]+b'\xc3'
assert len(stub)<=48,len(stub)
assert old[stack_top:stack_top+len(stub)]==bytes(len(stub))
# The new stub lies above the initial downward-growing stack, in zero padding.
# Extend the DOS-loaded image by one page, without moving the W3/W4 container.
new=bytearray(old);struct.pack_into('<H',new,4,0x68)
call=b'\xe8'+struct.pack('<H',(0xcfd0-(0x107c+3))&65535)+b'\x90\x90'
new[0x107c:0x1081]=call;new[stack_top:stack_top+len(stub)]=stub
assert new[0xd000:]==old[0xd000:]
relcount,relat=struct.unpack_from('<H',old,6)[0],struct.unpack_from('<H',old,24)[0]
for n in range(relcount):
    off,seg=struct.unpack_from('<HH',old,relat+n*4);at=0x200+seg*16+off
    assert not (stack_top-1<=at<stack_top+len(stub))
    assert not (0x107b<=at<0x1081)
cases=[]
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
for cpu in (386,486):
 for ac in ((0,) if cpu==386 else (0,0x40000)):
  for incoming in (0x2,0x246,0xad7):
   for features in (0,1,0x10,0x55aa,0xffff):
    u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x30000)
    # CS=0x1000, DS=0x2000, SS=0x1c9d: actual MZ segment relationships.
    u.reg_write(UC_X86_REG_CS,0x1000);u.reg_write(UC_X86_REG_DS,0x2000);u.reg_write(UC_X86_REG_SS,0x1c9d)
    u.mem_write(0x10000+0xe7c,call);u.mem_write(0x10000+0xcdd0,stub)
    u.mem_write(0x200f6,struct.pack('<H',features));u.reg_write(UC_X86_REG_ESP,0x400)
    for n,r in enumerate(regs):u.reg_write(r,0x12340000+0x4321+n)
    before=[u.reg_read(r) for r in regs];flags=incoming|ac
    u.reg_write(UC_X86_REG_EFLAGS,flags)
    popfds=0
    def hook(uc,address,size,user):
        global popfds
        if bytes(uc.mem_read(address,2))==b'\x66\x9d':
            popfds+=1
            if cpu==386:
                sp=uc.reg_read(UC_X86_REG_SP);addr=(uc.reg_read(UC_X86_REG_SS)<<4)+sp
                v=struct.unpack('<I',uc.mem_read(addr,4))[0]
                uc.mem_write(addr,struct.pack('<I',v&~0x40000))
    u.hook_add(UC_HOOK_CODE,hook)
    u.emu_start(0x10e7c,0x10e81,count=100)
    assert u.reg_read(UC_X86_REG_IP)==0xe81
    assert [u.reg_read(r) for r in regs]==before
    assert u.reg_read(UC_X86_REG_ESP)==0x400
    assert u.reg_read(UC_X86_REG_EFLAGS)==flags,(cpu,flags,u.reg_read(UC_X86_REG_EFLAGS))
    got=struct.unpack('<H',u.mem_read(0x200f6,2))[0]
    assert got==(features&~1)|(cpu>=486), (cpu,features,got)
    assert popfds==2
    cases.append({'cpu':cpu,'incoming_flags':hex(flags),'incoming_features':hex(features),'outgoing_features':hex(got)})
cs=Cs(CS_ARCH_X86,CS_MODE_16)
instructions=[{'offset':hex(i.address+0x200),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str} for i in cs.disasm(stub,0xcdd0)]
(OUT/'VMM32-ac-detection.VXD').write_bytes(new)
report={'original_sha256':hashlib.sha256(old).hexdigest(),'patched_sha256':hashlib.sha256(new).hexdigest(),'original_file_size':len(old),'patched_file_size':len(new),'replaced_instruction_offset':'0x107c','replaced_instruction':'or word ptr [0xf6],1','replacement_bytes':call.hex(),'stub_file_offset':hex(stack_top),'stub_bytes':stub.hex(),'stub_length':len(stub),'stub_instructions':instructions,'original_instructions_replaced':1,'replacement_site_instructions':3,'new_stub_instructions':len(instructions),'DOS_image_end_before':'0xce00','DOS_image_end_after':'0xd000','MZ_header_pages_before':103,'MZ_header_pages_after':104,'changed_bytes':sum(a!=b for a,b in zip(old,new)),'protected_container_identical':True,'CPUID_probe_identical':new[0x1081:0x10a0]==old[0x1081:0x10a0],'tests':len(cases),'test_scope':'Actual assembled routine in Unicorn, with 386 POPFD AC bit masking explicitly modeled. 486 uses Unicorn native flag behavior; this is not a full 86Box boot test.','cases':cases}
(OUT/'patch-build-and-tests.json').write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k not in ('cases','stub_instructions')},indent=2))
for i in instructions:print(i)
