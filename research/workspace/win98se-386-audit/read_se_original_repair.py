"""Read only structured registration records and known startup fields."""
from pathlib import Path
import sys,struct,json,hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
build=json.loads((O/'xml-java-repair/probe-build.json').read_text())
allowed=build['target_dlls']+['JAVA:XMLDSO4','JAVA:DAJAVA','JAVA:IEJAVA','COMPLETE'];rows=[]
with (R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img').open('rb') as f:
 try:
  b=locate(f,('REGFIX.BIN',))[0]
  assert len(b)%72==0
  for at in range(0,len(b),72):
   name=b[at:at+64].split(b'\0')[0].decode('ascii');stage,result=struct.unpack_from('<II',b,at+64)
   assert name in allowed and stage in [0,1,2,3,4,5,9,10,11,12]
   rows.append({'target':name,'stage':stage,'result':hex(result)})
 except AssertionError:rows=[]
 hashes={name:hashlib.sha256(locate(f,('WINDOWS','SYSTEM',name))[0]).hexdigest()for name in ['MSXML.DLL','MSJAVA.DLL','SYSDM.CPL']}
 win=locate(f,('WINDOWS','WIN.INI'))[0].decode('cp1252');section='';run=[]
 for line in win.splitlines():
  clean=line.strip()
  if clean.startswith('[')and clean.endswith(']'):section=clean[1:-1].lower()
  if section=='windows'and clean.lower().startswith('run='):run.append(clean[4:])
report={'records':rows,'registration_S_OK':{t:any(r['target']==t and r['stage']==3 and r['result']=='0x0'for r in rows)for t in build['target_dlls']},'java_namespace_checks_passed':{t:any(r['target']==t and r['stage']==12 and r['result']=='0x0'for r in rows)for t in ['JAVA:XMLDSO4','JAVA:DAJAVA','JAVA:IEJAVA']},'completed_successfully':any(r['stage']==9 and r['target']=='COMPLETE'and r['result']=='0x0'for r in rows),'installed_sha256':hashes,'repair_startup_pending':run==[r'C:\REGFIX.EXE'],'repair_startup_cleared':run==['']}
(O/'xml-java-repair/original-guest-results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
