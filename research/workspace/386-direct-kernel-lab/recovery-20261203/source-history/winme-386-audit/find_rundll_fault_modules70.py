from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'extract_boot_files.py').read_text().replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/rundll32-kernel32-live/modules'").replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'")
s=s.replace("elif e['name'] in [","elif e['name'].endswith(('.DLL','.EXE','.AX')) or e['name'] in [")
s=s.replace('print(json.dumps(extracted,indent=2))','')
exec(compile(s,str(__file__),'exec'))
import sys
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
md=Cs(CS_ARCH_X86,CS_MODE_32)
for p in out.rglob('*'):
    if not p.is_file():continue
    try:q=pefile.PE(str(p),fast_load=True)
    except pefile.PEFormatError:continue
    lo=q.OPTIONAL_HEADER.ImageBase;hi=lo+q.OPTIONAL_HEADER.SizeOfImage
    for pc in [0x77bed602,0x77f192e0]:
        if lo<=pc<hi:
            rva=pc-lo;offset=q.get_offset_from_rva(rva);b=p.read_bytes();print('MODULE',p.name,hex(lo),hex(hi),'PC',hex(pc),'RVA',hex(rva),'offset',hex(offset),'code',[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(b[offset:offset+48],pc)])
