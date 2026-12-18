"""Append replacement CAB extents, preserving all other existing ISO contents."""
from pathlib import Path
import json,sys,struct,hashlib,shutil
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1]
sys.path.insert(0,str(ROOT/'xp486-cpuid/tools/python'))
import pycdlib
reports=json.loads((OUT/'cabinet-build.json').read_text());assert len(json.loads((OUT/'cabinet-verification.json').read_text()))==3
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def directory_record_offsets(file,parent_extent,length,identifier):
 file.seek(parent_extent*2048);data=file.read(length);at=0;found=[]
 while at<len(data):
  size=data[at]
  if size==0:at=(at//2048+1)*2048;continue
  assert size>=34 and at+size<=len(data)
  n=data[at+32]
  if data[at+33:at+33+n]==identifier:found.append(parent_extent*2048+at)
  at+=size
 assert len(found)==1,(identifier,found)
 return found
results=[]
for system,label,expected,gate,gateoff in [('98fe','Windows 98 FE','4193b15ddd12bea023e26b69bfa5baa35234184955d9b8968efcd3f5333dd56c','/WIN98/W98SETUP.BIN',0x2e77),('me','Windows Me','d81be503ee4340e105498a68e8e3ab06e86c2f6ce3a7c13f87e57585b565de0e','/WIN9X/W9XSETUP.BIN',0x3423)]:
 source=ROOT/(label+' - 386 installer experimental.iso');target=ROOT/(label+' - 386 automatic CPU detection.iso')
 assert not target.exists(),'Preserve an existing ISO result'
 before_hash=sha(source);assert before_hash==expected
 c=pycdlib.PyCdlib();c.open(str(source));entries=[r for r in reports if r['system']==system];locations=[];joliet_paths={}
 if c.has_joliet():
  for path,ds,fs in c.walk(joliet_path='/'):
   for name in fs:
    full=path.rstrip('/')+'/'+name;joliet_paths[full.lower()]=full
 with source.open('rb') as f:
  for item in entries:
   rec=c.get_record(iso_path=item['iso_path']);positions=directory_record_offsets(f,rec.parent.extent_location(),rec.parent.data_length,rec.file_identifier())
   f.seek(rec.extent_location()*2048);assert f.read(rec.data_length)==Path(item['original_cab']).read_bytes()
   joliet=joliet_paths.get(item['iso_path'].lower())
   if c.has_joliet():
    jr=c.get_record(joliet_path=joliet);positions+=directory_record_offsets(f,jr.parent.extent_location(),jr.parent.data_length,jr.file_identifier())
   locations.append((item,positions,joliet))
  gr=c.get_record(iso_path=gate);f.seek(gr.extent_location()*2048+gateoff);assert f.read(1)==b'\x02'
 boot=bool(c.eltorito_boot_catalog);hasjoliet=c.has_joliet()
 c.close();shutil.copyfile(source,target);allowed=[];updates=[]
 with target.open('r+b') as f:
  f.seek(0,2);assert f.tell()%2048==0
  for item,positions,joliet in locations:
   payload=Path(item['patched_cab']).read_bytes();f.seek(0,2);extent=f.tell()//2048
   f.write(payload);f.write(bytes((-len(payload))%2048))
   for p in positions:
    f.seek(p+2);f.write(struct.pack('<I',extent)+struct.pack('>I',extent));f.seek(p+10);f.write(struct.pack('<I',len(payload))+struct.pack('>I',len(payload)));allowed.append((p+2,16))
   updates.append({'iso_path':item['iso_path'],'joliet_path':joliet,'new_extent':extent,'new_size':len(payload),'directory_records_updated':positions,'member':item['member'],'member_sha256':item['patched_member_sha256']})
  f.seek(0,2);total=f.tell()//2048
  for sector in range(16,64):
   f.seek(sector*2048);descriptor=f.read(2048)
   assert descriptor[1:6]==b'CD001'
   if descriptor[0]==255:break
   if descriptor[0] in (1,2):f.seek(sector*2048+80);f.write(struct.pack('<I',total)+struct.pack('>I',total));allowed.append((sector*2048+80,8))
  f.flush()
 changed=0;at=0
 with source.open('rb') as a,target.open('rb') as z:
  while chunk:=a.read(4*1024**2):
   other=z.read(len(chunk));assert len(other)==len(chunk)
   if chunk!=other:
    for n,(x,y) in enumerate(zip(chunk,other)):
     if x!=y:assert any(lo<=at+n<lo+size for lo,size in allowed),hex(at+n);changed+=1
   at+=len(chunk)
 assert sha(source)==before_hash
 new=pycdlib.PyCdlib();new.open(str(target));assert new.has_joliet()==hasjoliet and bool(new.eltorito_boot_catalog)==boot
 for item,_,joliet in locations:
  rec=new.get_record(iso_path=item['iso_path'])
  with target.open('rb') as f:f.seek(rec.extent_location()*2048);assert f.read(rec.data_length)==Path(item['patched_cab']).read_bytes()
  if hasjoliet:assert new.get_record(joliet_path=joliet).extent_location()==rec.extent_location()
 gr=new.get_record(iso_path=gate)
 with target.open('rb') as f:f.seek(gr.extent_location()*2048+gateoff);assert f.read(1)==b'\x02'
 new.close()
 row={'system':system,'source_iso':str(source),'source_sha256':before_hash,'output_iso':str(target),'output_sha256':sha(target),'source_bytes':source.stat().st_size,'output_bytes':target.stat().st_size,'original_area_changed_bytes':changed,'only_directory_extent_size_and_volume_size_fields_changed_in_original_area':True,'replacement_cabinets_appended':updates,'installer_gate_retained':True,'Joliet_preserved':hasjoliet,'El_Torito_boot_catalog_preserved':boot,'original_preserved':True,'new_full_installation_tested':False}
 results.append(row);print(json.dumps(row,indent=2))
(OUT/'iso-build.json').write_text(json.dumps(results,indent=2))
