from pathlib import Path
import sys,struct,json,subprocess,hashlib
ROOT=Path(__file__).resolve().parent;HOME=ROOT.parent;OUT=ROOT/'cpu-detection';OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HOME/'xp486-cpuid/tools/python'))
from capstone import Cs,CS_ARCH_X86,CS_MODE_16
src=HOME/'Windows 98 Second Edition.iso'
with src.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
assert actual==json.loads((ROOT/'iso-manifest.json').read_text())['sha256']
targets=[]
for p in (ROOT/'original/WIN98').glob('*.CAB'):
 b=p.read_bytes()
 if b[:4]!=b'MSCF':continue
 count=struct.unpack_from('<H',b,28)[0];at=struct.unpack_from('<I',b,16)[0]
 for n in range(count):
  size,off,folder,date,time,attr=struct.unpack_from('<II4H',b,at);at+=16;end=b.index(0,at);name=b[at:end].decode('cp1252');at=end+1
  if name.lower() in ('sysdm.cpl','vmm32.vxd','kernel32.dll','krnl386.exe') and p.name!='MINI.CAB':
   targets.append({'cab':p.name,'member':name,'size':size,'folder':folder});dest=OUT/'original';dest.mkdir(exist_ok=True)
   if not (dest/name).exists() or (dest/name).stat().st_size!=size:
    r=subprocess.run([str(HOME/'winme-386-audit/tools/patcher9x/patcher9x.exe'),'--cab-extract',str(p),name],cwd=dest,capture_output=True,text=True);assert r.returncode==0,(r.stdout,r.stderr)
   assert (dest/name).stat().st_size==size
   print(targets[-1])
(OUT/'media-targets.json').write_text(json.dumps({'iso_sha256':actual,'targets':targets},indent=2))
md=Cs(CS_ARCH_X86,CS_MODE_16)
setup=(ROOT/'original/WIN98/W98SETUP.BIN').read_bytes();positions=[]
for i in range(len(setup)-5):
 if setup[i:i+2]==b'\xf6\x06' and setup[i+4]==6:positions.append(i)
for lo,hi in [(p-25,p+30) for p in positions]+[(0x32c0,0x3370),(0x4a70,0x4b00)]:
 print('SETUP',hex(lo),hex(hi))
 for i in md.disasm(setup[lo:hi],lo):print(hex(i.address),i.bytes.hex(),i.mnemonic,i.op_str)
v=(OUT/'original/vmm32.vxd').read_bytes();n=struct.unpack_from('<I',v,60)[0]
print('VMM32 MZ pages/end',struct.unpack_from('<HH',v,2),'protected header',hex(n),v[n:n+2])
for i in md.disasm(v[0x1020:0x10c0],0x1020):print(hex(i.address),i.bytes.hex(),i.mnemonic,i.op_str)
print('CPU-mask instruction sites',list(map(hex,positions)))
