"""Read-only display activation audit of the closed private disk."""
from common import *
import sys,types
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
tag=sys.argv[1];assert tag.startswith('me-graphics-')
case=O/'windows'/tag
parserpath=P/'recovery-20261203/source-history/winme-386-audit/read_creg70.py'
m=types.ModuleType('creg_read_only');exec(compile(parserpath.read_text(),str(parserpath),'exec'),m.__dict__)
class BytesPath:
 def __init__(self,data):self.data=data
 def read_bytes(self):return self.data
f=fat_class()(case/'disk.img')
try:
 ini=f.read('WINDOWS/SYSTEM.INI');hive=f.read('WINDOWS/SYSTEM.DAT');files=[]
 for name in ['PNPDRVR.DRV','CIRRUS.DRV','CIRRUS.VXD','VGA.DRV','DIBENG.DLL','GDI.EXE']:
  b=f.read('WINDOWS/SYSTEM/'+name);files.append({'path':name,'present':b is not None,'bytes':len(b) if b else 0,'sha256':hashlib.sha256(b).hexdigest() if b else None})
finally:f.close()
rows=[]
for key,values in m.parse(BytesPath(hive)):
 k=key.lower()
 if not any(x in k for x in ['services\\class\\display','config\\0001\\display','hardware profiles\\0001\\display','enum\\root\\*pnp0905','enum\\root\\*pnp0900']):continue
 rows.append({'key':key,'values':[{'name':n,'kind':t,'value':b.rstrip(b'\0').decode('cp1252',errors='replace') if t in [1,2] else b.hex()} for n,t,b in values]})
lines=ini.decode('cp1252').replace('\r','').splitlines();section='';relevant=[]
for line in lines:
 if line.startswith('['):section=line.lower()
 if section in ['[boot]','[386enh]']:relevant.append(line)
result={'UTC':now(),'INI_sha256':hashlib.sha256(ini).hexdigest(),'SYSTEM_DAT_sha256':hashlib.sha256(hive).hexdigest(),'INI_boot_and_enhanced_sections':relevant,'files':files,'live_registry_keys':rows,'not_deleted_string_matching':True,'reference_parser_sha256':sha(parserpath)}
write(f'windows/{tag}/display-activation-audit.json',result)
print(json.dumps(result,indent=2),flush=True)
