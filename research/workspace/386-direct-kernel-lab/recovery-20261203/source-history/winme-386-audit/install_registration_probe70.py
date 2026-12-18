"""Install the registration probe and a one-shot WIN.INI startup on stopped FAT16."""
from pathlib import Path
import struct,ctypes,shutil,json,hashlib
root=Path(__file__).resolve().parent;vm=root/'vm70/Me - 386 - boot diagnosis';out=root/'reports/install-386-v2/boot-failure/registration-repair70'
k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=ctypes.c_void_p;k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)];k.CloseHandle.argtypes=[ctypes.c_void_p]
h=k.OpenProcess(0x1000,False,int((vm/'pid.txt').read_text()))
if h:
 code=ctypes.c_ulong();assert k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h);assert code.value!=259,'Stop guest first'
disk=vm/'disk.img';backup=vm/'disk-before-registration-repair.img';assert not backup.exists();shutil.copy2(disk,backup)
with disk.open('r+b')as f:
 m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0];unit=bps*spc
 rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;total=struct.unpack_from('<H',b,19)[0]or struct.unpack_from('<I',b,32)[0];count=(start+total-dsec)//spc
 f.seek((start+res)*bps);fat=bytearray(f.read(spf*bps))
 for copy in range(1,nf):f.seek((start+res+copy*spf)*bps);assert f.read(spf*bps)==fat
 def chain(c):
  r=[]
  while 2<=c<65520:assert c not in r;r.append(c);c=struct.unpack_from('<H',fat,c*2)[0]
  return r
 def offset(c):return (dsec+(c-2)*spc)*bps
 def find(name,positions):
  for pos,length in positions:
   f.seek(pos);data=f.read(length)
   for at in range(0,len(data),32):
    e=data[at:at+32]
    if not e[0]:return None
    if e[0]==229 or e[11]==15:continue
    n=e[:8].decode('cp437').strip();x=e[8:11].decode('cp437').strip()
    if n+('.'+x if x else '')==name:return pos+at,bytearray(e)
  return None
 rootpos=[(rsec*bps,nr*32)];_,we=find('WINDOWS',rootpos);wp=[(offset(c),unit)for c in chain(struct.unpack_from('<H',we,26)[0])]
 winpos,we=find('WIN.INI',wp);winchain=chain(struct.unpack_from('<H',we,26)[0]);oldsize=struct.unpack_from('<I',we,28)[0]
 old=b''
 for c in winchain:f.seek(offset(c));old+=f.read(unit)
 original=old[:oldsize];assert original==(out/'installed/WINDOWS/WIN.INI').read_bytes()
 assert original.startswith(b'[windows]\r\nload=\r\nrun=\r\n')
 new=original.replace(b'run=\r\n',b'run=C:\\REGFIX.EXE\r\n',1);assert len(new)<=len(old)
 assert find('REGFIX.EXE',rootpos)is None
 exe=(out/'REGFIX.EXE').read_bytes();need=(len(exe)+unit-1)//unit
 free=[c for c in range(2,count+2)if struct.unpack_from('<H',fat,c*2)[0]==0][:need];assert len(free)==need
 for n,c in enumerate(free):struct.pack_into('<H',fat,c*2,free[n+1]if n+1<len(free)else 65535)
 f.seek(rsec*bps);directory=f.read(nr*32)
 slot=next(at for at in range(0,len(directory),32)if directory[at]in (0,229));entry=bytearray(we);entry[:11]=b'REGFIX  EXE';entry[11]=0x20;struct.pack_into('<H',entry,26,free[0]);struct.pack_into('<I',entry,28,len(exe))
 for n,c in enumerate(free):f.seek(offset(c));f.write(exe[n*unit:(n+1)*unit].ljust(unit,b'\0'))
 payload=new+old[len(new):]
 for n,c in enumerate(winchain):f.seek(offset(c));f.write(payload[n*unit:(n+1)*unit])
 f.seek(winpos+28);f.write(struct.pack('<I',len(new)))
 for copy in range(nf):f.seek((start+res+copy*spf)*bps);f.write(fat)
 f.seek(rsec*bps+slot);f.write(entry);f.flush()
 rb=b''
 for c in free:f.seek(offset(c));rb+=f.read(unit)
 assert rb[:len(exe)]==exe
 rb=b''
 for c in winchain:f.seek(offset(c));rb+=f.read(unit)
 assert rb==payload
 f.seek(rsec*bps+slot);assert f.read(32)==entry
(out/'WIN-before.INI').write_bytes(original);(out/'WIN-probe.INI').write_bytes(new)
report={'backup':str(backup),'added_file':'C:\\REGFIX.EXE','startup':'WIN.INI windows/run=C:\\REGFIX.EXE','allocated_clusters':free,'exe_sha256':hashlib.sha256(exe).hexdigest(),'verified_readback':True}
(out/'probe-installed.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
