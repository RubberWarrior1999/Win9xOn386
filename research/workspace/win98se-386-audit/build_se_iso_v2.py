"""Recover Setup's missing-member error: original CAB chain plus loose SYSDM.

v1's libmspack checks passed but real 98 SE Setup did not locate its added
member. v2 restores the original CABs and exposes the patched binary directly
in WIN98. Actual Setup recovery is a separate verification, not assumed here.
"""
from pathlib import Path
import json,sys,hashlib,io,struct
R=Path(__file__).resolve().parent;H=R.parent;O=R/'cpu-detection';sys.path.insert(0,str(H/'xp486-cpuid/tools/python'))
import pycdlib
src=H/'Windows 98 Second Edition.iso';dst=H/'Windows 98 SE - 386 automatic CPU detection v2.iso'
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
assert sha(src)==json.loads((R/'iso-manifest.json').read_text())['sha256'];assert not dst.exists(),'Preserve an existing result'
c=pycdlib.PyCdlib();c.open(str(src));hadj=c.has_joliet();hadboot=bool(c.eltorito_boot_catalog)
# The hidden floppy has no directory record. PyCdlib inferred only the
# catalog's initial load count (512 bytes), not the full emulated 1.44 MiB.
# Retain its actual BPB-defined length before rebuilding the ISO layout.
boot=c.eltorito_boot_catalog.initial_entry;assert boot.boot_media_type==2 and boot.sector_count==1
with src.open('rb') as f:
 f.seek(boot.load_rba*2048);bpb=f.read(512)
assert struct.unpack_from('<H',bpb,11)[0]==512 and struct.unpack_from('<H',bpb,19)[0]==2880
assert boot.inode.linked_records==[(boot,False)],'The boot image must have only its hidden El Torito entry, not a filesystem file'
boot.inode.data_length=1440*1024
gate=io.BytesIO((O/'patched/W98SETUP.BIN').read_bytes())
c.rm_file(iso_path='/WIN98/W98SETUP.BIN')
c.add_fp(gate,len(gate.getvalue()),iso_path='/WIN98/W98SETUP.BIN',joliet_path='/win98/w98setup.bin')
c.add_file(str(O/'patched/SYSDM.CPL'),iso_path='/WIN98/SYSDM.CPL',joliet_path='/win98/SYSDM.CPL')
c.write(str(dst));c.close()
a=pycdlib.PyCdlib();a.open(str(src));z=pycdlib.PyCdlib();z.open(str(dst));assert z.has_joliet()==hadj and bool(z.eltorito_boot_catalog)==hadboot
trees=[]
with src.open('rb') as af,dst.open('rb') as zf:
 for namespace in ['iso_path','joliet_path']:
  def tree(cd):return {p:(sorted(ds),sorted(fs)) for p,ds,fs in cd.walk(**{namespace:'/'})}
  before=tree(a);after=tree(z);assert before.keys()==after.keys()
  count=0
  for path,(dirs,files) in before.items():
   nd,nf=after[path];assert nd==dirs
   expected=sorted(files+['SYSDM.CPL']) if path.lower()=='/win98' else files
   assert nf==expected,(namespace,path,nf,expected)
   for name in files:
    p=path.rstrip('/')+'/'+name;r1=a.get_record(**{namespace:p});r2=z.get_record(**{namespace:p});af.seek(r1.extent_location()*2048);zf.seek(r2.extent_location()*2048);raw=af.read(r1.data_length);out=zf.read(r2.data_length)
    assert out==((O/'patched/W98SETUP.BIN').read_bytes() if p.lower()=='/win98/w98setup.bin' else raw),p;count+=1
  p='/WIN98/SYSDM.CPL' if namespace=='iso_path' else '/win98/SYSDM.CPL';rec=z.get_record(**{namespace:p});zf.seek(rec.extent_location()*2048);assert zf.read(rec.data_length)==(O/'patched/SYSDM.CPL').read_bytes()
  trees.append({'namespace':namespace,'directories':len(before),'old_files_compared':count,'new_files':1,'original_CABs_byte_identical':True,'only_modified_old_payload':'WIN98/W98SETUP.BIN','added_loose_file':'WIN98/SYSDM.CPL'})
# Compare the boot image bytes and boot catalog parameters independently of extent relocation.
ab=a.eltorito_boot_catalog.initial_entry;zb=z.eltorito_boot_catalog.initial_entry
assert (ab.boot_indicator,ab.boot_media_type,ab.load_segment,ab.system_type,ab.sector_count)==(zb.boot_indicator,zb.boot_media_type,zb.load_segment,zb.system_type,zb.sector_count)
with src.open('rb') as af,dst.open('rb') as zf:
 af.seek(ab.load_rba*2048);zf.seek(zb.load_rba*2048);assert af.read(1440*1024)==zf.read(1440*1024)
a.close();z.close()
report={'revision':2,'source_iso':str(src),'source_sha256':sha(src),'output_iso':str(dst),'output_sha256':sha(dst),'source_bytes':src.stat().st_size,'output_bytes':dst.stat().st_size,'strategy':'Original CABs plus loose patched WIN98/SYSDM.CPL; same setup mask patch.','binary_patch_unchanged':True,'modified_original_instructions':3,'changed_binary_bytes':5,'trees':trees,'El_Torito_boot_image_and_parameters_identical':True,'original_source_and_v1_preserved':True,'v1_real_Setup_result':'Missing sysdm.cpl at copy 79%; libmspack extraction passed but did not establish Setup compatibility.','real_Setup_recovery_verified':False,'new_full_installation_tested':False}
(O/'iso-build-v2.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
