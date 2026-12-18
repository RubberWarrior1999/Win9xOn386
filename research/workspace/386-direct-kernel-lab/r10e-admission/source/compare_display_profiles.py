"""Compare live CREG hierarchy and primary display profile without changing it."""
from common import *
import sys,types
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
path=P/'recovery-20261203/source-history/winme-386-audit/read_creg70.py';m=types.ModuleType('creg_compare');exec(compile(path.read_text(),str(path),'exec'),m.__dict__)
class BytesPath:
 def __init__(self,b):self.b=b
 def read_bytes(self):return self.b
out={}
for tag in ['fe-cursor-2','me-graphics-4']:
 f=fat_class()(O/'windows'/tag/'disk.img')
 try:b=f.read('WINDOWS/SYSTEM.DAT')
 finally:f.close()
 rows=[]
 for key,values in m.parse(BytesPath(b)):
  k=key.lower();is_adapter=k.startswith('\\enum\\') and any((n.lower()=='class' and v.lower().rstrip(b'\0')==b'display') or (n.lower()=='driver' and v.lower().startswith(b'display\\')) for n,t,v in values)
  if '\\config\\0001\\display' not in k and not is_adapter:continue
  rows.append({'key':key,'values':[{'name':n,'kind':t,'value':v.rstrip(b'\0').decode('cp1252',errors='replace') if t in [1,2] else v.hex()} for n,t,v in values]})
 out[tag]={'SYSTEM_DAT_sha256':hashlib.sha256(b).hexdigest(),'rows':rows}
write('Me-FE-display-profile-comparison.json',out);print(json.dumps(out,indent=2),flush=True)
