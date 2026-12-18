"""Read guest state from the exact test PID; no input or process writes."""
from pathlib import Path
import sys,ctypes as C,struct,json,re
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid')
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import probe_guest_memory as p
import pefile
root=Path(__file__).resolve().parent;label=sys.argv[1] if len(sys.argv)>1 else 'boot-386'
assert re.fullmatch('[a-z0-9-]+',label)
vm=root/'vm'/label;out=root/'reports'/label;out.mkdir(exist_ok=True)
pid=int((vm/'pid.txt').read_text().strip());h=p.k.OpenProcess(0x410,False,pid)
assert h
try:
 name=C.create_unicode_buffer(32768);n=p.W.DWORD(32768)
 assert p.k.QueryFullProcessImageNameW(h,0,name,C.byref(n))
 assert Path(name.value).resolve() in [(root.parent/'win98se-386-audit/emulator/86Box.exe').resolve(),(vm/'86Box.exe').resolve(),(root/'vm/install-386-v1/86Box.exe').resolve()]
 regs=list(p.regions(h));exe=pefile.PE(name.value,fast_load=True);report={'pid':pid,'read_only':True,'vm':str(vm),'screens':[]}
 for base in {r.AllocationBase for r in regs if r.Type==0x1000000}:
  try:
   hdr=pefile.PE(data=p.read(h,base,4096),fast_load=True)
   if (hdr.FILE_HEADER.TimeDateStamp,hdr.OPTIONAL_HEADER.SizeOfImage)!=(exe.FILE_HEADER.TimeDateStamp,exe.OPTIONAL_HEADER.SizeOfImage):continue
   assert exe.FILE_HEADER.TimeDateStamp==0x68fd7ef9 and exe.OPTIONAL_HEADER.SizeOfImage==0x9512000
   s=p.read(h,base+0x419d0c0,416);d=lambda at:struct.unpack_from('<I',s,at)[0]
   cpu={'pc':hex(d(0x44)),'oldpc':hex(d(0x48)),'csbase':hex(d(0xfc)),'cs':hex(struct.unpack_from('<H',s,0x106)[0]),'cr0':hex(d(0x18c)),'abrt':s[0x5a],'registers':dict(zip(['eax','ecx','edx','ebx','esp','ebp','esi','edi'],[hex(d(i)) for i in range(0,32,4)]))}
   cpu['segment_layout_dump']=s[0xf4:0x190].hex()
   report['cpu']=cpu;print('CPU',{k:v for k,v in cpu.items() if k!='segment_layout_dump'})
  except (OSError,pefile.PEFormatError):pass
 for r in regs:
  if r.Type==0x20000 and r.Protect==4 and 32*1024**2<=r.RegionSize<=32*1024**2+4096:
   b=p.read(h,r.BaseAddress,32*1024**2);(out/'guest-ram.bin').write_bytes(b)
   report['bios_floppy_status']=hex(b[0x441]);report['bios_equipment_word']=hex(struct.unpack_from('<H',b,0x410)[0]);report['bios_boot_sector']=b[0x7c00:0x7c10].hex()
   report['video_mode']=hex(b[0x449]);report['video_columns']=struct.unpack_from('<H',b,0x44a)[0];report['video_page_offset']=struct.unpack_from('<H',b,0x44e)[0]
   print('BDA',report['bios_floppy_status'],report['bios_equipment_word'],'boot sector',report['bios_boot_sector'],'video',report['video_mode'])
   pc=int(report['cpu']['pc'],16)+int(report['cpu']['csbase'],16)
   report['guest_code_near_pc']=b[max(0,pc-16):pc+32].hex()
 # Heap regions may merge while setup allocates memory; retain known addresses.
 for old in out.glob('vram-*.bin'):
  m=re.fullmatch('vram-([0-9a-f]+)\\.bin',old.name)
  if not m:continue
  address=int(m[1],16)
  if not any(r.BaseAddress<=address and address+old.stat().st_size<=r.BaseAddress+r.RegionSize and r.Protect==4 for r in regs):continue
  try:
   b=p.read(h,address,old.stat().st_size)
   (out/f'vram-{address:x}-current.bin').write_bytes(b)
   report.setdefault('vram_regions',[]).append({'base':hex(address),'size':len(b)})
  except OSError:pass
 # VGA planes can contain font bytes between character/attribute pairs.
 needles=[b'Windows Me CD-ROM',b'American Megatrends',b'Drive R:',b'MSCDEX',b'requires',b'Non-System',b'Disk Boot',b'Boot Failure',b'Bad or missing',b'COMMAND',b'A:\\>']
 for r in regs:
  if r.Type!=0x20000 or r.Protect!=4 or not 65536<=r.RegionSize<=2*1024**2:continue
  b=p.read(h,r.BaseAddress,r.RegionSize)
  if (out/f'vram-{r.BaseAddress:x}.bin').exists():
   (out/f'vram-{r.BaseAddress:x}-current.bin').write_bytes(b)
   report.setdefault('vram_regions',[]).append({'base':hex(r.BaseAddress),'size':r.RegionSize})
  for stride in [2,4,8]:
   for phase in range(stride):
    chars=b[phase::stride]
    hits=[chars.find(x) for x in needles];hits=[x for x in hits if x>=0]
    if not hits:continue
    pos=min(hits);start=max(0,(pos//80-10)*80);end=min(len(chars),start+2000)
    attrs=b[phase+1+start*stride:phase+1+end*stride:stride]
    if not attrs or sum(x in [0,7,15,112,31,79,23,14,113] for x in attrs)/len(attrs)<0.8:continue
    text='\n'.join(''.join(chr(c) if 32<=c<127 else ' ' for c in chars[at:at+80]) for at in range(start,end,80))
    entry={'host_vram':hex(r.BaseAddress),'stride':stride,'phase':phase,'start':hex(start*stride+phase),'text':text};report['screens'].append(entry)
    print('SCREEN',entry['host_vram'],stride,phase,'\n'+text)
    (out/f'vram-{r.BaseAddress:x}.bin').write_bytes(b)
    break
   if report['screens'] and report['screens'][-1]['host_vram']==hex(r.BaseAddress):break
 (out/'capture.json').write_text(json.dumps(report,indent=2))
finally:p.k.CloseHandle(h)
