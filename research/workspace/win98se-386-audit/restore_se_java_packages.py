"""Restore missing original Java CABs on an exclusively opened, stopped disk."""
from pathlib import Path
import sys,json,struct,hashlib,ctypes,os,msvcrt,datetime
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error/xml-java-repair'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/iso-update'))
from fat_file import locate
from fat_image import FATImage
from microsoft_fdi import extract
assert sys.argv[1:]==['--apply'],'Stop SE, then explicitly pass --apply'
source=json.loads((O/'package-file-check.json').read_text())['distribution_members']
assert len(source)==3
out=O/'original-java-packages';files={};extractions=[]
for item in source:
 result=extract(Path(item['cab']),out,[item['name']]);assert result['Microsoft_FDICopy_success']
 b=(out/item['name']).read_bytes();assert len(b)==item['bytes'] and b[:4]==b'MSCF'
 files[item['name'].upper()]=b;extractions.append(result)
assert set(files)=={'XMLDSO4.CAB','DAJAVA.CAB','IEJAVA.CAB'}
assert hashlib.sha256(files['IEJAVA.CAB']).hexdigest()==json.loads((O.parent/'iejava/package-inspection.json').read_text())['cab_sha256']
paths={n:(('WINDOWS','JAVA','CLASSES')if n=='XMLDSO4.CAB'else('WINDOWS','SYSTEM'))+(n,)for n in files}
D=R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img'
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p
h=k.CreateFileW(str(D),0xc0000000,0,None,3,0x80,None)
if h==ctypes.c_void_p(-1).value:raise OSError(ctypes.get_last_error(),'SE must be closed; exclusive disk access failed')
with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'r+b',buffering=0)as f:
 assert hashlib.sha256(locate(f,('REGFIX.EXE',))[0]).hexdigest()=='ccc37acb4b525e3619cf00bdafcd658ffff4aaf3ad0a1b194ca30983c9452bd5'
 before={n:locate(f,('WINDOWS','SYSTEM',n))[0]for n in ['MSXML.DLL','MSJAVA.DLL','SYSDM.CPL']}
 directories={};missing=[]
 for name,path in paths.items():
  try:current=locate(f,path)[0]
  except AssertionError:missing.append(name)
  else:assert current==files[name],'Existing package differs; refuse overwrite'
  directories[name]=locate(f,path[:-1])[1]
 assert missing,'All packages already present; no modification needed'
 f.seek(0);disk=f.read();start=struct.unpack_from('<I',disk,454)[0]*512
 fat=FATImage(disk[start:]);assert fat.bits==16
 # FATImage.write operates on one directory extent. Keep its original data
 # and FAT geometry; select a real extent of the already existing folder.
 for name in missing:
  selected=None
  for physical,size in directories[name]:
   assert physical>=start and physical+size<=len(disk)
   offset=physical-start
   if any(fat.d[p]in[0,229]for p in range(offset,offset+size,32)):
    selected=(offset,size);break
  assert selected,'No free directory entry; refuse directory expansion'
  fat.root,fat.root_size=selected
  fat.write(name,files[name])
 # Validate the entire prospective disk before writing, including both FATs,
 # the three exact files and unchanged runtime corrections.
 import io
 candidate=disk[:start]+bytes(fat.d)
 with io.BytesIO(candidate)as check:
  for name,path in paths.items():assert locate(check,path)[0]==files[name]
  for name,b in before.items():assert locate(check,('WINDOWS','SYSTEM',name))[0]==b
 backup=D.with_name('disk-before-java-package-restore.img');assert not backup.exists(),'Backup already exists; refuse overwrite'
 backup.write_bytes(disk);assert hashlib.sha256(backup.read_bytes()).digest()==hashlib.sha256(disk).digest()
 f.seek(start);f.write(fat.d);f.flush();os.fsync(f.fileno())
 for name,path in paths.items():assert locate(f,path)[0]==files[name]
 for name,b in before.items():assert locate(f,('WINDOWS','SYSTEM',name))[0]==b
report={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Restore missing original Java distribution packages; DLLs and startup unchanged','backup':str(backup),'exclusive_access':True,'prospective_image_checks_passed':True,'readback_verified':True,'packages':[{'guest_path':'/'.join(paths[n]),'bytes':len(files[n]),'sha256':hashlib.sha256(files[n]).hexdigest()}for n in missing],'guest_package_installation_verified':False}
(O/'package-restore.json').write_text(json.dumps(report,indent=2));(O/'package-original-extraction.json').write_text(json.dumps(extractions,indent=2));print(json.dumps(report,indent=2))
