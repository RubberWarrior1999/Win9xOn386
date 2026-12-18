"""Patch the captured VMM fault with a 386 single-CPU implementation."""
from pathlib import Path
import sys, struct, json, hashlib, random
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
root=Path(__file__).resolve().parent
out=root/'reports/install-386-v2/boot-failure/runtime-patch'
b=bytearray((out/'VMM32-original-W3.VXD').read_bytes())
wx=struct.unpack_from('<I',b,0x3c)[0]
assert b[wx:wx+2]==b'W3'
le=struct.unpack_from('<I',b,wx+0x18)[0]
assert b[le:le+2]==b'LE'
u=lambda at:struct.unpack_from('<I',b,le+at)[0]
obj=le+u(0x40)+17*24
size,base,flags,page,np,res=struct.unpack_from('<6I',b,obj)
assert size==0x5e30 and page==0x37 and np==6
pm=le+u(0x48)
def file_at(offset):
    m=pm+(page-1+offset//4096)*4
    physical=int.from_bytes(b[m:m+3],'big')
    assert b[m+3]==0
    return u(0x80)+(physical-1)*4096+offset%4096
needle=bytes.fromhex('8b4c24048b5424088b44240c0fb111c20c00')
src=b.find(needle)
assert src>=0 and b.find(needle,src+1)<0
src_offset=0x1d70
assert file_at(src_offset)==src
stub_offset=size
asm='''pushfd; cli; mov ecx,[esp+8]; mov edx,[esp+12]; mov eax,[esp+16];
cmp eax,[ecx]; jne mismatch; mov [ecx],edx; jmp finish;
mismatch: mov eax,[ecx];
finish: push edx; pushfd; pop edx; and edx,0xfffffdff;
test byte ptr [esp+5],2; jz apply; or edx,0x200;
apply: mov [esp+4],edx; pop edx; popfd; ret 12'''
ks=Ks(KS_ARCH_X86,KS_MODE_32)
stub=bytes(ks.asm(asm,addr=stub_offset)[0])
jump=bytes(ks.asm(f'jmp {stub_offset}',addr=src_offset)[0])
cave=file_at(stub_offset)
assert bytes(b[cave:cave+len(stub)])==bytes(len(stub))
assert size+len(stub)<=np*4096
b[src:src+len(jump)]=jump
b[cave:cave+len(stub)]=stub
struct.pack_into('<I',b,obj,size+len(stub))
# Compare with CMPXCHG on equal/unequal/boundary/random values, both IF states.
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP]
def run(code,acc,mem,exchange,ifbit,patched=False):
    uc=Uc(UC_ARCH_X86,UC_MODE_32)
    uc.mem_map(0x100000,0x10000);uc.mem_map(0x200000,0x2000)
    uc.mem_write(0x100000+src_offset,code)
    if patched:uc.mem_write(0x100000+stub_offset,stub)
    stack=0x201000
    uc.mem_write(stack,struct.pack('<4I',0x100000+0xf000,0x200000,exchange,acc))
    uc.mem_write(0x200000,struct.pack('<I',mem))
    for i,r in enumerate(regs):uc.reg_write(r,0x76543210+i)
    uc.reg_write(UC_X86_REG_ESP,stack);uc.reg_write(UC_X86_REG_EFLAGS,0x46|ifbit)
    uc.emu_start(0x100000+src_offset,0x100000+0xf000,count=100)
    return [uc.reg_read(r) for r in regs]+[uc.reg_read(UC_X86_REG_EFLAGS),bytes(uc.mem_read(0x200000,4)).hex()]
values=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]
random.seed(386)
cases=[(a,m,e) for a in values for m in values for e in values]
cases += [(random.getrandbits(32),random.getrandbits(32),random.getrandbits(32)) for _ in range(200)]
for acc,mem,exchange in cases:
    for ifbit in [0,0x200]:
        assert run(needle,acc,mem,exchange,ifbit)==run(jump,acc,mem,exchange,ifbit,True),(acc,mem,exchange,ifbit)
dest=out/'VMM32-386-W3.VXD';dest.write_bytes(b)
report={'fault_va':'0xc022d064','fault_instruction':'cmpxchg dword ptr [ecx],edx','container_function_offset':hex(src),'object':18,'object_offset':hex(src_offset),'stub_offset':hex(stub_offset),'stub_bytes':stub.hex(),'object_size_before':size,'object_size_after':size+len(stub),'semantic_tests':len(cases)*2,'preserves':'all general registers, memory result and flags; IF restored; guest has one CPU','original_sha256':hashlib.sha256((out/'VMM32-original-W3.VXD').read_bytes()).hexdigest(),'patched_w3_sha256':hashlib.sha256(b).hexdigest()}
(out/'cmpxchg-patch.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
