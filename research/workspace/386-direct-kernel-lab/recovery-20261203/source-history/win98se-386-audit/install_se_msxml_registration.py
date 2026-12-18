"""Schedule the XML/Java registration repair on a stopped SE disk.

Keeps Explorer as shell. Requires empty WIN.INI [windows] run, exact probe,
exclusive disk access and a full pre-change disk backup. The helper clears
its own startup value only after successful MSXML/MSJAVA registration and
verification of seven XMLDSO4/DAJAVA/IEJAVA namespaces. Package callback is void;
the helper checks the resulting registry Path values rather than its EAX.
"""
from pathlib import Path
import sys,struct,ctypes,os,msvcrt,shutil,hashlib,json,re,datetime
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error';V=R/'vm70/Windows 98 SE - 386 - automatic detection';D=V/'disk.img'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
from fat_image import FATImage
assert sys.argv[1:]==['--apply'],'Explicit --apply required; close and flush SE first. A full checkpoint is retained before interrupted Setup recovery.'
exe=(O/'xml-java-repair/REGFIX.EXE').read_bytes();assert hashlib.sha256(exe).hexdigest()=='ccc37acb4b525e3619cf00bdafcd658ffff4aaf3ad0a1b194ca30983c9452bd5'
k=ctypes.WinDLL('kernel32',use_last_error=True);k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p
h=k.CreateFileW(str(D),0xc0000000,0,None,3,0x80,None)
if h==ctypes.c_void_p(-1).value:raise OSError(ctypes.get_last_error(),'Close the original SE emulator; exclusive disk access failed')
with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'r+b',buffering=0) as f:
 old,positions,allocated=locate(f,('WINDOWS','WIN.INI'))
 lines=old.decode('cp1252').splitlines(keepends=True);section='';matches=[]
 for at,line in enumerate(lines):
  clean=line.strip()
  if clean.startswith('[') and clean.endswith(']'):section=clean[1:-1].lower()
  if section=='windows' and clean.lower().startswith('run='):matches.append(at)
 assert len(matches)==1 and lines[matches[0]].strip().lower()=='run=','Existing startup is not blank; refusing to overwrite it'
 lines[matches[0]]='run=C:\\REGFIX.EXE\r\n';new=''.join(lines).encode('cp1252');assert len(new)<=len(allocated)
 parent_positions=locate(f,('WINDOWS',))[1];entry_position=None
 for physical,n in parent_positions:
  f.seek(physical);directory=f.read(n)
  for at in range(0,n,32):
   if directory[at:at+11]==b'WIN     INI':assert entry_position is None;entry_position=physical+at
 assert entry_position is not None
 f.seek(0);disk=f.read();start=struct.unpack_from('<I',disk,454)[0]*512;fat=FATImage(disk[start:])
 assert 'REGFIX.EXE' not in dict(fat.files()),'Unexpected existing probe; refusing overwrite'
 backup=V/'disk-before-msxml-java-repair.img';assert not backup.exists(),'Backup exists; refusing another overwrite'
 backup.write_bytes(disk);assert hashlib.sha256(backup.read_bytes()).digest()==hashlib.sha256(disk).digest()
 fat.write('REGFIX.EXE',exe);cursor=0
 for physical,n in positions:
  count=min(n,len(new)-cursor)
  if count>0:fat.d[physical-start:physical-start+count]=new[cursor:cursor+count]
  cursor+=count
 struct.pack_into('<I',fat.d,entry_position-start+28,len(new))
 f.seek(start);f.write(fat.d);f.flush();os.fsync(f.fileno())
 assert locate(f,('REGFIX.EXE',))[0]==exe and locate(f,('WINDOWS','WIN.INI'))[0]==new
 (O/'xml-java-repair/original-WIN-before.INI').write_bytes(old)
report={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Original SE XML and Java registration repair; Explorer shell retained','startup':'WIN.INI windows/run=C:\\REGFIX.EXE','complete_disk_backup':str(backup),'probe_sha256':hashlib.sha256(exe).hexdigest(),'readback_verified':True,'original_guest_registration_result_pending':True,'package_commands':[r'C:\WINDOWS\Java\classes\xmldso4.cab,0,0,0,0,4,26',r'C:\WINDOWS\SYSTEM\dajava.cab,0,4,10,0610,0,14',r'C:\WINDOWS\SYSTEM\iejava.cab,0,0,0,0,0,10'],'namespace_Path_checks':7}
(O/'xml-java-repair/original-installation-scheduled.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
