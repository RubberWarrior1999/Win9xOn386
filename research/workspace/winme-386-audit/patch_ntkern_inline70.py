"""Replace the subsequently captured inline NTKERN compare/exchange."""
from pathlib import Path
import struct,sys,json,random,hashlib
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/runtime-patch'
b=bytearray((out/'VMM32-386-atomics-W3.VXD').read_bytes());wx=struct.unpack_from('<I',b,0x3c)[0];count=struct.unpack_from('<H',b,wx+4)[0]
entry=next(wx+16+i*16 for i in range(count) if bytes(b[wx+16+i*16:wx+24+i*16]).strip()==b'NTKERN')
le=struct.unpack_from('<I',b,entry+8)[0];u=lambda at:struct.unpack_from('<I',b,le+at)[0]
obj=le+u(0x40);size,base,flags,page,np,res=struct.unpack_from('<6I',b,obj)
assert size==63201 and page==1 and np==16
pm=le+u(0x48)
def file_at(offset):
    m=pm+(page-1+offset//4096)*4;physical=int.from_bytes(b[m:m+3],'big');assert b[m+3]==0
    return u(0x80)+(physical-1)*4096+offset%4096
needle=bytes.fromhex('f00fb10ab800000000750140');start=file_at(0);hits=[];pos=start
while (pos:=b.find(needle,pos,start+size))>=0:hits.append(pos);pos+=1
assert len(hits)==5
cursor=size
asm_template='''pushfd;cli;push ebx;cmp eax,[edx];jne mismatch;mov [edx],ecx;jmp finish;
mismatch:mov eax,[edx];finish:pushfd;pop ebx;and ebx,0xfffffdff;
test byte ptr [esp+5],2;jz apply;or ebx,0x200;
apply:mov [esp+4],ebx;pop ebx;popfd;mov eax,0;jmp {end}'''
ks=Ks(KS_ARCH_X86,KS_MODE_32)
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP]
def run(acc,mem,exchange,ifbit,patched):
    uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(0x100000,0x20000);uc.mem_map(0x200000,0x2000)
    uc.mem_write(0x100000+src_offset,jump if patched else needle[:9])
    if patched:uc.mem_write(0x100000+cursor,stub)
    for i,r in enumerate(regs):uc.reg_write(r,0x12345678+i)
    uc.reg_write(UC_X86_REG_ESP,0x201000);uc.reg_write(UC_X86_REG_EAX,acc);uc.reg_write(UC_X86_REG_ECX,exchange);uc.reg_write(UC_X86_REG_EDX,0x200000);uc.reg_write(UC_X86_REG_EFLAGS,0x46|ifbit)
    uc.mem_write(0x200000,struct.pack('<I',mem));uc.emu_start(0x100000+src_offset,0x100000+end,count=100)
    return [uc.reg_read(r)for r in regs]+[uc.reg_read(UC_X86_REG_EFLAGS),bytes(uc.mem_read(0x200000,4)).hex()]
values=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678];random.seed(386)
cases=[(a,m,e)for a in values for m in values for e in values]+[(random.getrandbits(32),random.getrandbits(32),random.getrandbits(32))for _ in range(200)]
reports=[]
for src in hits:
    src_offset=src-start;end=src_offset+9
    stub=bytes(ks.asm(asm_template.format(end=end),addr=cursor)[0]);jump=bytes(ks.asm(f'jmp {cursor}',addr=src_offset)[0]);dest=file_at(cursor)
    assert bytes(b[dest:dest+len(stub)])==bytes(len(stub)) and cursor+len(stub)<=np*4096
    for acc,mem,exchange in cases:
        for ifbit in [0,0x200]:assert run(acc,mem,exchange,ifbit,False)==run(acc,mem,exchange,ifbit,True),(src,acc,mem,exchange,ifbit)
    b[src:src+9]=jump+bytes([0x90])*(9-len(jump));b[dest:dest+len(stub)]=stub
    reports.append({'file_offset':hex(src),'object_offset':hex(src_offset),'stub_offset':hex(cursor),'stub_bytes':stub.hex(),'semantic_tests':len(cases)*2});cursor+=len(stub)
struct.pack_into('<I',b,obj,cursor)
(out/'VMM32-386-inline-W3.VXD').write_bytes(b)
report={'fault_va':'0xc002a96e','fault':'lock cmpxchg [edx],ecx','patches':reports,'semantic_tests':len(cases)*2*len(hits),'sha256':hashlib.sha256(b).hexdigest()}
(out/'ntkern-inline-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
