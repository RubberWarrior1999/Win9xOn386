"""386-only, one-shot guest probe: launch status, process inventory, CPU page."""
from pathlib import Path
import sys,struct,json,hashlib
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
sys.path[:0]=[str(ROOT/'xp486-cpuid/tools/python'),str(ROOT/'nt4-386-audit/tools/python')]
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
base=0x400000;data=bytearray(4096);idata=bytearray(4096)
groups=[('KERNEL32.DLL',['CreateFileA','WriteFile','FlushFileBuffers','CloseHandle','ExitProcess','WritePrivateProfileStringA','GetLastError','CreateProcessA','WaitForSingleObject','GetExitCodeProcess','WinExec','CreateToolhelp32Snapshot','Process32First','Process32Next']),('SHELL32.DLL',['ShellExecuteA'])]
iat={};nc=0x80;lc=0x100;ic=0x200;hc=0x300
for g,(dll,names) in enumerate(groups):
 nameoff=nc;enc=dll.encode()+b'\0';idata[nc:nc+len(enc)]=enc;nc+=len(enc)
 struct.pack_into('<5I',idata,g*20,0x3000+lc,0,0,0x3000+nameoff,0x3000+ic)
 for name in names:
  enc=b'\0\0'+name.encode()+b'\0';idata[hc:hc+len(enc)]=enc
  struct.pack_into('<I',idata,lc,0x3000+hc);struct.pack_into('<I',idata,ic,0x3000+hc);iat[name]=base+0x3000+ic
  hc=(hc+len(enc)+1)&~1;lc+=4;ic+=4
 lc+=4;ic+=4
kernel=pefile.PE(str(OUT/'installed/WINDOWS/SYSTEM/KERNEL32.DLL'))
exports={e.name.decode() for e in kernel.DIRECTORY_ENTRY_EXPORT.symbols if e.name}
assert set(groups[0][1])<=exports
dc=0
def alloc(raw):
 global dc
 at=base+0x2000+dc;data[dc:dc+len(raw)]=raw;dc=(dc+len(raw)+3)&~3;return at
def string(text):return alloc(text.encode('cp1252')+b'\0')
logpath=string(r'C:\MEDIAG.BIN');winini=string(r'C:\WINDOWS\WIN.INI');windows=string('windows');run=string('run');empty=string('')
si=alloc(struct.pack('<I',68)+bytes(64));pi=alloc(bytes(16));exitcode=alloc(bytes(4));written=alloc(bytes(4))
record=alloc(b'START'.ljust(64,b'\0')+bytes(8));entry=alloc(struct.pack('<I',296)+bytes(292))
msinfo=string(r'C:\PROGRA~1\COMMON~1\MICROS~1\MSINFO\MSINFO32.EXE')
helpctr=string(r'C:\WINDOWS\PCHEALTH\HELPCTR\BINARIES\HELPCTR.EXE')
helpcmd=string(r'"C:\WINDOWS\PCHEALTH\HELPCTR\BINARIES\HELPCTR.EXE" -url "hcp://system/sysinfo/msinfo.htm"')
cpu=string(r'rundll32.exe shell32.dll,Control_RunDLL sysdm.cpl')
url=string('hcp://system/sysinfo/msinfo.htm')
labels={name:string(name) for name in ('START','MSINFO_CREATE','MSINFO_ERROR','MSINFO_WAIT','MSINFO_EXIT','HELP_CREATE','HELP_ERROR','HELP_WAIT','HELP_EXIT','HCP_SHELLEXEC','CPU_PAGE','DONE','PROCESS')}
call=lambda n:f'call dword ptr [{iat[n]}]'
def log(name,stage):return f'mov esi,{labels[name]};mov edx,{stage};call logrecord;'
asm=f'''push {winini};push {empty};push {run};push {windows};{call('WritePrivateProfileStringA')};
push 0;push 128;push 2;push 0;push 3;push 0x40000000;push {logpath};{call('CreateFileA')};
cmp eax,-1;je fatal;mov ebx,eax;xor eax,eax;{log('START',0)}call inventory;'''
for n,application,command in [('MSINFO',msinfo,0),('HELP',helpctr,helpcmd)]:
 asm+=f'''mov dword ptr [{pi}],0;push {pi};push {si};push 0;push 0;push 0;push 0;push 0;push 0;push {command};push {application};{call('CreateProcessA')};
 test eax,eax;jz fail{n};mov eax,[{pi+8}];{log(n+'_CREATE',1)}
 push 5000;push dword ptr [{pi}];{call('WaitForSingleObject')};{log(n+'_WAIT',2)}
 push {exitcode};push dword ptr [{pi}];{call('GetExitCodeProcess')};test eax,eax;jz exitfailed{n};mov eax,[{exitcode}];{log(n+'_EXIT',3)}jmp exitdone{n};
 exitfailed{n}:{call('GetLastError')};{log(n+'_ERROR',4)}
 exitdone{n}:call inventory;push dword ptr [{pi+4}];{call('CloseHandle')};push dword ptr [{pi}];{call('CloseHandle')};jmp next{n};
 fail{n}:{call('GetLastError')};{log(n+'_ERROR',0)}
 next{n}:'''
asm+=f'''push 1;push 0;push 0;push {url};push 0;push 0;{call('ShellExecuteA')};{log('HCP_SHELLEXEC',5)}
call inventory;push 1;push {cpu};{call('WinExec')};{log('CPU_PAGE',6)}
xor eax,eax;{log('DONE',9)}push ebx;{call('CloseHandle')};
fatal:push 0;{call('ExitProcess')};
logrecord:pushad;cld;mov edi,{record};mov ebp,eax;mov ecx,64;xor eax,eax;rep stosb;mov edi,{record};mov ecx,63;
copylabel:lodsb;stosb;test al,al;je labeldone;dec ecx;jnz copylabel;
labeldone:
mov dword ptr [{record+64}],edx;mov dword ptr [{record+68}],ebp;
push 0;push {written};push 72;push {record};push ebx;{call('WriteFile')};push ebx;{call('FlushFileBuffers')};popad;ret;
inventory:pushad;push 0;push 2;{call('CreateToolhelp32Snapshot')};cmp eax,-1;je invdone;mov ebp,eax;
mov dword ptr [{entry}],296;push {entry};push ebp;{call('Process32First')};
invloop:test eax,eax;je invclose;mov esi,{entry+36};mov eax,[{entry+8}];mov edx,100;call logrecord;
push {entry};push ebp;{call('Process32Next')};jmp invloop;
invclose:push ebp;{call('CloseHandle')};invdone:popad;ret'''
code=bytes(Ks(KS_ARCH_X86,KS_MODE_32).asm(asm,addr=base+0x1000)[0]);assert len(code)<4096 and dc<4096
header=bytearray(1024);header[:2]=b'MZ';struct.pack_into('<I',header,0x3c,0x80);header[0x80:0x84]=b'PE\0\0'
struct.pack_into('<6H',header,2,128,1,0,4,0,65535);struct.pack_into('<H',header,0x10,0xb8);struct.pack_into('<H',header,0x18,0x40)
stub=bytes.fromhex('0e1fba0e00b409cd21b8014ccd21')+b'This program requires Windows.\r\n$';header[0x40:0x40+len(stub)]=stub
struct.pack_into('<HHIIIHH',header,0x84,0x14c,3,0,0,0,224,0x10f)
oh=0x98;struct.pack_into('<HBB9I',header,oh,0x10b,4,0,0x1000,0x2000,0,0x1000,0x1000,0x2000,base,0x1000,0x200)
struct.pack_into('<6H',header,oh+40,4,0,0,0,4,0)
struct.pack_into('<4IHH6I',header,oh+52,0,0x4000,0x400,0,2,0,0x100000,0x1000,0x100000,0x1000,0,16)
struct.pack_into('<II',header,oh+96+8,0x3000,(len(groups)+1)*20);struct.pack_into('<II',header,oh+96+12*8,0x3200,ic-0x200)
for n,(name,rva,raw,flags,vs) in enumerate([(b'.text',0x1000,0x400,0x60000020,len(code)),(b'.data',0x2000,0x1400,0xc0000040,dc),(b'.idata',0x3000,0x2400,0xc0000040,hc)]):
 struct.pack_into('<8s6I2HI',header,oh+224+n*40,name.ljust(8,b'\0'),vs,rva,0x1000,raw,0,0,0,0,flags)
binary=bytes(header)+code.ljust(4096,b'\0')+bytes(data)+bytes(idata)
pefile.PE(data=binary)
instructions=list(Cs(CS_ARCH_X86,CS_MODE_32).disasm(code,base+0x1000))
assert sum(i.size for i in instructions)==len(code)
assert not any(any(x in i.mnemonic.split() for x in ('xadd','cmpxchg','bswap','cpuid','cmpxchg8b')) for i in instructions)
(OUT/'MEDIAG.EXE').write_bytes(binary)
(OUT/'MEDIAG-build.json').write_text(json.dumps({'size':len(binary),'sha256':hashlib.sha256(binary).hexdigest(),'entry':'0x401000','code_bytes':len(code),'static_instructions':len(instructions),'imports':iat,'record_address':hex(record),'process_entry_address':hex(entry),'one_shot_startup':'Clears WIN.INI windows/run before running any diagnostic calls.','actions':['Logs process list and MSINFO/HELPCTR launch, wait, exit/error codes','Tests ShellExecuteA on HCP URL','Opens System Properties through pre-existing rundll32/shell32','Does not register COM or change CPU registry values'],'log':'C:\\MEDIAG.BIN'},indent=2))
print('Built MEDIAG.EXE',len(binary),'bytes,',len(instructions),'386-compatible instructions')
