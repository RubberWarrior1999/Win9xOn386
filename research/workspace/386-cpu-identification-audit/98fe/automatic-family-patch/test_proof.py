from pathlib import Path
import sys,json,struct
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
sys.path.insert(0,str(ROOT/'xp486-cpuid/tools/python'))
import pefile
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_ESP,UC_X86_REG_EIP,UC_X86_REG_EAX
pe=pefile.PE(str(OUT/'FECPUPRF.EXE'));uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(0x400000,0x10000);uc.mem_map(0x500000,0x10000);uc.mem_map(0x600000,0x10000)
uc.mem_write(0x400000,pe.get_memory_mapped_image());uc.reg_write(UC_X86_REG_ESP,0x60f000)
names={};sizes={'WritePrivateProfileStringA':16,'WinExec':8,'ExitProcess':4}
for n,imp in enumerate(pe.DIRECTORY_ENTRY_IMPORT[0].imports):
 address=0x500000+n*16;uc.mem_write(imp.address,struct.pack('<I',address));names[address]=imp.name.decode()
events=[]
def text(address):
 raw=bytearray()
 while (v:=uc.mem_read(address+len(raw),1)[0]):raw.append(v)
 return raw.decode()
def hook(uc,address,size,user):
 if address not in names:return
 name=names[address];sp=uc.reg_read(UC_X86_REG_ESP);ret=struct.unpack('<I',uc.mem_read(sp,4))[0]
 args=struct.unpack('<'+'I'*(sizes[name]//4),uc.mem_read(sp+4,sizes[name]))
 if name=='WritePrivateProfileStringA':
  values=list(map(text,args));assert values==['windows','run','',r'C:\WINDOWS\WIN.INI'];events.append({'call':name,'args':values})
 elif name=='WinExec':
  assert text(args[0])=='rundll32.exe shell32.dll,Control_RunDLL sysdm.cpl' and args[1]==1;events.append({'call':name,'command':text(args[0])})
 else:assert args==(0,);events.append({'call':name,'exit_code':0});uc.emu_stop();return
 uc.reg_write(UC_X86_REG_EAX,1 if name=='WritePrivateProfileStringA' else 33);uc.reg_write(UC_X86_REG_ESP,sp+4+sizes[name]);uc.reg_write(UC_X86_REG_EIP,ret)
uc.hook_add(UC_HOOK_CODE,hook);uc.emu_start(0x401000,0,count=100)
assert [e['call'] for e in events]==list(sizes)
(OUT/'proof-tests.json').write_text(json.dumps({'passed':True,'events':events},indent=2));print('One-shot helper clears startup before showing the real CPU page; no CPU registry setter imported')
