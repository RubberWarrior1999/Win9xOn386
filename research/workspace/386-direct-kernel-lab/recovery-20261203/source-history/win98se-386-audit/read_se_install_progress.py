"""Read-only, best-effort active-disk inspection; no disk/registry changes.

Two FAT copies must match. An in-progress file is not a verified final copy.
No log contents or product IDs/keys are printed or recorded.
"""
from pathlib import Path
import sys,json,hashlib,datetime
R=Path(__file__).resolve().parent;H=R.parent;O=R/'reports/se-automatic-v1'
sys.path.insert(0,str(H/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
D=R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img';rows=[]
for path in [('WINDOWS','SYSTEM','SYSDM.CPL'),('WINDOWS','SYSTEM','KERNEL32.DLL'),('WINDOWS','SYSTEM','VMM32.VXD'),('WINDOWS','SETUPLOG.TXT'),('SETUPLOG.TXT',),('IO.SYS',)]:
 row={'guest_path':'\\'.join(path)}
 try:
  with D.open('rb') as f:b,_,_=locate(f,path)
  row.update({'present':True,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
  if path[-1]=='SYSDM.CPL':row['matches_patched_source']=b==(R/'cpu-detection/patched/SYSDM.CPL').read_bytes()
  if path[-1]=='SETUPLOG.TXT':row['log_line_count']=len(b.splitlines())
 except AssertionError:row.update({'present_or_consistent_snapshot':False})
 rows.append(row)
report={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Read-only active-disk snapshot; transient missing/incomplete files do not indicate a fault. No guest log text or product identifiers are retained.','files':rows}
(O/'active-disk-snapshot.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
