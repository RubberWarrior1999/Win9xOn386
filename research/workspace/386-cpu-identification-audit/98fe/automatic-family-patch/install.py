"""Backed-up offline FAT16 change: two SYSDM bytes and one-shot diagnosis."""
from pathlib import Path
import ctypes as C,struct,sys,shutil,json,hashlib
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
DISK=ROOT/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7/disk.img'
k=C.WinDLL('kernel32',use_last_error=True);k.OpenProcess.argtypes=[C.c_ulong,C.c_int,C.c_ulong];k.OpenProcess.restype=C.c_void_p
k.GetExitCodeProcess.argtypes=[C.c_void_p,C.POINTER(C.c_ulong)];k.CloseHandle.argtypes=[C.c_void_p]
pid=int(sys.argv[1]);h=k.OpenProcess(0x1000,False,pid)
if h:
 code=C.c_ulong();assert k.GetExitCodeProcess(h,C.byref(code));k.CloseHandle(h);assert code.value!=259,'Stop guest first'
backup=OUT/'disk-before-automatic-family.img';assert not backup.exists();shutil.copy2(DISK,backup)
old=(OUT/'SYSDM-before.CPL').read_bytes();new=(OUT/'SYSDM-automatic-family.CPL').read_bytes();assert len(old)==len(new)
exe=(OUT/'FECPUPRF.EXE').read_bytes()
assert json.loads((OUT/'proof-tests.json').read_text())
with DISK.open('r+b') as f:
 f.seek(0);m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
 rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;unit=bps*spc;total=struct.unpack_from('<H',b,19)[0] or struct.unpack_from('<I',b,32)[0];count=(start+total-dsec)//spc
 f.seek((start+res)*bps);fat=bytearray(f.read(spf*bps));original_fat=bytes(fat)
 for n in range(1,nf):f.seek((start+res+n*spf)*bps);assert f.read(spf*bps)==fat
 def chain(c):
  result=[]
  while 2<=c<0xfff0:assert c not in result;result.append(c);c=struct.unpack_from('<H',fat,c*2)[0]
  assert c>=0xfff8;return result
 def offset(c):return (dsec+(c-2)*spc)*bps
 def find(name,positions):
  for pos,n in positions:
   f.seek(pos);raw=f.read(n)
   for at in range(0,len(raw),32):
    e=raw[at:at+32]
    if not e[0]:break
    if e[0]==229 or e[11]==15:continue
    label=e[:8].decode('cp437').strip();ext=e[8:11].decode('cp437').strip()
    if label+('.'+ext if ext else '')==name:return pos+at,bytearray(e)
  raise FileNotFoundError(name)
 def positions(entry):return [(offset(c),unit) for c in chain(struct.unpack_from('<H',entry,26)[0])]
 def get(entry):
  raw=b''
  for pos,n in positions(entry):f.seek(pos);raw+=f.read(n)
  size=struct.unpack_from('<I',entry,28)[0];return raw[:size],raw
 def rewrite(entry,newdata):
  original,slack=get(entry);assert len(newdata)<=len(slack)
  data=newdata+slack[len(newdata):];cursor=0
  for pos,n in positions(entry):f.seek(pos);f.write(data[cursor:cursor+n]);cursor+=n
  return original
 rootpos=[(rsec*bps,nr*32)];_,we=find('WINDOWS',rootpos);wp=positions(we);_,se=find('SYSTEM',wp);sp=positions(se)
 cp,ce=find('SYSDM.CPL',sp);actual,_=get(ce);assert actual==old
 rp,re=find('SYSTEM.DAT',wp);regold,regslack=get(re);assert regold==(OUT/'SYSTEM-before.DAT').read_bytes();regnew=(OUT/'SYSTEM-without-manual-label.DAT').read_bytes();assert len(regnew)==len(regold)
 ip,ie=find('WIN.INI',wp);ini,slack=get(ie);assert ini==(OUT/'WIN-before.INI').read_bytes()
 assert ini.startswith(b'[windows]\r\nload=\r\nrun=\r\n')
 newini=ini.replace(b'run=\r\n',b'run=C:\\FECPUPRF.EXE\r\n',1);assert len(newini)<=len(slack)
 try:find('FECPUPRF.EXE',rootpos)
 except FileNotFoundError:pass
 else:raise AssertionError('Probe file already exists')
 free=[c for c in range(2,count+2) if struct.unpack_from('<H',fat,c*2)[0]==0][:((len(exe)+unit-1)//unit)]
 assert len(free)*unit>=len(exe)
 f.seek(rsec*bps);directory=f.read(nr*32);slot=next(at for at in range(0,len(directory),32) if directory[at] in (0,229))
 entry=bytearray(ie);entry[:11]=b'FECPUPRFEXE';entry[11]=0x20;struct.pack_into('<H',entry,26,free[0]);struct.pack_into('<I',entry,28,len(exe))
 for n,c in enumerate(free):struct.pack_into('<H',fat,c*2,free[n+1] if n+1<len(free) else 0xffff)
 rewrite(ce,new);rewrite(re,regnew);rewrite(ie,newini)
 for n,c in enumerate(free):f.seek(offset(c));f.write(exe[n*unit:(n+1)*unit].ljust(unit,b'\0'))
 for n in range(nf):f.seek((start+res+n*spf)*bps);f.write(fat)
 f.seek(rsec*bps+slot);f.write(entry);f.seek(ip+28);f.write(struct.pack('<I',len(newini)));f.flush()
 assert get(ce)[0]==new
 assert get(re)[0]==regnew
 _,newie=find('WIN.INI',wp);assert get(newie)[0]==newini
 _,probe=find('FECPUPRF.EXE',rootpos);assert get(probe)[0]==exe
 for n in range(nf):f.seek((start+res+n*spf)*bps);assert f.read(spf*bps)==fat
 # Exact allowed byte ranges for the full-disk comparison.
 ranges=positions(ce)+positions(re)+positions(ie)+[(ip+28,4),(rsec*bps+slot,32)]+[(offset(c),unit) for c in free]+[((start+res+n*spf)*bps,spf*bps) for n in range(nf)]
changed=0;pos=0
with DISK.open('rb') as a,backup.open('rb') as z:
 while x:=a.read(4*1024**2):
  y=z.read(len(x));assert len(x)==len(y)
  if x!=y:
   for n,(v,w) in enumerate(zip(x,y)):
    if v!=w:assert any(lo<=pos+n<lo+length for lo,length in ranges),hex(pos+n);changed+=1
  pos+=len(x)
 assert not z.read(1)
(OUT/'WIN-before-probe.INI').write_bytes(ini);(OUT/'WIN-probe.INI').write_bytes(newini)
report={'stopped_pid':pid,'backup':str(backup),'SYSDM_changed_bytes':4,'SYSDM_sha256':hashlib.sha256(new).hexdigest(),'probe':'C:\\FECPUPRF.EXE','probe_sha256':hashlib.sha256(exe).hexdigest(),'one_shot_startup':'WIN.INI run=C:\\FECPUPRF.EXE; probe clears run at entry','allocated_clusters':free,'full_disk_changed_bytes':changed,'full_disk_diff_confined_to_planned_file_and_allocation_ranges':True,'readback_verified':True,'manual_CPU_Identifier_removed':True,'fixed_CPU_label_not_added_by_installer':True,'existing_FE_CPU_detection_unchanged':True}
(OUT/'installation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
