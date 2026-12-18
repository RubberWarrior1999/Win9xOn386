"""Restore interrupted XML Java RunOnceEx task in allocated CREG record slack.
Preserves the still-pending DA Java task and every other live registry key/value.
Writes the diagnostic disk only after process-exit check and full backup.
"""
from pathlib import Path
import struct,json,hashlib,shutil,ctypes
from read_creg70 import parse
root=Path(__file__).resolve().parent;vm=root/'vm70/Me - 386 - boot diagnosis';r=root/'reports/install-386-v2/boot-failure'
k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=ctypes.c_void_p;k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)];k.CloseHandle.argtypes=[ctypes.c_void_p]
h=k.OpenProcess(0x1000,False,int((vm/'pid.txt').read_text()))
if h:
 code=ctypes.c_ulong();assert k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h);assert code.value!=259,'Stop Me before disk mutation'
src=r/'java-stage70/installed/WINDOWS/SYSTEM.DAT';old=src.read_bytes();b=bytearray(old)
key=r'\SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnceEx\910'
tree=parse(src);record=next(x for x in parse(src,True)if x[0]==key);_,values,at,allocation=record
assert len(values)==1 and values[0][0]=='MemphisDA9'and b'dajava.cab'in values[0][2].lower()
xml=("386XMLRetry",1,br'rundll32 C:\WINDOWS\SYSTEM\msjava.dll,JavaPkgMgr_Install C:\WINDOWS\Java\classes\xmldso4.cab,0,0,0,0,4,282')
name=b'910';payload=name
for vn,kind,data in [xml,*values]:
 vn=vn.encode('cp1252');payload+=struct.pack('<IIHH',kind,0xffff,len(vn),len(data))+vn+data
used=20+len(payload);assert used<=allocation,(used,allocation)
struct.pack_into('<IHH',b,at+8,used,len(name),2);b[at+20:at+used]=payload
dest=r/'java-stage70/SYSTEM-restored.DAT';dest.write_bytes(b)
after=parse(dest);expected=[(p,([xml,*v]if p==key else v))for p,v in tree];assert after==expected,'Unexpected live registry changes'
assert len(b)==len(old)
disk=vm/'disk.img'
with disk.open('rb')as f:
 m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);boot=f.read(512)
 bps=struct.unpack_from('<H',boot,11)[0];spc=boot[13];res=struct.unpack_from('<H',boot,14)[0];nf=boot[16];nr=struct.unpack_from('<H',boot,17)[0];spf=struct.unpack_from('<H',boot,22)[0]
 rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;f.seek((start+res)*bps);fat=f.read(spf*bps)
 def offsets(c):
  ret=[];seen=set()
  while 2<=c<65520:
   assert c not in seen;seen.add(c);ret.append((dsec+(c-2)*spc)*bps);c=struct.unpack_from('<H',fat,c*2)[0]
  return ret
 positions=[(rsec*bps,nr*32)]
 for name in ['WINDOWS','SYSTEM.DAT']:
  found=None
  for pos,length in positions:
   f.seek(pos);data=f.read(length)
   for i in range(0,len(data),32):
    e=data[i:i+32]
    if not e[0]:break
    if e[0]==229 or e[11]==15:continue
    nm=e[:8].decode('cp437').strip();ext=e[8:11].decode('cp437').strip()
    if nm+('.'+ext if ext else '')==name:found=e;break
   if found:break
  assert found,name;positions=[(p,bps*spc)for p in offsets(struct.unpack_from('<H',found,26)[0])]
 assert struct.unpack_from('<I',found,28)[0]==len(old)
 actual=b''
 for pos,length in positions:f.seek(pos);actual+=f.read(length)
 assert actual[:len(old)]==old,'Registry changed since read-only extraction'
backup=vm/'disk-before-xml-task-restore.img';assert not backup.exists();shutil.copy2(disk,backup)
patched=bytes(b)+actual[len(b):]
with disk.open('r+b')as f:
 cursor=0
 for pos,length in positions:f.seek(pos);f.write(patched[cursor:cursor+length]);cursor+=length
 f.flush();readback=b''
 for pos,length in positions:f.seek(pos);readback+=f.read(length)
 assert readback==patched
j={'backup':str(backup),'restored_task':xml[0],'command':xml[2].decode(),'preserved_existing_task':values[0][0],'live_keys_verified':len(tree),'all_other_live_keys_values_identical':True,'allocation_bytes':allocation,'used_bytes':used,'readback_verified':True,'sha256':hashlib.sha256(b).hexdigest()}
(r/'java-stage70/xml-task-restoration.json').write_text(json.dumps(j,indent=2));print(json.dumps(j,indent=2))
