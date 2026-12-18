"""Build a small 386-only PE that repeats interrupted COM registration and logs results."""
from pathlib import Path
import sys,struct,json,hashlib
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
import pefile,capstone
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import *
root=Path(__file__).resolve().parent;shellmode='--java-shell'in sys.argv
out=root/'reports/install-386-v2/boot-failure'/('registration-shell-repair70'if shellmode else 'registration-repair70');out.mkdir(exist_ok=True)
base=0x400000;data=bytearray(4096);idata=bytearray(4096)
groups=[('KERNEL32.DLL',['LoadLibraryA','GetProcAddress','GetLastError','FreeLibrary','CreateFileA','WriteFile','FlushFileBuffers','CloseHandle','ExitProcess','WritePrivateProfileStringA']),('OLE32.DLL',['OleInitialize','OleUninitialize'])]
if shellmode:
 groups[0][1].extend(['WinExec','LoadLibraryExA']);groups.append(('ADVAPI32.DLL',['RegOpenKeyA','RegQueryValueExA','RegCloseKey']))
iat={};thunks={};nc=0x80 if shellmode else 0x60;lc=0x100;ic=0x200;hc=0x300
for g,(dll,names)in enumerate(groups):
 nameoff=nc;enc=dll.encode()+b'\0';idata[nc:nc+len(enc)]=enc;nc+=len(enc)
 struct.pack_into('<5I',idata,g*20,0x3000+lc,0,0,0x3000+nameoff,0x3000+ic)
 for n in names:
  hint=hc;enc=b'\0\0'+n.encode()+b'\0';idata[hc:hc+len(enc)]=enc;hc=(hc+len(enc)+1)&~1
  struct.pack_into('<I',idata,lc,0x3000+hint);struct.pack_into('<I',idata,ic,0x3000+hint)
  iat[n]=base+0x3000+ic;thunks[n]=0x300000+len(thunks)*0x20;lc+=4;ic+=4
 lc+=4;ic+=4
dc=0
def alloc(b):
 global dc
 a=base+0x2000+dc;data[dc:dc+len(b)]=b;dc=(dc+len(b)+3)&~3;return a
targets=[r'C:\WINDOWS\SYSTEM\MSXML.DLL',r'C:\PROGRA~1\COMMON~1\SYSTEM\ADO\MSADO15.DLL',r'C:\PROGRA~1\COMMON~1\SYSTEM\OLEDB~1\MSDASQL.DLL',r'C:\PROGRA~1\COMMON~1\SYSTEM\OLEDB~1\SQLOLEDB.DLL',r'C:\WINDOWS\SYSTEM\MSORCL32.DLL']
if shellmode:targets.append(r'C:\WINDOWS\SYSTEM\MSJAVA.DLL')
records=[alloc(t.encode().ljust(64,b'\0')+bytes(8))for t in targets];complete=alloc(b'COMPLETE'.ljust(64,b'\0')+bytes(8))
logpath=alloc(r'C:\REGFIX.BIN'.encode()+b'\0');funcname=alloc(b'DllRegisterServer\0');winini=alloc(r'C:\WINDOWS\WIN.INI'.encode()+b'\0');section=alloc(b'windows\0');key=alloc(b'run\0');empty=alloc(b'\0');failed=alloc(bytes(4));written=alloc(bytes(4))
if shellmode:
 sysini=alloc(br'C:\WINDOWS\SYSTEM.INI'+b'\0');bootsec=alloc(b'boot\0');shellkey=alloc(b'shell\0');explorer=alloc(b'Explorer.exe\0')
 javalib=alloc(targets[-1].encode()+b'\0');javafunc=alloc(b'JavaPkgMgr_Install\0')
 javacases=[('JAVA:XMLDSO4',r'C:\WINDOWS\Java\classes\xmldso4.cab,0,0,0,0,4,282',['com\\ms\\xml\\'+s for s in ['dso','om','parser','util']]),('JAVA:DAJAVA',r'C:\WINDOWS\SYSTEM\dajava.cab,0,4,10,0610,0,14',['com\\ms\\dxmedia','com\\ms\\dxmedia\\rawcom'])]
 javarecords=[alloc(n.encode().ljust(64,b'\0')+bytes(8))for n,_,_ in javacases]
 javaargs=[alloc(a.encode()+b'\0')for _,a,_ in javacases]
 namespaceprefix='SOFTWARE\\Microsoft\\Code Store Database\\Global Namespace\\Java Packages\\'
 namespacetext=[namespaceprefix+n for _,_,nodes in javacases for n in nodes]
 namespaces=[alloc(n.encode()+b'\0')for n in namespacetext]
 hk=alloc(bytes(4));regtype=alloc(bytes(4));regsize=alloc(bytes(4));regbuf=alloc(bytes(260));pathkey=alloc(b'Path\0')
call=lambda name:f'call dword ptr [{iat[name]}]'
load=lambda ptr:(f'push 8;push 0;push {ptr};'+call('LoadLibraryExA') if shellmode else f'push {ptr};'+call('LoadLibraryA'))
asm=f'''push 0;push 128;push 2;push 0;push 3;push 0x40000000;push {logpath};{call('CreateFileA')};
cmp eax,-1;je fatal;mov ebx,eax;push 0;{call('OleInitialize')};test eax,eax;js olefail;'''
for n,r in enumerate(records):
 asm+=f'''mov edi,{r};mov dword ptr [edi+64],0;mov dword ptr [edi+68],0;call record;
 {load('edi')};mov esi,eax;test eax,eax;je loadfail{n};
 mov dword ptr [edi+64],1;mov [edi+68],eax;call record;
 push {funcname};push esi;{call('GetProcAddress')};test eax,eax;je exportfail{n};
 mov dword ptr [edi+64],2;mov [edi+68],eax;call record;call dword ptr [edi+68];
 mov dword ptr [edi+64],3;mov [edi+68],eax;test eax,eax;je registered{n};inc dword ptr [{failed}];
 registered{n}:call record;push esi;{call('FreeLibrary')};jmp next{n};
 exportfail{n}:{call('GetLastError')};mov dword ptr [edi+64],5;mov [edi+68],eax;inc dword ptr [{failed}];call record;push esi;{call('FreeLibrary')};jmp next{n};
 loadfail{n}:{call('GetLastError')};mov dword ptr [edi+64],4;mov [edi+68],eax;inc dword ptr [{failed}];call record;
 next{n}:'''
if shellmode:
 asm+=f'''cmp dword ptr [{failed}],0;jne javaskip;{load(javalib)};mov esi,eax;test eax,eax;je javaloadfail;
 push {javafunc};push esi;{call('GetProcAddress')};test eax,eax;je javaexportfail;mov ebp,eax;'''
 cursor=0
 for n,r in enumerate(javarecords):
  asm+=f'''mov edi,{r};mov dword ptr [edi+64],10;mov dword ptr [edi+68],0;call record;
  push 1;push {javaargs[n]};push {base};push 0;call ebp;
  mov dword ptr [edi+64],11;mov dword ptr [edi+68],0;call record;'''
  for m in range(len(javacases[n][2])):
   tag=f'ns{cursor}';ns=namespaces[cursor];cursor+=1
   asm+=f'''push {hk};push {ns};push 0x80000002;{call('RegOpenKeyA')};test eax,eax;jne {tag}fail;
   mov dword ptr [{regsize}],260;mov dword ptr [{regtype}],0;push {regsize};push {regbuf};push {regtype};push 0;push {pathkey};push dword ptr [{hk}];{call('RegQueryValueExA')};push eax;
   push dword ptr [{hk}];{call('RegCloseKey')};pop eax;test eax,eax;jne {tag}fail;
   cmp dword ptr [{regtype}],1;jne {tag}invalid;cmp dword ptr [{regsize}],2;jb {tag}invalid;cmp byte ptr [{regbuf}],0;je {tag}invalid;jmp {tag}ok;
   {tag}invalid:mov eax,13;{tag}fail:inc dword ptr [{failed}];mov [edi+68],eax;{tag}ok:'''
  asm+=f'''mov dword ptr [edi+64],12;call record;'''
 asm+=f'''push esi;{call('FreeLibrary')};jmp javaskip;
 javaexportfail:push esi;{call('FreeLibrary')};javaloadfail:inc dword ptr [{failed}];javaskip:'''
asm+=f'''{call('OleUninitialize')};jmp finished;
 olefail:mov dword ptr [{failed}],1;
 finished:mov edi,{complete};mov dword ptr [edi+64],9;mov eax,[{failed}];mov [edi+68],eax;call record;
 {'' if shellmode else f'cmp dword ptr [{failed}],0;jne closefile;'}
 push {winini};push {empty};push {key};push {section};{call('WritePrivateProfileStringA')};
 {f'push {sysini};push {explorer};push {shellkey};push {bootsec};'+call('WritePrivateProfileStringA')+';' if shellmode else ''}
 closefile:push ebx;{call('CloseHandle')};
 {f'push 1;push {explorer};'+call('WinExec')+';' if shellmode else ''}
 push dword ptr [{failed}];{call('ExitProcess')};
 fatal:
 {f'push {winini};push {empty};push {key};push {section};'+call('WritePrivateProfileStringA')+f';push {sysini};push {explorer};push {shellkey};push {bootsec};'+call('WritePrivateProfileStringA')+f';push 1;push {explorer};'+call('WinExec')+';' if shellmode else ''}
 push 99;{call('ExitProcess')};
 record:push 0;push {written};push 72;push edi;push ebx;{call('WriteFile')};push ebx;{call('FlushFileBuffers')};ret'''
ks=Ks(KS_ARCH_X86,KS_MODE_32);code=bytes(ks.asm(asm,addr=base+0x1000)[0]);assert len(code)<4096
header=bytearray(1024);header[:2]=b'MZ';struct.pack_into('<I',header,0x3c,0x80);header[0x80:0x84]=b'PE\0\0'
struct.pack_into('<6H',header,2,128,1,0,4,0,65535);struct.pack_into('<H',header,0x10,0xb8);struct.pack_into('<H',header,0x18,0x40)
dosstub=bytes.fromhex('0e1fba0e00b409cd21b8014ccd21')+b'This program requires Windows.\r\n$';header[0x40:0x40+len(dosstub)]=dosstub
struct.pack_into('<HHIIIHH',header,0x84,0x14c,3,0,0,0,224,0x10f)
oh=0x98;struct.pack_into('<HBB9I',header,oh,0x10b,4,0,0x1000,0x2000,0,0x1000,0x1000,0x2000,base,0x1000,0x200)
struct.pack_into('<6H',header,oh+40,4,0,0,0,4,0)
struct.pack_into('<4IHH6I',header,oh+52,0,0x4000,0x400,0,2,0,0x100000,0x1000,0x100000,0x1000,0,16)
struct.pack_into('<II',header,oh+96+8,0x3000,(len(groups)+1)*20);struct.pack_into('<II',header,oh+96+12*8,0x3200,ic-0x200)
for n,(name,rva,raw,flags,vs)in enumerate([(b'.text',0x1000,0x400,0x60000020,len(code)),(b'.data',0x2000,0x1400,0xc0000040,dc),(b'.idata',0x3000,0x2400,0xc0000040,hc)]):
 struct.pack_into('<8s6I2HI',header,oh+224+n*40,name.ljust(8,b'\0'),vs,rva,0x1000,raw,0,0,0,0,flags)
binary=bytes(header)+code.ljust(4096,b'\0')+bytes(data)+bytes(idata);pe=pefile.PE(data=binary)
assert pe.FILE_HEADER.Machine==0x14c and pe.OPTIONAL_HEADER.MajorOperatingSystemVersion==4
assert [e.dll.decode()for e in pe.DIRECTORY_ENTRY_IMPORT]==[g[0]for g in groups]
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);ins=list(md.disasm(code,base+0x1000));assert sum(i.size for i in ins)==len(code)
assert not any(any(x in i.mnemonic for x in ['cmpxchg','xadd','bswap','cmov','cpuid'])for i in ins)
def test(loadfail=None,exportfail=None,hrfail=None,olefail=False,keyfail=None,filefail=False):
 uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(base,0x4000);uc.mem_map(0x200000,0x10000);uc.mem_map(0x300000,0x1000)
 uc.mem_write(base+0x1000,code);uc.mem_write(base+0x2000,bytes(data));uc.reg_write(UC_X86_REG_ESP,0x20ff00)
 names={v:k for k,v in thunks.items()};names.update({0x300800+n*0x20:'register'+str(n)for n in range(len(targets))})
 if shellmode:names[0x300a00]='java'
 for name,ptr in iat.items():uc.mem_write(ptr,struct.pack('<I',thunks[name]))
 logs=[];disabled=[];exitcodes=[];restored=[];launched=[];queried=[];javaruns=[]
 def string(ptr):
  r=b''
  while (c:=bytes(uc.mem_read(ptr,1)))!=b'\0':r+=c;ptr+=1
  return r.decode()
 counts={'CreateFileA':7,'OleInitialize':1,'OleUninitialize':0,'LoadLibraryA':1,'GetProcAddress':2,'GetLastError':0,'FreeLibrary':1,'WriteFile':5,'FlushFileBuffers':1,'CloseHandle':1,'ExitProcess':1,'WritePrivateProfileStringA':4}
 counts.update(WinExec=2,LoadLibraryExA=3,RegOpenKeyA=3,RegQueryValueExA=6,RegCloseKey=1,java=4)
 def hook(u,address,size,arg):
  if address not in names:return
  name=names[address];sp=u.reg_read(UC_X86_REG_ESP);ret=struct.unpack('<I',u.mem_read(sp,4))[0]
  argc=0 if name.startswith('register')else counts[name];args=struct.unpack('<'+'I'*argc,u.mem_read(sp+4,argc*4))if argc else []
  result=1
  if name=='CreateFileA':assert string(args[0])==r'C:\REGFIX.BIN';result=0xffffffff if filefail else 17
  elif name=='OleInitialize':result=0x80004005 if olefail else 0
  elif name in ['LoadLibraryA','LoadLibraryExA']:
   if name=='LoadLibraryExA':assert args[1:]==(0,8)
   idx=targets.index(string(args[0]));result=0 if idx==loadfail else 0x700000+idx
  elif name=='GetProcAddress':
   if shellmode and string(args[1])=='JavaPkgMgr_Install':assert args[0]==0x700005;result=0x300a00
   else:assert string(args[1])=='DllRegisterServer';idx=args[0]-0x700000;result=0 if idx==exportfail else 0x300800+idx*0x20
  elif name=='GetLastError':result=126
  elif name.startswith('register'):result=0x80004005 if int(name[-1])==hrfail else 0
  elif name=='WriteFile':assert args[0]==17 and args[2]==72;logs.append(bytes(u.mem_read(args[1],72)));u.mem_write(args[3],struct.pack('<I',72))
  elif name=='WritePrivateProfileStringA':
   if shellmode and string(args[0])=='boot':assert [string(x)for x in args]==['boot','shell','Explorer.exe',r'C:\WINDOWS\SYSTEM.INI'];restored.append(True)
   else:assert [string(x)for x in args]==['windows','run','',r'C:\WINDOWS\WIN.INI'];disabled.append(True)
  elif name=='WinExec':assert string(args[0])=='Explorer.exe'and args[1]==1;launched.append(True);result=33
  elif name=='java':assert args[0]==0 and args[1]==base and args[3]==1;javaruns.append(string(args[2]));result=0xdeadbeef
  elif name=='RegOpenKeyA':
   assert args[0]==0x80000002;idx=namespacetext.index(string(args[1]));queried.append(idx);result=2 if idx==keyfail else 0;u.mem_write(args[2],struct.pack('<I',0x700100+idx))
  elif name=='RegQueryValueExA':assert string(args[1])=='Path';u.mem_write(args[3],struct.pack('<I',1));u.mem_write(args[4],br'C:\WINDOWS\JAVA\PACKAGES\TEST.ZIP'+b'\0');u.mem_write(args[5],struct.pack('<I',34));result=0
  elif name=='ExitProcess':exitcodes.append(args[0]);u.emu_stop();return
  u.reg_write(UC_X86_REG_EAX,result);u.reg_write(UC_X86_REG_ECX,0x12345678);u.reg_write(UC_X86_REG_EDX,0x87654321)
  u.reg_write(UC_X86_REG_ESP,sp+4+argc*4);u.reg_write(UC_X86_REG_EIP,ret)
 uc.hook_add(UC_HOOK_CODE,hook);uc.emu_start(base+0x1000,base+0x4000,count=5000)
 if filefail:
  assert exitcodes==[99]and not logs and restored==[True]and launched==[True]and disabled==[True];return 0
 expected=int(any(x is not None for x in [loadfail,exportfail,hrfail,keyfail])or olefail)
 assert exitcodes==[expected] and bool(disabled)==(shellmode or expected==0)
 if shellmode:
  assert restored==[True]and launched==[True]
  if not any(x is not None for x in [loadfail,exportfail,hrfail])and not olefail:
   assert javaruns==[a for _,a,_ in javacases]and queried==list(range(6))
 assert struct.unpack_from('<II',logs[-1],64)==(9,expected)
 if not olefail:
  for idx in range(len(targets)):
   stages=[struct.unpack_from('<II',r,64)for r in logs if r[:64].split(b'\0')[0].decode()==targets[idx]]
   expect=4 if idx==loadfail else 5 if idx==exportfail else 3
   assert stages[-1][0]==expect and stages[0][0]==0
 return len(logs)
cases=[{}, {'loadfail':0},{'loadfail':2},{'exportfail':1},{'hrfail':0},{'hrfail':2},{'hrfail':3},{'hrfail':4},{'olefail':True}]
if shellmode:cases.extend([{'hrfail':5},{'loadfail':5},{'exportfail':5},{'keyfail':0},{'keyfail':5},{'filefail':True}])
for case in cases:test(**case)
(out/'REGFIX.EXE').write_bytes(binary)
report={'file_size':len(binary),'code_size':len(code),'flow_tests':len(cases),'target_dlls':targets,'log':'C:\\REGFIX.BIN','record_layout':'64-byte null-terminated ASCII path, uint32 stage, uint32 result; stages 0=start,1=loaded,2=calling,3=HRESULT,4=load failure,5=export failure,9=complete',
 'startup':'WIN.INI windows/run=C:\\REGFIX.EXE; resets run to empty only after all registrations return S_OK',
 'sha256':hashlib.sha256(binary).hexdigest(),'reference':'https://learn.microsoft.com/en-us/windows/win32/api/olectl/nf-olectl-dllregisterserver'}
(out/'probe-build.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if shellmode:
 report.update(java_callbacks='Sequential XMLDSO4 and DAJAVA after all COM registrations return S_OK; callback return is not interpreted as HRESULT',java_namespaces_verified=namespacetext,record_layout=report['record_layout']+'; Java stages 10=calling,11=returned (no HRESULT),12=namespace Path validation result',startup='Temporary SYSTEM.INI shell=C:\\REGFIX.EXE; restores Explorer.exe and clears WIN.INI run after logging, then launches Explorer')
 (out/'probe-build.json').write_text(json.dumps(report,indent=2));print('Java shell repair mode, six namespaces verified.')
