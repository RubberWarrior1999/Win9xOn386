"""Build a one-shot 386-only PE to show the actual System Properties page."""
from pathlib import Path
import sys,struct,json,hashlib
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
sys.path[:0]=[str(ROOT/'xp486-cpuid/tools/python'),str(ROOT/'nt4-386-audit/tools/python')]
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
base=0x400000;data=bytearray(4096);idata=bytearray(4096)
groups=[('KERNEL32.DLL',['WritePrivateProfileStringA','WinExec','ExitProcess'])]
iat={};nc=0x80;lc=0x100;ic=0x200;hc=0x300
for g,(dll,names) in enumerate(groups):
 nameoff=nc;enc=dll.encode()+b'\0';idata[nc:nc+len(enc)]=enc;nc+=len(enc)
 struct.pack_into('<5I',idata,g*20,0x3000+lc,0,0,0x3000+nameoff,0x3000+ic)
 for name in names:
  enc=b'\0\0'+name.encode()+b'\0';idata[hc:hc+len(enc)]=enc
  struct.pack_into('<I',idata,lc,0x3000+hc);struct.pack_into('<I',idata,ic,0x3000+hc);iat[name]=base+0x3000+ic
  hc=(hc+len(enc)+1)&~1;lc+=4;ic+=4
 lc+=4;ic+=4
kernel=pefile.PE(str(OUT.parents[0]/'installed/WINDOWS/SYSTEM/KERNEL32.DLL'))
assert set(groups[0][1])<={e.name.decode() for e in kernel.DIRECTORY_ENTRY_EXPORT.symbols if e.name}
dc=0
def string(text):
 global dc
 raw=text.encode()+b'\0';addr=base+0x2000+dc;data[dc:dc+len(raw)]=raw;dc=(dc+len(raw)+3)&~3;return addr
winini=string(r'C:\WINDOWS\WIN.INI');empty=string('');run=string('run');windows=string('windows')
command=string('rundll32.exe shell32.dll,Control_RunDLL sysdm.cpl')
asm=f'push {winini};push {empty};push {run};push {windows};call dword ptr [{iat["WritePrivateProfileStringA"]}];push 1;push {command};call dword ptr [{iat["WinExec"]}];push 0;call dword ptr [{iat["ExitProcess"]}]'
code=bytes(Ks(KS_ARCH_X86,KS_MODE_32).asm(asm,addr=base+0x1000)[0])
# Reuse the already validated plain PE packaging, not its diagnostic code.
template=(ROOT/'386-cpu-identification-audit/me/post-ac-diagnostics/build_startup_probe.py').read_text()
start=template.index('header=bytearray(1024)');end=template.index('instructions=list(')
exec(compile(template[start:end],'plain PE packaging','exec'))
instructions=list(Cs(CS_ARCH_X86,CS_MODE_32).disasm(code,base+0x1000))
assert sum(i.size for i in instructions)==len(code)
assert not any(i.mnemonic in ('xadd','cmpxchg','bswap','cpuid','cmpxchg8b') for i in instructions)
(OUT/'FECPUPRF.EXE').write_bytes(binary)
(OUT/'proof-build.json').write_text(json.dumps({'size':len(binary),'sha256':hashlib.sha256(binary).hexdigest(),'instructions':len(instructions),'imports':iat,'actions':['Clear this one-shot WIN.INI run entry','Open existing System Properties through rundll32','Exit'],'CPU_registry_values_written':False},indent=2))
print('Built FECPUPRF.EXE',len(binary),'bytes;',len(instructions),'386-compatible instructions')
