"""Read-only first-seen guest exception captures from the authorized emulator."""
from pathlib import Path
import sys,ctypes as C,struct,time,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid')
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import probe_guest_memory as p,pefile
root=Path(__file__).resolve().parent;pid=int(sys.argv[1]);duration=int(sys.argv[2])
out=root/'reports/install-386-v2/boot-failure'/(sys.argv[3]if len(sys.argv)>3 else 'normal-explorer-watch70');out.mkdir(exist_ok=True)
h=p.k.OpenProcess(0x410,False,pid);assert h
try:
 n=p.W.DWORD(32768);name=C.create_unicode_buffer(n.value);assert p.k.QueryFullProcessImageNameW(h,0,name,C.byref(n));assert Path(name.value).resolve()==(root/'emulator70/86Box.exe').resolve()
 q=pefile.PE(str(root/'emulator70/86Box.exe'),fast_load=True);base=ramaddr=None
 for r in p.regions(h):
  if r.Type==0x1000000 and r.BaseAddress==r.AllocationBase:
   try:
    pe=pefile.PE(data=p.read(h,r.BaseAddress,4096),fast_load=True)
    if pe.FILE_HEADER.TimeDateStamp==q.FILE_HEADER.TimeDateStamp and pe.OPTIONAL_HEADER.SizeOfImage==q.OPTIONAL_HEADER.SizeOfImage:base=r.BaseAddress
   except(OSError,pefile.PEFormatError):pass
  if r.Type==0x20000 and r.Protect==4 and 32*1024**2<=r.RegionSize<=32*1024**2+4096:ramaddr=r.BaseAddress
 assert base and ramaddr
 start=time.monotonic();seen=set();records=[];samples=0
 while time.monotonic()-start<duration:
  ram=p.read(h,ramaddr,32*1024**2);samples+=1
  for code in [0xc000001d,0xc0000005,0xc0000096,0xc0000094,0xc00000fd]:
   needle=struct.pack('<I',code);at=0
   while (at:=ram.find(needle,at))>=0:
    pos=at;at+=4
    if pos+80>len(ram):continue
    c,flags,ptr,pc,num=struct.unpack_from('<5I',ram,pos)
    if not(flags<=63 and 0x400000<=pc<0xc0000000 and num<=15):continue
    key=(code,pc)
    if key in seen:continue
    seen.add(key);tag=f'capture-{len(records):02d}';folder=out/tag;folder.mkdir(exist_ok=True)
    (folder/'ram.bin').write_bytes(ram);(folder/'cpu.bin').write_bytes(p.read(h,base+0x5def100,416));(folder/'globals.bin').write_bytes(p.read(h,base+0x5def000,0x4000))
    item={'elapsed':round(time.monotonic()-start,3),'code':hex(code),'pc':hex(pc),'record_physical':hex(pos),'flags':flags,'parameters':[hex(x)for x in struct.unpack_from('<'+'I'*num,ram,pos+20)]if num else [],'capture':str(folder)}
    records.append(item);print(json.dumps(item),flush=True);(out/'records.json').write_text(json.dumps(records,indent=2))
  time.sleep(.5)
 print('Finished read-only exception watch; samples:',samples,'records:',len(records),flush=True)
finally:p.k.CloseHandle(h)
