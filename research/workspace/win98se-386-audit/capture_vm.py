from pathlib import Path
import sys,ctypes as C,struct,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid')
import probe_guest_memory as p
root=Path(__file__).resolve().parent
pid=int((root/'vm/original/pid.txt').read_text().strip())
h=p.k.OpenProcess(0x410,False,pid)
if not h:raise C.WinError(C.get_last_error())
try:
 name=C.create_unicode_buffer(32768);n=p.W.DWORD(32768)
 assert p.k.QueryFullProcessImageNameW(h,0,name,C.byref(n))
 assert Path(name.value).resolve()==(root/'emulator/86Box.exe').resolve()
 regions=list(p.regions(h));out=root/'reports/baseline';out.mkdir(exist_ok=True)
 sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
 import pefile
 exe=pefile.PE(name.value,fast_load=True)
 for base in set(r.AllocationBase for r in regions if r.Type==0x1000000):
  try:
   hdr=pefile.PE(data=p.read(h,base,4096),fast_load=True)
   if (hdr.FILE_HEADER.TimeDateStamp,hdr.OPTIONAL_HEADER.SizeOfImage)==(exe.FILE_HEADER.TimeDateStamp,exe.OPTIONAL_HEADER.SizeOfImage):
    s=p.read(h,base+0x419d0c0,416)
    cpu={'pc':hex(struct.unpack_from('<I',s,0x44)[0]),'csbase':hex(struct.unpack_from('<I',s,0xfc)[0]),'cs':hex(struct.unpack_from('<H',s,0x106)[0]),'cr0':hex(struct.unpack_from('<I',s,0x18c)[0])}
    print(cpu);(out/'cpu.json').write_text(json.dumps(cpu))
  except (OSError,pefile.PEFormatError):pass
 for r in regions:
  if r.Type==0x20000 and r.Protect==4 and 32*1024**2<=r.RegionSize<=32*1024**2+4096:
   b=p.read(h,r.BaseAddress,32*1024**2);(out/'guest-ram.bin').write_bytes(b)
   print('RAM',hex(r.BaseAddress),'DOS text',''.join(chr(c) if 32<=c<127 else '.' for c in b[0xb8000:0xb8fa0:2]))
 # VGA text is device memory and may have its own allocation.
 for r in regions:
  if r.Type!=0x20000 or r.Protect!=4 or not 65536<=r.RegionSize<=2*1024**2:continue
  b=p.read(h,r.BaseAddress,r.RegionSize)
  for pat in [b'A\x07M\x07I',b'A\x07m\x07e',b'W\x07I\x07N',b'W\x07i\x07n',b'M\x07S\x07C',b'r\x07e\x07q\x07u',b'A\x07\x00\x00M\x07\x00\x00I',b'M\x07\x00\x00S\x07\x00\x00C',b'W\x07\x00\x00I\x07\x00\x00N']:
   pos=b.find(pat)
   if pos>=0:
    (out/f'vram-{r.BaseAddress:x}.bin').write_bytes(b)
    print('Text candidate',hex(r.BaseAddress),hex(pos))
    stride=4 if b'\x00\x00' in pat else 2
    for at in range(0,len(b)-2000*stride+1,2000*stride):
     text='\n'.join(''.join(chr(c) if 32<=c<127 else ' ' for c in b[at+y*80*stride:at+(y+1)*80*stride:stride]) for y in range(25))
     if any(x in text for x in ['WIN98SE','requires','MSCDEX','American','Setup','CD-ROM']):print(text)
    break
finally:p.k.CloseHandle(h)
