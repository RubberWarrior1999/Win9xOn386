"""Replace nine LOCK XADD sites in the already BSWAP-patched TCPIP.SYS."""
from pathlib import Path
import sys,struct,json,hashlib,random
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32,CS_GRP_JUMP,CS_GRP_CALL
from capstone.x86 import X86_OP_IMM
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/runtime-patch'
original=(out/'TCPIP-386.SYS').read_bytes();b=bytearray(original);pe=pefile.PE(data=b);md=Cs(CS_ARCH_X86,CS_MODE_32);md.detail=True;ks=Ks(KS_ARCH_X86,KS_MODE_32)
sites=[0x2999,0xf700,0xf787,0xfb2c,0xfc71,0x100c0,0x104e3,0x1c047,0x2a660]
found=[sec.VirtualAddress+i for sec in pe.sections if sec.Characteristics&0x20000000 for i in range(len(sec.get_data())-3)if sec.get_data()[i:i+4]==bytes.fromhex('f00fc101')];assert found==sites
relocs={e.rva:e for block in pe.DIRECTORY_ENTRY_BASERELOC for e in block.entries if e.type==3}
last=pe.sections[-1];cursor=len(b);assert cursor%32==0
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
random.seed(386);v=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678];cases=[(a,m)for a in v for m in v]+[(random.getrandbits(32),random.getrandbits(32))for _ in range(64)]
memory=bytes((i*37+i//7)%256 for i in range(0x4000))
asm='''pushfd;cli;push edx;mov edx,[ecx];add [ecx],eax;mov eax,edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd'''
reports=[];moved=[]
def run(base,acc,mem,flags,patched):
    uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(base,0x40000);uc.mem_map(0x200000,0x4000);uc.mem_write(0x200000,memory)
    code=bytearray(stub if patched else stolen)
    for old,new in relocpairs:
        off=new-cursor if patched else old-src;struct.pack_into('<I',code,off,(struct.unpack_from('<I',code,off)[0]+base-pe.OPTIONAL_HEADER.ImageBase)&0xffffffff)
    uc.mem_write(base+src,jump+b'\x90'*(length-5)if patched else bytes(code))
    if patched:uc.mem_write(base+cursor,bytes(code))
    for r,val in zip(regs,[acc,0x200900,0x200800,0x200a00,0x202800,0x201800,0x200b00,0x200c00]):uc.reg_write(r,val)
    uc.reg_write(UC_X86_REG_EFLAGS,flags);uc.mem_write(0x200900,struct.pack('<I',mem));uc.emu_start(base+src,base+src+length,count=100)
    result=bytearray(uc.mem_read(0x200000,0x4000));scratchend=min(0x2800,uc.reg_read(UC_X86_REG_ESP)-0x200000);result[0x27f4:scratchend]=bytes(max(0,scratchend-0x27f4))
    return [uc.reg_read(r)for r in regs]+[uc.reg_read(UC_X86_REG_EFLAGS),bytes(result)]
for src in sites:
    length=0;instructions=[]
    for ins in md.disasm(original[src:src+20],src):
        instructions.append(ins);length+=ins.size
        if length>=5:break
    assert instructions[0].mnemonic=='lock xadd' and instructions[0].op_str=='dword ptr [ecx], eax'
    assert not any(ins.group(CS_GRP_JUMP)or ins.group(CS_GRP_CALL)for ins in instructions[1:])
    stolen=original[src:src+length];atomic=bytes(ks.asm(asm,addr=cursor)[0]);stub=atomic+stolen[4:];stub+=bytes(ks.asm(f'jmp {src+length}',addr=cursor+len(stub))[0]);jump=bytes(ks.asm(f'jmp {cursor}',addr=src)[0])
    relocpairs=[(r,cursor+len(atomic)+r-src-4)for r in relocs if src<=r<src+length]
    for base in [0x100000,0x400000]:
        for acc,mem in cases:
            for flags in [0x46,0x246]:
                a=run(base,acc,mem,flags,False);z=run(base,acc,mem,flags,True)
                if a!=z:print('DIFF',hex(src),list(map(hex,a[:-1])),list(map(hex,z[:-1])),[(hex(i),v,w)for i,(v,w)in enumerate(zip(a[-1],z[-1]))if v!=w][:20]);raise AssertionError((hex(src),base,acc,mem,flags))
    b[src:src+length]=jump+b'\x90'*(length-5);b+=stub
    reports.append({'rva':hex(src),'original':stolen.hex(),'stub_rva':hex(cursor),'stub_bytes':stub.hex(),'tests':len(cases)*4,'relocation_moves':[(hex(a),hex(z))for a,z in relocpairs]});moved+=relocpairs;cursor+=len(stub)
assert len(moved)==1 and moved[0][0]==0x2a665
old,new=moved[0];entry=relocs[old];struct.pack_into('<H',b,entry.struct.get_file_offset(),old&4095)
directory=pe.OPTIONAL_HEADER.DATA_DIRECTORY[5];endreloc=directory.VirtualAddress+directory.Size
block=struct.pack('<IIHH',new&~4095,12,0x3000|(new&4095),0);assert b[endreloc:endreloc+12]==bytes(12);b[endreloc:endreloc+12]=block
struct.pack_into('<I',b,directory.get_field_absolute_offset('Size'),directory.Size+12)
end=(len(b)+31)//32*32;b+=bytes(end-len(b));newsize=end-last.VirtualAddress
struct.pack_into('<I',b,last.get_file_offset()+8,newsize);struct.pack_into('<I',b,last.get_file_offset()+16,newsize);struct.pack_into('<I',b,pe.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),end)
q=pefile.PE(data=b);struct.pack_into('<I',b,q.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),q.generate_checksum());q=pefile.PE(data=b)
newrelocs={e.rva for block in q.DIRECTORY_ENTRY_BASERELOC for e in block.entries if e.type==3};assert newrelocs==(set(relocs)-{old})|{new}
# Check direct branches throughout executable sections, continuing past embedded data.
md.skipdata=True;md.detail=False;bad=[];branches=0
for sec in pe.sections:
    if sec.Characteristics&0x20000000:
        for ins in md.disasm(sec.get_data()[:sec.Misc_VirtualSize],sec.VirtualAddress):
            if ins.mnemonic.startswith('j') or ins.mnemonic=='call':
                try:target=int(ins.op_str,16)
                except ValueError:continue
                branches+=1
                if any(int(p['rva'],16)<target<int(p['rva'],16)+len(bytes.fromhex(p['original']))for p in reports):bad.append((hex(ins.address),hex(target)))
assert not bad,bad
(out/'TCPIP-386-atomics.SYS').write_bytes(b)
report={'fault_address':'0xc29d55e0','fault_rva':'0x2a660','instruction':'LOCK XADD [ECX],EAX','same_module':'TCPIP.SYS, registered as VxD tcpip(01)','patches':reports,'semantic_tests':sum(p['tests']for p in reports),'direct_branches_checked':branches,'file_size':len(b),'relocation_entries_preserved_except_moved_push_operand':True,'sha256':hashlib.sha256(b).hexdigest()}
(out/'tcpip-xadd-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
