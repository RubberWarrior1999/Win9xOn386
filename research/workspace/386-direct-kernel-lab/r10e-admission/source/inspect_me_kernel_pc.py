from common import *
import sys,struct
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));from capstone import Cs,CS_ARCH_X86,CS_MODE_32
f=fat_class()(D/'windows/me-A5/disk.img')
try:b=f.read('WINDOWS/SYSTEM/KERNEL32.DLL')
finally:f.close()
pe=struct.unpack_from('<I',b,60)[0];opt=pe+24;base=struct.unpack_from('<I',b,opt+28)[0];table=opt+struct.unpack_from('<H',b,pe+20)[0];pc=3220612519;rva=pc-base
for i in range(struct.unpack_from('<H',b,pe+6)[0]):
 s=table+40*i;vs,va,rs,raw=struct.unpack_from('<4I',b,s+8)
 if va<=rva<va+max(vs,rs):at=raw+rva-va;break
else:raise ValueError((hex(base),hex(pc)))
md=Cs(CS_ARCH_X86,CS_MODE_32);rows=[{'VA':hex(x.address),'bytes':x.bytes.hex(),'instruction':x.mnemonic+' '+x.op_str} for x in md.disasm(b[at:at+96],pc)]
result={'base':hex(base),'PC':hex(pc),'RVA':hex(rva),'KERNEL32_sha256':hashlib.sha256(b).hexdigest(),'instructions':rows};write('Me-KERNEL32-observed-PC.json',result);print(json.dumps(result,indent=2),flush=True)
