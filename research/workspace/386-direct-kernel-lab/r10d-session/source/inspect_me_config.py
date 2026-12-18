"""Read-only live CREG hierarchy and private driver configuration evidence."""
import sys,json,struct,hashlib,gzip,importlib.util
from pathlib import Path
from resources import P,O,sample
sys.path.insert(0,str(P/'r10b-sign-hybrid-audit/source'))
from vm_support import fat_class
tag=sys.argv[1];assert tag in ['me-A4','me-A5']
case=O/'windows'/tag;target=case/'configuration-audit';target.mkdir(exist_ok=True)
f=fat_class()(case/'disk.img')
files={}
try:
 for name in ['WINDOWS/SYSTEM.DAT','WINDOWS/SYSTEM.INI','WINDOWS/WIN.INI','WINDOWS/SETUPAPI.LOG','R10DREG.LOG','R10DCIR.INF']:
  try:
   data=f.read(name);files[name]=data
   if name.endswith('.DAT'):
    compressed=gzip.compress(data,mtime=0);assert gzip.decompress(compressed)==data;(target/'SYSTEM.DAT.gz').write_bytes(compressed)
   else:(target/Path(name).name).write_bytes(data)
  except Exception as e:files[name]=str(e)
finally:f.close()
parser=P/'recovery-20261203/source-history/winme-386-audit/read_creg70.py'
spec=importlib.util.spec_from_file_location('readonly_creg',parser);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Bytes:
 def read_bytes(self):return files['WINDOWS/SYSTEM.DAT']
rows=m.parse(Bytes());selected=[]
for key,values in rows:
 low=key.lower()
 if any(x in low for x in ['services\\class\\display','enum\\root\\*pnp09','config\\0001\\display']):
  selected.append({'key':key,'values':[{'name':name,'type':kind,'value':data.rstrip(b'\0').decode('cp1252',errors='replace') if kind in [1,2] else data.hex()} for name,kind,data in values]})
result={'case':tag,'live_keys_validated':len(rows),'records':selected,'sources':{name:{'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()} for name,data in files.items() if isinstance(data,bytes)},'read_only':True}
if isinstance(files.get('R10DREG.LOG'),bytes):result['registry_guest_log_dwords']=list(struct.unpack('<8I',files['R10DREG.LOG']))
(target/'live-display-registry.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2));sample('read-only-Me-config-'+tag,True)
