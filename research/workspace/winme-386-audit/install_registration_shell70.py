"""Install tested guest repair as temporary shell, with full backup/readback."""
from pathlib import Path
import ctypes,struct,json,hashlib,shutil
root=Path(__file__).resolve().parent;vm=root/'vm70/Me - 386 - boot diagnosis';r=root/'reports/install-386-v2/boot-failure';out=r/'registration-shell-repair70'
k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=ctypes.c_void_p;k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)];k.CloseHandle.argtypes=[ctypes.c_void_p]
h=k.OpenProcess(0x1000,False,int((vm/'pid.txt').read_text()))
if h:
 code=ctypes.c_ulong();assert k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h);assert code.value!=259,'Stop Me first'
disk=vm/'disk.img';backup=vm/'disk-before-registration-search-path-fix.img';assert not backup.exists();shutil.copy2(disk,backup)
with disk.open('r+b')as f:
 m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0];unit=bps*spc
 rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;f.seek((start+res)*bps);fat=f.read(spf*bps)
 def offsets(c):
  ret=[];seen=set()
  while 2<=c<65520:
   assert c not in seen;seen.add(c);ret.append((dsec+(c-2)*spc)*bps);c=struct.unpack_from('<H',fat,c*2)[0]
  return ret
 def find(path):
  positions=[(rsec*bps,nr*32)]
  for name in path:
   found=None
   for pos,length in positions:
    f.seek(pos);data=f.read(length)
    for at in range(0,len(data),32):
     e=data[at:at+32]
     if not e[0]:break
     if e[0]==229 or e[11]==15:continue
     n=e[:8].decode('cp437').strip();x=e[8:11].decode('cp437').strip()
     if n+('.'+x if x else '')==name:found=e;entrypos=pos+at;break
    if found:break
   assert found,name;positions=[(p,unit)for p in offsets(struct.unpack_from('<H',found,26)[0])]
  content=b''
  for pos,length in positions:f.seek(pos);content+=f.read(length)
  return entrypos,struct.unpack_from('<I',found,28)[0],positions,content
 ep,size,positions,actual=find(['REGFIX.EXE']);old=actual[:size]
 assert hashlib.sha256(old).hexdigest()=='af426da7bdaf2358a6af1acb1c4a1508bbab35a3f2dd0c80df22826cdb10bec6'
 new=(out/'REGFIX.EXE').read_bytes();assert len(new)==size
 records=[];changes=[(['REGFIX.EXE'],ep,size,positions,actual,new)]
 ep,size,positions,actual=find(['WINDOWS','SYSTEM.INI']);old=actual[:size]
 assert old.lower().count(b'shell=explorer.exe')==1
 at=old.lower().index(b'shell=explorer.exe');new=old[:at]+b'shell=C:'+bytes([92])+b'REGFIX.EXE'+old[at+len(b'shell=Explorer.exe'):]
 assert len(new)<=len(actual);(out/'SYSTEM-before.INI').write_bytes(old);(out/'SYSTEM-repair.INI').write_bytes(new)
 changes.append((['WINDOWS','SYSTEM.INI'],ep,size,positions,actual,new))
 for path,ep,size,positions,actual,new in changes:
  payload=new+actual[len(new):];cursor=0
  for pos,length in positions:f.seek(pos);f.write(payload[cursor:cursor+length]);cursor+=length
  f.seek(ep+28);f.write(struct.pack('<I',len(new)));f.flush();readback=b''
  for pos,length in positions:f.seek(pos);readback+=f.read(length)
  assert readback==payload;f.seek(ep+28);assert struct.unpack('<I',f.read(4))[0]==len(new)
  records.append({'path':'/'.join(path),'size':len(new),'sha256':hashlib.sha256(new).hexdigest(),'readback_verified':True})
(out/'shell-installed.json').write_text(json.dumps({'backup':str(backup),'files':records,'fat_unchanged':True},indent=2));print(json.dumps(records,indent=2))
