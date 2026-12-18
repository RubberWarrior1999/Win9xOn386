from pathlib import Path
import sys,struct,re,json,hashlib
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from capstone import Cs,CS_ARCH_X86,CS_MODE_16,CS_MODE_32
import pefile
root=Path(__file__).resolve().parent;reports=root/'reports';reports.mkdir(exist_ok=True)
summary=[]
paths=list((root/'original/WIN9X').glob('*.BIN'))+list((root/'original/WIN9X').glob('*.EXE'))+[root/'expanded'/x for x in ['suwin.exe','setupx.dll','KRNL386.EXE','winboot.sys','winboot.lf']]+list((root/'payload').glob('*'))
for p in paths:
 if not p.exists():continue
 d=p.read_bytes();ne=struct.unpack_from('<I',d,0x3c)[0] if d[:2]==b'MZ' and len(d)>64 else 0
 strings=[{'offset':hex(m.start()),'text':m.group().decode()} for m in re.finditer(rb'[\x20-\x7e]{5,}',d) if any(x in m.group().lower() for x in [b'386',b'486',b'processor',b'pentium',b'minimum',b'cpu',b'150 mhz'])]
 item={'name':p.name,'size':len(d),'sha256':hashlib.sha256(d).hexdigest(),'strings':strings};summary.append(item)
 blocks=[];mode=CS_MODE_16;rels=[];resources={}
 if d[ne:ne+2]==b'NE':
  item['format']='NE';n=struct.unpack_from('<H',d,ne+0x1c)[0];tab=ne+struct.unpack_from('<H',d,ne+0x22)[0];shift=struct.unpack_from('<H',d,ne+0x32)[0]
  for i in range(n):
   sector,size,flags,minimum=struct.unpack_from('<4H',d,tab+8*i);off=sector<<shift;size=size or 65536
   if sector and not flags&1:blocks.append((i+1,off,size))
   if sector and flags&0x100:
    count=struct.unpack_from('<H',d,off+size)[0]
    for j in range(count):
     typ,flg,src,t1,t2=struct.unpack_from('<BBHHH',d,off+size+2+j*8);sources=[];cur=src
     while cur!=65535 and cur<size and cur not in sources:
      sources.append(cur)
      if flg&4:break
      cur=struct.unpack_from('<H',d,off+cur)[0]
     rels.append({'seg':i+1,'type':typ,'flags':flg,'source_offsets':sources,'file_offsets':[off+s for s in sources],'target1':t1,'target2':t2})
  resource_relative=struct.unpack_from('<H',d,ne+0x24)[0]
  at=ne+resource_relative;rshift=struct.unpack_from('<H',d,at)[0];at+=2
  while resource_relative and p.name.upper()!='KRNL386.EXE' and at+8<=len(d):
   typ=struct.unpack_from('<H',d,at)[0]
   if typ==0:break
   count=struct.unpack_from('<H',d,at+2)[0];at+=8
   for j in range(count):
    off,size,flg,rid,h,usage=struct.unpack_from('<6H',d,at);at+=12
    if typ==0x8006:
     q=off<<rshift
     for z in range(16):
      length=d[q];q+=1;s=d[q:q+length].decode('cp1252',errors='replace');q+=length
      if s:resources[str(((rid&0x7fff)-1)*16+z)]=s
 elif d[ne:ne+4]==b'PE\x00\x00':
  item['format']='PE';pe=pefile.PE(data=d,fast_load=True);mode=CS_MODE_32
  blocks=[(i+1,s.PointerToRawData,s.SizeOfRawData) for i,s in enumerate(pe.sections) if s.Characteristics&0x20000000]
 elif d[ne:ne+2] in [b'LE',b'LX',b'W3',b'W4']:
  item['format']=d[ne:ne+2].decode();print(p.name,'Secondary format',item['format'],'not disassembled');continue
 elif d[:2]==b'MZ':
  item['format']='MZ';off=struct.unpack_from('<H',d,8)[0]*16;blocks=[(0,off,len(d)-off)]
 else:
  item['format']=d[ne:ne+2].decode('ascii',errors='replace');print(p.name,'Unsupported header',item['format']);continue
 item['code_blocks']=blocks;md=Cs(CS_ARCH_X86,mode);md.skipdata=True;lines=[];cpu=[]
 for seg,off,size in blocks:
  for a,s,m,o in md.disasm_lite(d[off:off+size],0):
   line=f'{off+a:08x} {seg:03x}:{a:04x} {m:12} {o}';lines.append(line)
   if m in ['pushfd','popfd','cpuid','bswap','cmpxchg','cmpxchg8b','xadd','invd','wbinvd','rdtsc'] or any(x in o for x in ['0x40000','0x200000']):cpu.append(line)
 item['cpu_candidates']=cpu
 reportname=('installed-' if p.parent.name=='payload' else '')+p.name
 (reports/(reportname+'.asm.txt')).write_text('\n'.join(lines))
 if rels:(reports/(p.name+'.relocations.json')).write_text(json.dumps(rels,indent=2))
 if resources:(reports/(p.name+'.strings.json')).write_text(json.dumps(resources,indent=2))
 print(p.name,item.get('format'), 'CPU candidates',len(cpu))
 for x in cpu[:40]:print(' ',x)
 for rid,s in resources.items():
  if any(x in s.lower() for x in ['processor','pentium','486','150 mhz']):print(' resource',hex(int(rid)),s)
(reports/'binary-analysis.json').write_text(json.dumps(summary,indent=2))
