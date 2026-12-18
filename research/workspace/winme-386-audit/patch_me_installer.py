"""Allow CPU386 in the early setup gate, keeping CPU286 rejected."""
from pathlib import Path
import sys,json,hashlib,shutil
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pycdlib
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16
from unicorn.x86_const import UC_X86_REG_IP
root=Path(__file__).resolve().parent
source=root.parent/'Windows Me (101 - Retail Full).iso'
manifest=json.loads((root/'iso-manifest.json').read_text())
with source.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==manifest['sha256']
b=(root/'original/WIN9X/W9XSETUP.BIN').read_bytes()
assert b[0x341f:0x3428]==bytes.fromhex('f606c65c060f85c001')
patched=bytearray(b);patched[0x3423]=2
cases=[]
for label,body in [('original',b),('patched',patched)]:
 for cpu_flags,kind in [(0x13,'286'),(0x15,'386'),(0x19,'486'),(0x29,'486-enhanced')]:
  u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,65536)
  u.mem_write(0x1000,bytes(body[0x341f:0x3428]));u.mem_write(0x5cc6,bytes([cpu_flags]))
  u.emu_start(0x1000,0x1100,count=2);ip=u.reg_read(UC_X86_REG_IP)
  reject=ip==0x11c9
  expected=kind=='286' or (label=='original' and kind=='386')
  assert reject==expected,(label,kind,hex(ip))
  cases.append({'binary':label,'cpu':kind,'flags':hex(cpu_flags),'rejected':reject,'passed':True})
out=root/'experimental';out.mkdir(exist_ok=True);(out/'W9XSETUP.BIN').write_bytes(patched)
c=pycdlib.PyCdlib();c.open(str(source));r=c.get_record(iso_path='/WIN9X/W9XSETUP.BIN');extent=r.extent_location()*2048
assert r.data_length==len(b)
with source.open('rb') as f:f.seek(extent);assert f.read(len(b))==b
c.close()
iso=root.parent/'Windows Me - 386 installer experimental.iso'
assert not iso.exists(),'Do not overwrite an existing output ISO'
shutil.copyfile(source,iso)
with iso.open('r+b') as f:f.seek(extent+0x3423);assert f.read(1)==b'\x06';f.seek(extent+0x3423);f.write(b'\x02')
count=0
with source.open('rb') as a,iso.open('rb') as z:
 while x:=a.read(4*1024**2):
  y=z.read(len(x));assert len(x)==len(y)
  if x!=y:count+=sum(s!=t for s,t in zip(x,y))
 assert z.read(1)==b''
assert count==1
with iso.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
report={'input_iso':str(source),'input_iso_sha256':manifest['sha256'],'output_iso':str(iso),'output_iso_sha256':sha,'binary_file_offset':'0x3423','iso_file_offset':hex(extent+0x3423),'before':'06','after':'02','changed_bytes':count,'tests':cases,'scope':'Early installer CPU-family gate only. Retains CPU286 rejection, allows CPU386 and lets /NM be parsed. Installed Windows Me kernel and application compatibility are not changed.'}
(root/'reports/installer-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
