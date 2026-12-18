from pathlib import Path
import sys,json,struct
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
sys.path.insert(0,str(ROOT/'xp486-cpuid/tools/python'))
import pefile
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import *
pe=pefile.PE(str(OUT/'MEDIAG.EXE'));report=json.loads((OUT/'MEDIAG-build.json').read_text())
sizes={'CreateFileA':28,'WriteFile':20,'FlushFileBuffers':4,'CloseHandle':4,'ExitProcess':4,'WritePrivateProfileStringA':16,'GetLastError':0,'CreateProcessA':40,'WaitForSingleObject':8,'GetExitCodeProcess':8,'WinExec':8,'CreateToolhelp32Snapshot':8,'Process32First':8,'Process32Next':8,'ShellExecuteA':24}
results=[]
for failure in (False,True):
 u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0x400000,0x4000);u.mem_write(0x400000,pe.get_memory_mapped_image());u.mem_map(0x100000,0x20000);u.mem_map(0x300000,0x1000);u.reg_write(UC_X86_REG_ESP,0x110000)
 names={};logs=[];calls=[];last_error=0;created=0
 for n,(name,iat) in enumerate(report['imports'].items()):
  addr=0x300000+n*16;names[addr]=name;u.mem_write(iat,struct.pack('<I',addr))
 def text(at):
  if not at:return ''
  b=bytearray()
  while (x:=u.mem_read(at+len(b),1)[0]):b.append(x)
  return b.decode('cp1252')
 def hook(u,address,size,user):
  global created,last_error
  name=names.get(address)
  if name is None:return
  sp=u.reg_read(UC_X86_REG_ESP);ret=struct.unpack('<I',u.mem_read(sp,4))[0];args=struct.unpack('<'+'I'*(sizes[name]//4),u.mem_read(sp+4,sizes[name])) if sizes[name] else ()
  eax=1;calls.append(name)
  if name=='WritePrivateProfileStringA':assert [text(a) for a in args]==['windows','run','',r'C:\WINDOWS\WIN.INI']
  elif name=='CreateFileA':assert text(args[0])==r'C:\MEDIAG.BIN';eax=0x99
  elif name=='WriteFile':
   assert args[0]==0x99 and args[2]==72
   raw=bytes(u.mem_read(args[1],72));label=raw[:64].split(b'\0')[0].decode();stage,value=struct.unpack_from('<II',raw,64);logs.append((label,stage,value));u.mem_write(args[3],struct.pack('<I',72))
  elif name=='CreateProcessA':
   assert args[0] and text(args[0]).endswith(('MSINFO32.EXE','HELPCTR.EXE'))
   assert struct.unpack('<I',u.mem_read(args[8],4))[0]==68
   created+=1
   if failure:eax=0;last_error=2 if created==1 else 1114
   else:u.mem_write(args[9],struct.pack('<4I',0x100+created,0x200+created,0x300+created,0x400+created))
  elif name=='GetLastError':eax=last_error
  elif name=='WaitForSingleObject':assert args[1]==5000;eax=0 if created==1 else 258
  elif name=='GetExitCodeProcess':u.mem_write(args[1],struct.pack('<I',0 if created==1 else 259))
  elif name=='ShellExecuteA':assert text(args[2])=='hcp://system/sysinfo/msinfo.htm';eax=31 if failure else 33
  elif name=='WinExec':assert text(args[0])==r'rundll32.exe shell32.dll,Control_RunDLL sysdm.cpl';eax=33
  elif name=='CreateToolhelp32Snapshot':assert args==(2,0);eax=0x777
  elif name=='Process32First':
   assert args[0]==0x777;entry=args[1];u.mem_write(entry,struct.pack('<I',296));u.mem_write(entry+8,struct.pack('<I',0x1234));u.mem_write(entry+36,b'MEDIAG.EXE\0')
  elif name=='Process32Next':eax=0
  elif name=='ExitProcess':u.emu_stop();return
  u.reg_write(UC_X86_REG_EAX,eax);u.reg_write(UC_X86_REG_ESP,sp+4+sizes[name]);u.reg_write(UC_X86_REG_EIP,ret)
 u.hook_add(UC_HOOK_CODE,hook);u.emu_start(0x401000,0,count=5000)
 assert calls[0]=='WritePrivateProfileStringA' and calls[-1]=='ExitProcess'
 assert logs[-1]==('DONE',9,0)
 assert ('HCP_SHELLEXEC',5,31 if failure else 33) in logs
 if failure:assert ('MSINFO_ERROR',0,2) in logs and ('HELP_ERROR',0,1114) in logs
 else:assert ('MSINFO_EXIT',3,0) in logs and ('HELP_EXIT',3,259) in logs
 results.append({'mode':'launch errors' if failure else 'launch success and running child','logs':logs,'passed':True})
(OUT/'MEDIAG-tests.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2))
