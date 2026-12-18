"""Only our BENCH program is changed; native installer and DLL IATs are untouched."""
from common import *
import sys
sys.path.insert(0,str(B/'source'));sys.path.insert(1,str(D/'source'))
from api_targets import TARGETS
PREREG='--register-inf' in sys.argv
DURABLE='--durable-install' in sys.argv;variant='guest-me-durable' if DURABLE else 'guest-me-trace';TARGETS=list(TARGETS)
if DURABLE:
 assert PREREG
 TARGETS +=[('ADVAPI32.dll','RegFlushKey',1,-1,-1,-1),('KERNEL32.dll','FlushFileBuffers',1,-1,-1,-1)]
s=(D/'source/generated_class_retry.py').read_text().replace(str(D),str(O)).replace('r10d-session','r10e-admission').replace('guest-class-retry',variant)
s=s.replace("'GetLastError','WriteFile'","'GetLastError','WriteFile','GetModuleHandleA','GetProcAddress','SetLastError'")
s=s.replace(r'C:\R10DC.DRV',r'C:\R10E.DRV').replace(r'C:\R10DC.CS8',r'C:\R10E.CS8').replace(r'C:\R10DCLAS.LOG',r'C:\R10EINST.LOG')
needle=" insert=code.index('push 10000');code[insert:insert]=pre";assert needle in s
inject=r'''
 # Report actual resolved public API addresses and pause before DIF_INSTALLDEVICE.
 setup=[];strat=0x4000
 for apiid,(dll,name,argc,sa,sb,oa) in enumerate(TARGETS):
  def apistr(value):
   global_unused=0
   return value
  dr=dll.encode()+b'\0';nr=name.encode()+b'\0';da=d+strat;db[strat:strat+len(dr)]=dr;strat+=len(dr);na=d+strat;db[strat:strat+len(nr)]=nr;strat+=len(nr)
  setup +=[f'push {da}',call('GetModuleHandleA'),f'push {na}','push eax',call('GetProcAddress'),f'mov [{d+0x400+apiid*4}],eax']
 assert strat<0x5000
 probe=b'C:\\R10E-NOFILE.TEST\0';db[0x560:0x560+len(probe)]=probe
 pause=[f'mov dword ptr [{d+12}],90','api_trace_wait:',f'inc dword ptr [{d+0x3e0}]',f'cmp dword ptr [{d+16}],90','je api_trace_continue','push 20',call('Sleep'),'jmp api_trace_wait','api_trace_continue:',call('GetLastError'),f'mov [{d+0x548}],eax',f'push {d+0x560}',call('GetFileAttributesA'),f'mov [{d+0x540}],eax',call('GetLastError'),f'mov [{d+0x544}],eax',f'push dword ptr [{d+0x548}]',call('SetLastError')]
 if PREREG:
  assert TARGETS[26][1]=='SetupCopyOEMInfA'
  pause +=[f'mov dword ptr [{d+332}],8','push 0',f'push {d+0x554}','push 260',f'push {d+0x900}','push 8','push 1','push 0',f'push {inf}',f'call dword ptr [{d+0x400+26*4}]',f'mov [{d+0x54c}],eax',call('GetLastError'),f'mov [{d+0x550}],eax',f'cmp dword ptr [{d+0x54c}],0','jne prereg_ok','cmp eax,80','je prereg_ok','jmp driver_install_failed','prereg_ok:',f'push dword ptr [{d+0x548}]',call('SetLastError'),f'mov dword ptr [{d+332}],7']
 at=pre.index('push 2',pre.index('stage_ok_5:')) if False else -1
 # Place the boundary immediately before the only class-installer call.
 callat=pre.index(call('SetupDiCallClassInstaller'));assert pre[callat-3:callat]==[f'push {device}',f'push dword ptr [{devset}]','push 2']
 pre[callat-3:callat-3]=setup+pause
 if DURABLE:
  durable=[f'mov dword ptr [{d+332}],9','push 0','push 0x80','push 3','push 0','push 3','push 0xc0000000',f'push {d+0x900}',call('CreateFileA'),f'mov [{d+0xb90}],eax','cmp eax,-1','jne durable_inf_open','jmp driver_install_failed','durable_inf_open:',f'mov dword ptr [{d+332}],10',f'push dword ptr [{d+0xb90}]',call('FlushFileBuffers'),f'mov [{d+0xb98}],eax','test eax,eax','jnz durable_inf_flushed',call('GetLastError'),f'mov [{d+0xb94}],eax',f'push dword ptr [{d+0xb90}]',call('CloseHandle'),f'push dword ptr [{d+0xb94}]',call('SetLastError'),'jmp driver_install_failed','durable_inf_flushed:',f'push dword ptr [{d+0xb90}]',call('CloseHandle'),f'mov dword ptr [{d+332}],11','push 0x80000002',call('RegFlushKey'),f'mov [{d+0xb9c}],eax','test eax,eax','jz durable_registry_flushed','push eax',call('SetLastError'),'jmp driver_install_failed','durable_registry_flushed:',f'mov dword ptr [{d+332}],7']
  after=pre.index('stage_ok_6:')+1;pre[after:after]=durable
'''
s=s.replace(needle,inject+'\n'+needle,1)
if DURABLE:
 s=s.replace(r'C:\R10E.DRV',r'C:\R10EF.DRV').replace(r'C:\R10E.CS8',r'C:\R10EF.CS8').replace(r'C:\R10EINST.LOG',r'C:\R10EF.LOG')
 # Preserve the unexecuted predecessor by content before refining its protocol.
 for previous in [O/'guest-me-durable/BENCH.EXE',O/'source/generated_me_durable.py']:
  if previous.exists():
   data=previous.read_bytes();digest=hashlib.sha256(data).hexdigest();archive=O/'instrumentation/me-durable-prelaunch'/(digest+'.zlib');archive.parent.mkdir(parents=True,exist_ok=True)
   if not archive.exists():archive.write_bytes(zlib.compress(data,9))
   assert zlib.decompress(archive.read_bytes())==data
 # Flush our log before closing it. Flush the marker before asking for reboot.
 s=s.replace("f'push dword ptr [{d+328}]',call('CloseHandle')","f'push dword ptr [{d+328}]',call('FlushFileBuffers'),f'push dword ptr [{d+328}]',call('CloseHandle')",1)
 needle="'push eax',call('CloseHandle'),f'mov dword ptr [{d+12}],99'";assert needle in s
 s=s.replace(needle,"f'mov [{d+0xba0}],eax','push eax',call('FlushFileBuffers'),f'mov [{d+0xba4}],eax',f'push dword ptr [{d+0xba0}]',call('CloseHandle'),f'mov dword ptr [{d+12}],99'",1)
dest=O/('source/generated_me_durable.py' if DURABLE else 'source/generated_me_trace.py');dest.write_text(s,encoding='utf-8');ns={'__name__':'__main__','__file__':str(dest),'TARGETS':TARGETS,'PREREG':PREREG,'DURABLE':DURABLE};exec(compile(s,str(dest),'exec'),ns)
write(variant+'/api-targets.json',{'table_guest_VA':0x412000+0x400,'table_mailbox_offset':0x400,'count':len(TARGETS),'targets':[{'id':n,'DLL':a,'name':b,'argc':c,'string_args':[d,e],'out_arg':f} for n,(a,b,c,d,e,f) in enumerate(TARGETS)],'pause_phase':90,'native_INF_preregistration':PREREG,'durable_native_flush':DURABLE,'no_Windows_hooks_or_IAT_modification':True})
