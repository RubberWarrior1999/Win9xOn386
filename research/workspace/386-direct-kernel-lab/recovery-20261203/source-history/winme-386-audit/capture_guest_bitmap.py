"""Read only the own 86Box guest renderer bitmap, not the Windows desktop."""
from pathlib import Path
import sys,re,ctypes as C,struct,json,zlib,binascii
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid')
import probe_guest_memory as p
root=Path(__file__).resolve().parent
label=sys.argv[1];assert re.fullmatch('[a-z0-9-]+',label)
out=root/'reports'/label
pid=int((root/'vm'/label/'pid.txt').read_text().strip())
h=p.k.OpenProcess(0x410,False,pid);assert h
def png(path,data,w,h):
 def chunk(tag,b):return struct.pack('>I',len(b))+tag+b+struct.pack('>I',binascii.crc32(tag+b)&0xffffffff)
 raw=bytearray()
 for y in range(h):
  row=data[y*2048*4:y*2048*4+w*4];raw.append(0)
  for x in range(w):raw.extend((row[x*4+2],row[x*4+1],row[x*4]))
 path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b''))
try:
 name=C.create_unicode_buffer(32768);n=p.W.DWORD(32768)
 assert p.k.QueryFullProcessImageNameW(h,0,name,C.byref(n))
 assert Path(name.value).resolve()==(root.parent/'win98se-386-audit/emulator/86Box.exe').resolve()
 regs=list(p.regions(h));found=[];candidates=[]
 for r in regs:
  if r.Type not in [0x20000,0x1000000] or r.Protect not in [4,8] or not 4096<=r.RegionSize<=512*1024**2:continue
  b=p.read(h,r.BaseAddress,r.RegionSize)
  positions=sorted({m.start() for size in [2048,2112,4096] for m in re.finditer(re.escape(struct.pack('<i',size)),b)})
  for at in positions:
   if at+40<=len(b) and struct.unpack_from('<i',b,at+4)[0] in [2048,2112,4096]:
    width,height=struct.unpack_from('<2i',b,at)
    dat,l0,l1,l2=struct.unpack_from('<4Q',b,at+8)
    candidates.append({'address':hex(r.BaseAddress+at),'bytes':b[at:at+48].hex()})
    if l0==dat and l1==dat+width*4 and l2==dat+width*8 and any(t.BaseAddress<=dat and dat+width*4*500<=t.BaseAddress+t.RegionSize and t.Protect==4 for t in regs):
     frame=p.read(h,dat,width*4*500)
     dest=out/f'guest-screen-{len(found)}.png';png(dest,frame,656,500)
     found.append({'bitmap_struct':hex(r.BaseAddress+at),'guest_renderer_data':hex(dat),'bitmap_dimensions':[2048,2048],'saved_crop':[656,500],'path':str(dest)})
 (out/'guest-bitmap.json').write_text(json.dumps({'pid':pid,'read_only':True,'bitmaps':found,'candidates':candidates,'large_regions':[{'base':hex(r.BaseAddress),'size':r.RegionSize,'protect':r.Protect,'type':r.Type} for r in regs if r.RegionSize>=8*1024**2]},indent=2));print(json.dumps(found,indent=2));print('candidates',candidates[:10])
finally:p.k.CloseHandle(h)
