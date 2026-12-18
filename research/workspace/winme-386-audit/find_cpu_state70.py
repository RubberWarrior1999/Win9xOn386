from pathlib import Path
import sys,struct,ctypes as C,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid')
from capstone import Cs,CS_ARCH_X86,CS_MODE_64
import pefile,probe_guest_memory as p
root=Path(__file__).resolve().parent; exe=root/'emulator70/86Box.exe';q=pefile.PE(str(exe),fast_load=True)
raw=exe.read_bytes(); md=Cs(CS_ARCH_X86,CS_MODE_64); md.detail=True; cand=set()
for sec in q.sections:
    if not sec.Characteristics&0x20000000:continue
    b=sec.get_data(); pos=0
    while True:
        at=b.find(bytes.fromhex('10000060'),pos)
        if at<0:break
        pos=at+1
        if at<6 or b[at-6:at-4]!=b'\xc7\x05':continue
        a=q.OPTIONAL_HEADER.ImageBase+sec.VirtualAddress+at-6
        ins=next(md.disasm(b[at-6:at+4],a))
        target=ins.address+ins.size+ins.operands[0].mem.disp-q.OPTIONAL_HEADER.ImageBase
        cand.add(target)
pid=int((root/'vm70/Me - 386 - boot diagnosis/pid.txt').read_text());h=p.k.OpenProcess(0x410,False,pid);assert h
try:
    n=p.W.DWORD(32768);name=C.create_unicode_buffer(32768);assert p.k.QueryFullProcessImageNameW(h,0,name,C.byref(n));assert Path(name.value).resolve()==exe.resolve()
    base=None
    for r in p.regions(h):
        if r.Type==0x1000000 and r.BaseAddress==r.AllocationBase:
            try:
                hdr=pefile.PE(data=p.read(h,r.BaseAddress,4096),fast_load=True)
                if hdr.FILE_HEADER.TimeDateStamp==q.FILE_HEADER.TimeDateStamp and hdr.OPTIONAL_HEADER.SizeOfImage==q.OPTIONAL_HEADER.SizeOfImage:base=r.BaseAddress
            except Exception:pass
    assert base
    found=[]
    if not cand:
        for sec in q.sections:
            if not sec.Characteristics&0x80000000 or sec.Misc_VirtualSize<4096:continue
            for block in range(0,sec.Misc_VirtualSize,4*1024**2):
                try:data=p.read(h,base+sec.VirtualAddress+block,min(4*1024**2,sec.Misc_VirtualSize-block))
                except OSError:continue
                pos=0
                while True:
                    at=data.find(bytes.fromhex('f0ffff7f'),pos)
                    if at<0:break
                    pos=at+1
                    rva=sec.VirtualAddress+block+at
                    if at<0x18c:continue
                    state=data[at-0x18c:at-0x18c+416]
                    if len(state)!=416:continue
                    csbase=struct.unpack_from('<I',state,0xfc)[0];cs=struct.unpack_from('<H',state,0x106)[0]
                    if csbase==cs*16 and cs in [0xffff,0xf000,0x937b,0x9df]:cand.add(rva)
    for cr0rva in cand:
        state=p.read(h,base+cr0rva-0x18c,416)
        d=lambda at:struct.unpack_from('<I',state,at)[0]
        item={'cpu_state_rva':hex(cr0rva-0x18c),'cr0_rva':hex(cr0rva),'cr0':hex(d(0x18c)),'pc':hex(d(0x44)),'csbase':hex(d(0xfc)),'cs':hex(struct.unpack_from('<H',state,0x106)[0]),'regs':[hex(d(at)) for at in range(0,32,4)]}
        found.append(item)
    (root/'reports/install-386-v2/boot-failure/cpu-state70-candidates.json').write_text(json.dumps(found,indent=2))
    print(json.dumps(found,indent=2))
finally:p.k.CloseHandle(h)
