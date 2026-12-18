"""Route four KERNEL32 interlocked fast paths to their existing VxD fallbacks."""
from pathlib import Path
import sys,hashlib,json,struct,ctypes,shutil
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
root=Path(__file__).resolve().parent;out=root/'reports/install-386-v2/boot-failure/runtime-patch'
source=out.parent/'installed/WINDOWS/SYSTEM/KERNEL32.DLL';original=source.read_bytes();b=bytearray(original);pe=pefile.PE(data=b);md=Cs(CS_ARCH_X86,CS_MODE_32)
patches=[]
for name,rva,target,expected in [('increment',0x431f,0x4326,'0fc101'),('decrement',0x4346,0x434d,'0fc101'),('compare_exchange',0x4383,0x4389,'0fb111'),('exchange_add',0x43b0,0x43b6,'0fc101')]:
    off=pe.get_offset_from_rva(rva);assert b[off:off+3]==bytes.fromhex(expected)
    before=next(md.disasm(b[off:off+3],rva));new=bytes([0xeb,target-rva-2]);after=next(md.disasm(new,rva))
    assert after.mnemonic=='jmp' and int(after.op_str,16)==target
    b[off:off+2]=new
    patches.append({'name':name,'rva':hex(rva),'instruction_before':before.mnemonic+' '+before.op_str,'fallback_rva':hex(target),'original_bytes':expected,'new_bytes':new.hex()})
assert sum(x!=y for x,y in zip(original,b))==8
dest=out/'KERNEL32-386.DLL';dest.write_bytes(b)
report={'captured_exception':'STATUS_ILLEGAL_INSTRUCTION 0xc000001d','exception_address':'0xbff6431f','module_image_base':'0xbff60000','method':'Use the existing 386/VxD interlocked paths; no CLI in ring 3','changed_bytes':8,'patches':patches,'old_sha256':hashlib.sha256(original).hexdigest(),'new_sha256':hashlib.sha256(b).hexdigest(),'boot_validation':'pending'}
(out/'kernel32-dispatch-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
