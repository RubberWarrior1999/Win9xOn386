"""Sample the emulator CPU state read-only to identify sustained guest loops."""
from pathlib import Path
import ctypes as C,struct,json,sys,time,collections
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid')
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import probe_guest_memory as p,pefile
root=Path(__file__).resolve().parent;pid=int(sys.argv[1])
h=p.k.OpenProcess(0x410,False,pid);assert h
try:
 n=p.W.DWORD(32768);name=C.create_unicode_buffer(n.value);assert p.k.QueryFullProcessImageNameW(h,0,name,C.byref(n))
 assert Path(name.value).resolve()==(root/'emulator70/86Box.exe').resolve()
 expected=pefile.PE(str(root/'emulator70/86Box.exe'),fast_load=True);base=None
 for r in p.regions(h):
  if r.Type==0x1000000 and r.BaseAddress==r.AllocationBase:
   try:
    pe=pefile.PE(data=p.read(h,r.BaseAddress,4096),fast_load=True)
    if pe.FILE_HEADER.TimeDateStamp==expected.FILE_HEADER.TimeDateStamp and pe.OPTIONAL_HEADER.SizeOfImage==expected.OPTIONAL_HEADER.SizeOfImage:base=r.BaseAddress;break
   except(OSError,pefile.PEFormatError):pass
 assert base;samples=[]
 for _ in range(400):
  b=p.read(h,base+0x5def100,416)
  samples.append({'pc':hex(struct.unpack_from('<I',b,0x44)[0]),'csbase':hex(struct.unpack_from('<I',b,0xfc)[0]),'cs':hex(struct.unpack_from('<H',b,0x106)[0]),'ecx':hex(struct.unpack_from('<I',b,4)[0]),'esp':hex(struct.unpack_from('<I',b,16)[0])})
  time.sleep(.02)
 out=root/'reports/install-386-v2/boot-failure/post-setup-gray-second70/execution-samples.json';out.write_text(json.dumps(samples,indent=2))
 print('PCs',collections.Counter(x['pc']for x in samples).most_common(25))
 print('64K regions',collections.Counter((hex(int(x['pc'],16)&~65535),x['cs'])for x in samples).most_common(20))
 print('Linear 64K regions',collections.Counter((hex((int(x['pc'],16)+int(x['csbase'],16))&~65535),x['cs'])for x in samples).most_common(20))
finally:p.k.CloseHandle(h)
