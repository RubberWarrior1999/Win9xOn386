"""Build only a tiny private guest diagnostic; no image or VM operation."""
from pathlib import Path
import sys,os,json,hashlib,subprocess,secrets,ctypes,datetime
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent
sys.path[:0]=[str(E/'source'),str(P/'r10b-sign-hybrid-audit/source')]
from resources import require
from checkpoint_view import fat_view
from vm_support import fat_class
from graphics_template_inventory import pefile
require('system-only-i386-probe-build',10_000_000)
out=N/'guest-system-r1';out.mkdir(exist_ok=True);assert not(out/'build.json').exists()
tool=D/'86box-ezra-local/deps/ucrt64/bin';env=dict(os.environ,PATH=str(tool)+';'+os.environ.get('PATH',''))
ctypes.windll.kernel32.SetErrorMode(3)
def sha(b):return hashlib.sha256(b).hexdigest()
def run(args,name):
 p=subprocess.run([str(a) for a in args],env=env,capture_output=True)
 (out/name).write_bytes(p.stdout+p.stderr)
 assert p.returncode==0,(name,p.returncode,p.stderr.decode(errors='replace')[-5000:])
 return p.stdout.decode()
uid=secrets.token_bytes(16)
(out/'run_identity.h').write_text('#define RUN_ID_BYTES {'+','.join(map(str,uid))+'}\n',newline='\n')
src=out/'system_probe.c';src.write_bytes((N/'source/system_probe.c').read_bytes())
flags=['-m32','-march=i386','-mno-sse','-mno-mmx','-O2','-ffreestanding','-fno-builtin','-fno-stack-protector','-fno-asynchronous-unwind-tables','-fno-unwind-tables']
obj=out/'system.obj';run([tool/'gcc.exe',*flags,'-c',src,'-o',obj],'compile.log')
symbols=[l.split()[-1] for l in run([tool/'nm.exe','-u',obj],'undefined.txt').splitlines()]
assert all(s.startswith('__imp__') for s in symbols),symbols
remaining={s[7:] for s in symbols};providers={};libs=[];files={}
for system,case in [('98fe',E/'windows/fe-cursor-2'),('me',E/'windows/me-graphics-8')]:
 f=fat_class()(case/'disk.img') if (case/'disk.img').exists() else fat_view(case)
 try:files[system]={m:f.read('WINDOWS/SYSTEM/'+m) for m in ['KERNEL32.DLL','USER32.DLL','GDI32.DLL']}
 finally:f.close()
for module in ['KERNEL32.DLL','USER32.DLL','GDI32.DLL']:
 exports={}
 for system in files:
  raw=files[system][module];pe=pefile.PE(data=raw)
  exports[system]={e.name.decode() for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if e.name};pe.close()
 common=exports['98fe']&exports['me'];matched=sorted(s for s in remaining if s.split('@')[0] in common);remaining.difference_update(matched)
 definition=out/(module+'.def');definition.write_text('LIBRARY '+module+'\nEXPORTS\n'+'\n'.join(matched)+'\n')
 lib=out/(module+'.a');run([tool/'dlltool.exe','-m','i386','--as-flags=--32','-k','-d',definition,'-l',lib,'-D',module],module+'-link.log');libs.append(lib)
 providers[module]={'imports':matched,'provider_SHA256':{s:sha(files[s][module]) for s in files}}
assert not remaining,remaining
exe=out/'R10EUX.EXE'
run([tool/'gcc.exe',*flags,'-nostdlib','-Wl,--entry,_entry@0','-Wl,--subsystem,windows','-Wl,--image-base,0x400000','-Wl,--disable-dynamicbase,--disable-nxcompat','-Wl,--major-subsystem-version,4,--minor-subsystem-version,0,--major-os-version,4',obj,*libs,'-o',exe],'link.log')
names=run([tool/'nm.exe','--numeric-sort',exe],'symbols.txt')
interesting={l.split()[-1]:int(l.split()[0],16) for l in names.splitlines() if len(l.split())==3 and l.split()[-1] in ['_S','_J','_identity','_counter','_entry@0','_fault_filter@4','_worker@4']}
pe=pefile.PE(str(exe));assert pe.FILE_HEADER.Machine==0x14c and pe.OPTIONAL_HEADER.MajorSubsystemVersion==4
assert pe.OPTIONAL_HEADER.ImageBase==0x400000
imports={d.dll.decode():[i.name.decode() for i in d.imports] for d in pe.DIRECTORY_ENTRY_IMPORT}
assert set(imports)<=set(providers)
assert exe.read_bytes().count(uid)==1
assert interesting['_S']%4096==0
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'UID':uid.hex(),
 'source_SHA256':sha(src.read_bytes()),'compiler_SHA256':sha((tool/'gcc.exe').read_bytes()),
 'exe_SHA256':sha(exe.read_bytes()),'exe_bytes':exe.stat().st_size,'symbols':interesting,
 'imports':imports,'actual_provider_checks':providers,'CPU':'i386 without SSE/MMX','CRT':False,
 'phases':['basic CPU/display/Interlocked resident dispatch snapshot','320 serial Interlocked calls',
  '256 two-thread ExchangeAdd results and uniqueness','VirtualAlloc/Protect/Query/Free',
  '256KiB file copy and exact readback/directory enumeration','Notepad/Calculator/Paint native launch and own PID close',
  'offscreen GDI compatible bitmap fill/readback/text extent','idle','expected read-only CAS child AV, recorded without repair',
  'resource snapshot','unique persistent reboot marker','journal flush','resource snapshot','native reboot',
  'reboot/persistence verification','native shutdown'],
 'mailbox':'preserved W9XPR10 version1; runtime seal and heartbeat; no child seals',
 'new_disk_images':0,'VM_started':False,'Windows_patched':False,'ISO_modified':False,
 'runtime_results_pending':True,'not_a_performance_or_stability_claim':True}
(out/'build.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'bytes':result['exe_bytes'],'UID':uid.hex(),'symbols':interesting,'imports':sum(map(len,imports.values()))}))
