"""Watch the actual installed Me files, rather than guessing FE offsets/hashes."""
from common import *
import sys
sys.path.insert(0,str(B/'source'));from vm_support import fat_class;from display_watchpoints import exports,v
f=fat_class()(O/'windows/me-trace-4/disk.img');modules={}
try:
 for name in ['CIRRUS.DRV','VGA.DRV']:
  b=f.read('WINDOWS/SYSTEM/'+name);assert b;path=O/'modules/me'/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b);modules[name]=path
finally:f.close()
watch=[]
for name,ordinals in [('CIRRUS.DRV',None),('VGA.DRV',[1,3,5])]:
 path=modules[name];entries=exports(path)
 for ordinal,(seg,off) in (list(entries.items())[:10] if ordinals is None else [(o,entries[o]) for o in ordinals]):watch.append({'module':name.lower(),'path':str(path),'segment':seg,'offset':off,'export_ordinal':ordinal})
dib=C/'constructor-candidates/me/DIBENG.DLL'
for seg,off in [(1,0x9c3),(3,0x2194),(3,0x21a7)]:watch.append({'module':'dibeng.dll','path':str(dib),'segment':seg,'offset':off})
assert len(watch)<=16
for index,t in enumerate(watch):
 b,fix=v.ne_segment(t['path'],t['segment']);at=t['offset'];mask=sum(255<<(8*j) for j in range(4) if at+j not in fix);prefix=int.from_bytes(b[at:at+4],'little')&mask
 if 'export_ordinal' in t and b[at:at+3] in [bytes.fromhex('8cd890'),bytes.fromhex('1e5890')]:mask&=0xff000000;prefix&=mask
 t.update(id=index,mask=mask,prefix=prefix,sha256=sha(t['path']))
write('Me-actual-module-watches.json',{'source_disk':'windows/me-trace-4/disk.img,closed','targets':watch,'actual_installed_files_not_assumed_stock_identity':True});print('Prepared16watches fromactualMe modules.',flush=True)
