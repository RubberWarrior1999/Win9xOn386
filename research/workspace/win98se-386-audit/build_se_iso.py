"""Append native-validated CAB replacements; retain boot catalog and both trees."""
from pathlib import Path
import struct,hashlib,json,shutil,sys
R=Path(__file__).resolve().parent;O=R/'cpu-detection';H=R.parent
sys.path.insert(0,str(H/'xp486-cpuid/tools/python'));import pycdlib
src=H/'Windows 98 Second Edition.iso';dst=H/'Windows 98 SE - 386 automatic CPU detection.iso'
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
assert len(json.loads((O/'cabinet-verification.json').read_text()))==2
expected=json.loads((R/'iso-manifest.json').read_text())['sha256'];assert sha(src)==expected
assert not dst.exists(),'Preserve existing output'
c=pycdlib.PyCdlib();c.open(str(src));jpaths={}
if c.has_joliet():
 for path,ds,fs in c.walk(joliet_path='/'):
  for name in fs:jpaths[(path.rstrip('/')+'/'+name).lower()]=path.rstrip('/')+'/'+name
def recordoffset(f,r):
 f.seek(r.parent.extent_location()*2048);b=f.read(r.parent.data_length);at=0;found=[]
 while at<len(b):
  size=b[at]
  if not size:at=(at//2048+1)*2048;continue
  if b[at+33:at+33+b[at+32]]==r.file_identifier():found.append(r.parent.extent_location()*2048+at)
  at+=size
 assert len(found)==1;return found[0]
rows=json.loads((O/'cabinet-build.json').read_text());locs=[]
with src.open('rb') as f:
 for row in rows:
  r=c.get_record(iso_path=row['iso_path']);f.seek(r.extent_location()*2048);assert f.read(r.data_length)==Path(row['original_cab']).read_bytes()
  positions=[recordoffset(f,r)];jp=jpaths.get(row['iso_path'].lower())
  if jp:positions.append(recordoffset(f,c.get_record(joliet_path=jp)))
  locs.append((row,positions,jp))
 gate=c.get_record(iso_path='/WIN98/W98SETUP.BIN');f.seek(gate.extent_location()*2048);assert f.read(gate.data_length)==(R/'original/WIN98/W98SETUP.BIN').read_bytes()
 gatepos=gate.extent_location()*2048+0x2e6e
hadboot=bool(c.eltorito_boot_catalog);hadjoliet=c.has_joliet();c.close();shutil.copyfile(src,dst);allowed=[(gatepos,1)];updates=[]
with dst.open('r+b') as f:
 f.seek(gatepos);f.write(b'\x02')
 for row,positions,jp in locs:
  f.seek(0,2);extent=f.tell()//2048;payload=Path(row['patched_cab']).read_bytes();f.write(payload);f.write(bytes(-len(payload)%2048))
  for p in positions:
   f.seek(p+2);f.write(struct.pack('<I',extent)+struct.pack('>I',extent));f.seek(p+10);f.write(struct.pack('<I',len(payload))+struct.pack('>I',len(payload)));allowed.append((p+2,16))
  updates.append({'path':row['iso_path'],'joliet':jp,'new_extent':extent,'new_bytes':len(payload),'directory_records':positions})
 f.seek(0,2);sectors=f.tell()//2048
 for n in range(16,64):
  f.seek(n*2048);b=f.read(2048);assert b[1:6]==b'CD001'
  if b[0]==255:break
  if b[0] in [1,2]:f.seek(n*2048+80);f.write(struct.pack('<I',sectors)+struct.pack('>I',sectors));allowed.append((n*2048+80,8))
changes=0;at=0
with src.open('rb') as a,dst.open('rb') as z:
 while b:=a.read(4*1024**2):
  new=z.read(len(b))
  if b!=new:
   for i,(x,y) in enumerate(zip(b,new)):
    if x!=y:assert any(lo<=at+i<lo+size for lo,size in allowed),hex(at+i);changes+=1
  at+=len(b)
# Compare every file/directory and every file payload in ISO9660 and Joliet.
before=pycdlib.PyCdlib();before.open(str(src));after=pycdlib.PyCdlib();after.open(str(dst));assert after.has_joliet()==hadjoliet and bool(after.eltorito_boot_catalog)==hadboot
trees=[]
with src.open('rb') as a,dst.open('rb') as z:
 for namespace in ['iso_path']+(['joliet_path'] if hadjoliet else []):
  def tree(cd):return {p:(sorted(ds),sorted(fs)) for p,ds,fs in cd.walk(**{namespace:'/'})}
  old=tree(before);assert tree(after)==old;count=0
  for parent,(_,files) in old.items():
   for name in files:
    p=parent.rstrip('/')+'/'+name;r1=before.get_record(**{namespace:p});r2=after.get_record(**{namespace:p});a.seek(r1.extent_location()*2048);z.seek(r2.extent_location()*2048);raw=a.read(r1.data_length);out=z.read(r2.data_length)
    low=p.lower()
    if low in ['/win98/win98_25.cab','/win98/win98_26.cab']:assert out==(O/'cabinets'/name.upper()).read_bytes()
    elif low=='/win98/w98setup.bin':assert out==(O/'patched/W98SETUP.BIN').read_bytes()
    else:assert raw==out,p
    count+=1
  trees.append({'namespace':namespace,'directories':len(old),'files':count,'only_changed_files':['WIN98/W98SETUP.BIN','WIN98/WIN98_25.CAB','WIN98/WIN98_26.CAB']})
before.close();after.close();assert sha(src)==expected
report={'source_iso':str(src),'source_sha256':expected,'output_iso':str(dst),'output_sha256':sha(dst),'source_bytes':src.stat().st_size,'output_bytes':dst.stat().st_size,'original_area_changed_bytes':changes,'allowed_original_area_changes':allowed,'replacement_cabinets':updates,'tree_verification':trees,'source_preserved':True,'El_Torito_preserved':hadboot,'Joliet_preserved':hadjoliet,'new_full_installation_tested':False}
(O/'iso-build.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
