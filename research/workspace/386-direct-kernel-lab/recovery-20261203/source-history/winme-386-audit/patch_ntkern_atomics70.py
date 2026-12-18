"""Replace NTKERN interlocked helpers after a captured LOCK XADD #UD."""
from pathlib import Path
import struct,sys,random,json,hashlib
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/runtime-patch'
b=bytearray((out/'VMM32-386-W3.VXD').read_bytes());wx=struct.unpack_from('<I',b,0x3c)[0]
count=struct.unpack_from('<H',b,wx+4)[0]
entries=[wx+16+i*16 for i in range(count)]
entry=next(p for p in entries if bytes(b[p:p+8]).strip()==b'NTKERN')
le=struct.unpack_from('<I',b,entry+8)[0];assert b[le:le+2]==b'LE'
u=lambda at:struct.unpack_from('<I',b,le+at)[0]
obj=le+u(0x40);size,base,flags,page,np,res=struct.unpack_from('<6I',b,obj)
assert size==0xf61c and page==1 and np==16
pm=le+u(0x48)
def file_at(offset):
    m=pm+(page-1+offset//4096)*4
    physical=int.from_bytes(b[m:m+3],'big');assert b[m+3]==0
    return u(0x80)+(physical-1)*4096+offset%4096
start=file_at(0);ks=Ks(KS_ARCH_X86,KS_MODE_32)
restore='pushfd; pop edx; and edx,0xfffffdff; test byte ptr [esp+5],2; jz apply; or edx,0x200; apply: mov [esp+4],edx; pop edx; popfd;'
patches=[
('exchange_spin','8b01f00fb11175fac3','pushfd;cli;push edx;mov eax,[ecx];mov [ecx],edx;cmp eax,eax;'+restore+'ret'),
('decrement','b8fffffffff00fc10148c3','pushfd;cli;push edx;mov eax,[ecx];mov edx,0xffffffff;add [ecx],edx;dec eax;'+restore+'ret'),
('increment','b801000000f00fc10140c3','pushfd;cli;push edx;mov eax,[ecx];add dword ptr [ecx],1;inc eax;'+restore+'ret'),
('compare_exchange','8b4424040fb111c20400','pushfd;cli;mov eax,[esp+8];cmp eax,[ecx];jne mismatch;mov [ecx],edx;jmp finish;mismatch:mov eax,[ecx];finish:push edx;'+restore+'ret 4'),
('exchange_add','8bc2f00fc101c3','pushfd;cli;push edx;mov eax,[ecx];add [ecx],edx;'+restore+'ret')]
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP]
def run(code,stub,src,dest,acc,mem,exchange,ifbit):
    uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(0x100000,0x20000);uc.mem_map(0x200000,0x2000)
    uc.mem_write(0x100000+src,code)
    if stub:uc.mem_write(0x100000+dest,stub)
    for i,r in enumerate(regs):uc.reg_write(r,0x12345678+i)
    uc.reg_write(UC_X86_REG_ESP,0x201000);uc.reg_write(UC_X86_REG_EAX,acc);uc.reg_write(UC_X86_REG_ECX,0x200000);uc.reg_write(UC_X86_REG_EDX,exchange);uc.reg_write(UC_X86_REG_EFLAGS,0x46|ifbit)
    uc.mem_write(0x201000,struct.pack('<2I',0x110000,acc));uc.mem_write(0x200000,struct.pack('<I',mem))
    uc.emu_start(0x100000+src,0x110000,count=100)
    return [uc.reg_read(r)for r in regs]+[uc.reg_read(UC_X86_REG_EFLAGS),bytes(uc.mem_read(0x200000,4)).hex()]
values=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678];random.seed(386)
cases=[(a,m,e)for a in values for m in values for e in values]+[(random.getrandbits(32),random.getrandbits(32),random.getrandbits(32))for _ in range(200)]
reports=[];cursor=size
for name,needlehex,asm in patches:
    needle=bytes.fromhex(needlehex);src=b.find(needle,start,start+size)
    assert src>=0 and b.find(needle,src+1,start+size)<0,name
    src_offset=src-start;stub=bytes(ks.asm(asm,addr=cursor)[0]);jump=bytes(ks.asm(f'jmp {cursor}',addr=src_offset)[0])
    dest=file_at(cursor);assert bytes(b[dest:dest+len(stub)])==bytes(len(stub))
    for acc,mem,exchange in cases:
        for ifbit in [0,0x200]:assert run(needle,None,src_offset,cursor,acc,mem,exchange,ifbit)==run(jump,stub,src_offset,cursor,acc,mem,exchange,ifbit),(name,acc,mem,exchange,ifbit)
    b[src:src+len(jump)]=jump;b[dest:dest+len(stub)]=stub
    reports.append({'name':name,'file_offset':hex(src),'object_offset':hex(src_offset),'stub_offset':hex(cursor),'stub_bytes':stub.hex(),'tests':len(cases)*2});cursor+=len(stub)
assert cursor<=np*4096;struct.pack_into('<I',b,obj,cursor)
(out/'VMM32-386-atomics-W3.VXD').write_bytes(b)
report={'captured_fault_va':'0xc002dba5','fault':'lock xadd [ecx],eax','component':'NTKERN','object_size_before':size,'object_size_after':cursor,'patches':reports,'total_semantic_tests':len(patches)*len(cases)*2,'sha256':hashlib.sha256(b).hexdigest()}
(out/'ntkern-atomics-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
