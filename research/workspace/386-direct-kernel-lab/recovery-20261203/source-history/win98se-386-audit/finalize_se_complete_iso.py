"""Finalize recovery CopyFiles flags; prove tested CAB payloads unchanged.

Run only after stopping the isolated DOS extraction VM. No installed guest
disk is changed. Append-only ISO update retains all earlier CAB extents.
"""
from pathlib import Path
import sys,json,hashlib,struct,ctypes,os,msvcrt
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-media'
sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'));import pycdlib
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
report=json.loads((O/'iso-build-v3.json').read_text());tests=json.loads((O/'DOS-extraction-results.json').read_text())
assert tests['all_thirteen_exact'],'Complete the original DOS extraction test first'
iso=Path(report['output_iso']);assert sha(iso)==report['output_sha256']==tests['ISO_sha256']
c=pycdlib.PyCdlib();c.open(str(iso));infpath='/FIX386/REPAIR.INF';positions=[]
jpaths={}
for parent,_,files in c.walk(joliet_path='/'):
 for name in files:jpaths[(parent.rstrip('/')+'/'+name).upper()]=parent.rstrip('/')+'/'+name
def recordoffset(f,r):
 f.seek(r.parent.extent_location()*2048);b=f.read(r.parent.data_length);at=0;found=[]
 while at<len(b):
  size=b[at]
  if not size:at=(at//2048+1)*2048;continue
  if b[at+33:at+33+b[at+32]]==r.file_identifier():found.append(r.parent.extent_location()*2048+at)
  at+=size
 assert len(found)==1;return found[0]
cabpaths=sorted({'/WIN98/'+x['cab']for x in json.loads((O/'cabinet-build.json').read_text())['cabinets']}|{'/WIN98/WIN98_22.CAB','/WIN98/WIN98_60.CAB'})
cabdata={};boothash=None
with iso.open('rb')as f:
 for namespace in ['iso_path','joliet_path']:
  rec=c.get_record(**{namespace:infpath});positions.append(recordoffset(f,rec));f.seek(rec.extent_location()*2048);old=f.read(rec.data_length)
  for path in cabpaths:
   # Existing original Joliet WIN98 names are lowercase.
   p=path if namespace=='iso_path'else jpaths[path];r=c.get_record(**{namespace:p});f.seek(r.extent_location()*2048)
   cabdata[(namespace,p)]=(r.extent_location(),r.data_length,hashlib.sha256(f.read(r.data_length)).hexdigest())
 boot=c.eltorito_boot_catalog.initial_entry;f.seek(boot.load_rba*2048);boothash=hashlib.sha256(f.read(1474560)).hexdigest()
c.close();assert len(set(positions))==2
new=old
for name in ['XMLDSO4.CAB','DAJAVA.CAB','IEJAVA.CAB']:
 token=(name+'\r\n').encode();assert new.count(token)==1;new=new.replace(token,(name+',,,32\r\n').encode())
kit=O/'recovery-kit/REPAIR.INF';kit.write_bytes(new)
k=ctypes.WinDLL('kernel32',use_last_error=True);k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p
h=k.CreateFileW(str(iso),0xc0000000,0,None,3,0x80,None)
if h==ctypes.c_void_p(-1).value:raise OSError(ctypes.get_last_error(),'Stop the DOS test VM; ISO exclusive access failed')
allowed=[];old_metadata=[];oldsize=iso.stat().st_size;oldhash=report['output_sha256']
with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'r+b',buffering=0)as f:
 try:
  assert oldsize%2048==0;extent=oldsize//2048;f.seek(0,2);f.write(new);f.write(bytes(-len(new)%2048))
  for pos in positions:
   f.seek(pos+2);old_metadata.append((pos+2,f.read(16)));f.seek(pos+2);f.write(struct.pack('<I',extent)+struct.pack('>I',extent)+struct.pack('<I',len(new))+struct.pack('>I',len(new)));allowed.append((pos+2,16))
  f.seek(0,2);sectors=f.tell()//2048
  for i in range(16,64):
   pos=i*2048;f.seek(pos);b=f.read(2048);assert b[1:6]==b'CD001'
   if b[0]==255:break
   if b[0]in[1,2]:
    at=pos+80;old_metadata.append((at,b[80:88]));f.seek(at);f.write(struct.pack('<I',sectors)+struct.pack('>I',sectors));allowed.append((at,8))
  f.flush();os.fsync(f.fileno())
 except BaseException:
  for at,b in old_metadata:f.seek(at);f.write(b)
  f.truncate(oldsize);f.flush();raise
z=pycdlib.PyCdlib();z.open(str(iso));bindings=[]
with iso.open('rb')as f:
 for (ns,p),(extent,length,h)in cabdata.items():
  r=z.get_record(**{ns:p});assert(r.extent_location(),r.data_length)==(extent,length);f.seek(extent*2048);assert hashlib.sha256(f.read(length)).hexdigest()==h
  bindings.append({'namespace':ns,'path':p,'sha256':h,'DOS_tested_payload_unchanged':True})
 for ns in ['iso_path','joliet_path']:
  r=z.get_record(**{ns:infpath});f.seek(r.extent_location()*2048);assert f.read(r.data_length)==new
 boot=z.eltorito_boot_catalog.initial_entry;f.seek(boot.load_rba*2048);assert hashlib.sha256(f.read(1474560)).hexdigest()==boothash
z.close()
report.update({'output_sha256':sha(iso),'output_bytes':iso.stat().st_size,'DOS_EXTRACT_on_386_verified':True,'DOS_extracted_files_exact':13,'DOS_tested_ISO_before_recovery_INF_flags_sha256':oldhash,'tested_CAB_payloads_unchanged_after_INF_update':True,'recovery_CopyFiles_CAB_NODECOMP_flag':32})
(O/'iso-build-v3.json').write_text(json.dumps(report,indent=2))
tests.update({'tested_ISO_before_recovery_INF_flags_sha256':oldhash,'ISO_sha256':report['output_sha256'],'final_ISO_CAB_binding_verified':True,'CAB_bindings':bindings,'only_post_test_change':'Optional REPAIR.INF CAB CopyFiles flag 32 and ISO directory/volume metadata; tested CAB extents and bytes unchanged'})
(O/'DOS-extraction-results.json').write_text(json.dumps(tests,indent=2))
(O/'recovery-INF-finalization.json').write_text(json.dumps({'old_ISO_sha256':oldhash,'final_ISO_sha256':report['output_sha256'],'exclusive_access':True,'allowed_original_metadata_changes':allowed,'recovery_CAB_NODECOMP_flag':32,'CAB_bindings':bindings,'boot_image_unchanged':True,'recovery_INF_guest_tested':False},indent=2))
iso.with_suffix('.sha256.txt').write_text(report['output_sha256']+'  '+iso.name+'\n',encoding='ascii')
print(json.dumps({'ISO':str(iso),'SHA256':report['output_sha256'],'original_DOS_extracted_files_exact':13,'tested_CAB_bytes_unchanged':True},indent=2))
