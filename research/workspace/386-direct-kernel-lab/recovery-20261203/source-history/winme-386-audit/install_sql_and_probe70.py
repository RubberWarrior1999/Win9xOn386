from pathlib import Path
import ctypes,struct,json,hashlib,shutil
root=Path(__file__).resolve().parent;vm=root/'vm70/Me - 386 - boot diagnosis';reports=root/'reports/install-386-v2/boot-failure'
k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=ctypes.c_void_p;k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)];k.CloseHandle.argtypes=[ctypes.c_void_p]
h=k.OpenProcess(0x1000,False,int((vm/'pid.txt').read_text()))
if h:
 code=ctypes.c_ulong();assert k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h);assert code.value!=259,'Stop emulator first'
disk=vm/'disk.img';backup=vm/'disk-before-sqloledb-patch.img';assert not backup.exists();shutil.copy2(disk,backup)
files=[(['PROGRA~1','COMMON~1','SYSTEM','OLEDB~1','SQLOLEDB.DLL'],reports/'regsvr32-sqloledb-live/installed/PROGRA~1/COMMON~1/SYSTEM/OLEDB~1/SQLOLEDB.DLL',reports/'runtime-patch/SQLOLEDB-386.DLL'),
       (['REGFIX.EXE'],reports/'regsvr32-sqloledb-live/installed/REGFIX.EXE',reports/'registration-repair70/REGFIX.EXE')]
records=[]
with disk.open('r+b')as f:
 m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
 rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;f.seek((start+res)*bps);fat=f.read(spf*bps)
 def offsets(c):
  ret=[];seen=set()
  while 2<=c<65520:
   assert c not in seen;seen.add(c);ret.append((dsec+(c-2)*spc)*bps);c=struct.unpack_from('<H',fat,c*2)[0]
  return ret
 for path,source,dest in files:
  old=source.read_bytes();new=dest.read_bytes();assert len(old)==len(new)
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
     if n+('.'+x if x else '')==name:found=e;break
    if found:break
   assert found,name;e=found;positions=[(p,bps*spc)for p in offsets(struct.unpack_from('<H',e,26)[0])]
  assert struct.unpack_from('<I',e,28)[0]==len(old)
  actual=b''
  for pos,length in positions:f.seek(pos);actual+=f.read(length)
  assert actual[:len(old)]==old
  patched=new+actual[len(new):];at=0
  for pos,length in positions:f.seek(pos);f.write(patched[at:at+length]);at+=length
  f.flush();readback=b''
  for pos,length in positions:f.seek(pos);readback+=f.read(length)
  assert readback==patched
  records.append({'path':'/'.join(path),'size':len(new),'sha256':hashlib.sha256(new).hexdigest(),'verified_readback':True})
(reports/'runtime-patch/disk-sqloledb-patch.json').write_text(json.dumps({'backup':str(backup),'files':records},indent=2));print(json.dumps(records,indent=2))
