"""Read only the structured, non-personal result records from the trial disk."""
from pathlib import Path
import sys,struct,json,hashlib,datetime
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
try:
 with (O/'trial-vm/disk.img').open('rb') as f:b,_,_=locate(f,('REGFIX.BIN',))
 rows=[]
 for at in range(0,len(b)-71,72):
  name=b[at:at+64].split(b'\0')[0].decode('ascii');stage,result=struct.unpack_from('<II',b,at+64)
  assert name in [r'C:\WINDOWS\SYSTEM\MSXML.DLL','COMPLETE']
  rows.append({'target':name,'stage':stage,'result':hex(result)})
 report={'records':rows,'MSXML_registered_S_OK':any(x['stage']==3 and x['result']=='0x0' for x in rows),'completed_successfully':any(x['stage']==9 and x['result']=='0x0' for x in rows)}
 (O/'registration-probe/guest-results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
except AssertionError as e:
 report={'records':[],'MSXML_registered_S_OK':False,'completed_successfully':False,'pending_reason':'No complete/consistent structured probe log: '+str(e)}
 (O/'registration-probe/guest-results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
