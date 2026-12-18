from pathlib import Path
import sys,struct,re
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from capstone import Cs, CS_ARCH_X86, CS_MODE_16
root=Path(__file__).resolve().parent
reports=root/'reports'; reports.mkdir(exist_ok=True)
md=Cs(CS_ARCH_X86,CS_MODE_16); md.skipdata=True
for p in list((root/'original/WIN98').glob('*.BIN'))+list((root/'original/WIN98').glob('*.EXE'))+list((root/'expanded').glob('*')):
 if not p.is_file(): continue
 d=p.read_bytes()
 hits=[]
 for m in re.finditer(rb'[\x20-\x7e]{5,}',d):
  if any(x in m.group().lower() for x in [b'386',b'486',b'processor',b'procesador',b'pentium',b'minimum',b'minimo',b'cpu']): hits.append((hex(m.start()),m.group().decode()))
 if hits: print(p.name,hits)
 if p.name.upper() not in ['KRNL386.EXE','SETUP.EXE','DOSSETUP.BIN','W98SETUP.BIN','OEMSETUP.EXE','SUWIN.EXE','SETUPX.DLL']: continue
 ne=struct.unpack_from('<I',d,0x3c)[0] if d[:2]==b'MZ' and len(d)>64 else 0
 blocks=[]
 if d[ne:ne+2]==b'NE':
  n=struct.unpack_from('<H',d,ne+0x1c)[0]; tab=ne+struct.unpack_from('<H',d,ne+0x22)[0]; shift=struct.unpack_from('<H',d,ne+0x32)[0]
  for i in range(n):
   sector,size,flags,minimum=struct.unpack_from('<4H',d,tab+8*i)
   if sector and not flags&1: blocks.append((i+1,sector<<shift,size or 65536))
 elif d[:2]==b'MZ': blocks=[(0,struct.unpack_from('<H',d,8)[0]*16,len(d)-struct.unpack_from('<H',d,8)[0]*16)]
 else: blocks=[(0,0,len(d))]
 lines=[]
 for seg,off,size in blocks:
  for a,s,m,o in md.disasm_lite(d[off:off+size],0): lines.append(f'{off+a:08x} {seg:03x}:{a:04x} {m:12} {o}')
 (reports/(p.name+'.asm.txt')).write_text('\n'.join(lines))
 print('Disassembled',p.name,'segments',blocks)
