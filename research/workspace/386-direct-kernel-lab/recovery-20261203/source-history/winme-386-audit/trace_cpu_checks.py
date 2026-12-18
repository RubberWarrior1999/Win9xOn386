from pathlib import Path
import struct,json,sys
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
root=Path(__file__).resolve().parent
for name in ['W9XSETUP.BIN','suwin.exe','setupx.dll']:
 source=root/'original/WIN9X'/name if name.endswith('.BIN') else root/'expanded'/name
 d=source.read_bytes();ne=struct.unpack_from('<I',d,0x3c)[0]
 modtab=ne+struct.unpack_from('<H',d,ne+0x28)[0];imptab=ne+struct.unpack_from('<H',d,ne+0x2a)[0];nmods=struct.unpack_from('<H',d,ne+0x1e)[0]
 mods=[]
 for i in range(nmods):
  at=imptab+struct.unpack_from('<H',d,modtab+2*i)[0];mods.append(d[at+1:at+1+d[at]].decode())
 print(name,'Modules',mods)
 rels=json.loads((root/'reports'/(name+'.relocations.json')).read_text())
 for r in rels:
  if r['flags']&3==1 and mods[r['target1']-1].upper()=='KERNEL' and r['target2']==132:print(' GetWinFlags relocation',r)
 d=(root/'payload/kernel32.dll').read_bytes();pe=pefile.PE(data=d,fast_load=True)
for va in [0xbffbbe34,0xbffbbe38,0xbffbbe3c,0xbffbbe40]:
 rva=va-pe.OPTIONAL_HEADER.ImageBase
 off=pe.get_offset_from_rva(rva);ptr=struct.unpack_from('<I',d,off)[0]
 print('Kernel32 initial dispatch table',hex(rva),hex(ptr))
v=(root/'payload/vmm32.vxd').read_bytes();ne=struct.unpack_from('<I',v,0x3c)[0]
print('VMM32 secondary header',hex(ne),v[ne:ne+16].hex())
