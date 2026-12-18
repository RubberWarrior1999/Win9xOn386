"""Freestanding i386 test. Imports checked against real FE and Me providers."""
from pathlib import Path
import sys,subprocess,secrets,ctypes,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import pefile
from checkpoint_view import fat_view
from vm_support import fat_class
I=E/'integration-round1';variant=sys.argv[1]if len(sys.argv)>1 else'dx';assert variant in['dx','ui-r2','ui-r3','ui-r4','fe-dx'];out=I/('guest-explorer-'+variant);out.mkdir(exist_ok=True)
assert not(out/'build.json').exists()
require('R10e-native-Explorer-DirectX-test-build',15_000_000)
uid=secrets.token_bytes(16);header='#define RUN_ID_BYTES {'+','.join(str(x)for x in uid)+'}\n'
if variant.startswith('ui-'):header+='#define PERSIST_FILE "C:\\\\R10EP2.DAT"\n#define LOG_FIRST_FILE "C:\\\\R10U21.BIN"\n#define LOG_SECOND_FILE "C:\\\\R10U22.BIN"\n'
if variant=='ui-r4':header=header.replace('R10EP2','R10EP3').replace('R10U21','R10U31').replace('R10U22','R10U32')
(out/'run_identity.h').write_text(header)
bin=P.parent/'86box-ezra-local/deps/ucrt64/bin';env=dict(os.environ,PATH=str(bin)+';'+os.environ.get('PATH',''));ctypes.windll.kernel32.SetErrorMode(3)
def run(args,name):
 p=subprocess.run([str(a)for a in args],env=env,capture_output=True);(out/name).write_bytes(p.stdout+p.stderr);assert p.returncode==0,p.stderr.decode(errors='replace')[-6000:];return p.stdout.decode()
flags=['-m32','-march=i386','-mno-sse','-mno-mmx','-O2','-ffreestanding','-fno-builtin','-fno-stack-protector','-fno-asynchronous-unwind-tables','-fno-unwind-tables']
src=out/'explorer_dx.c';src.write_bytes((I/'source'/('explorer_ui_r4.c'if variant=='ui-r4'else'explorer_ui_r2.c'if variant.startswith('ui-')else'directx_fe.c'if variant=='fe-dx'else'explorer_dx.c')).read_bytes());obj=out/'guest.obj';run([bin/'gcc.exe']+flags+['-c',src,'-o',obj],'compile.log')
symbols=[line.split()[-1]for line in run([bin/'nm.exe','-u',obj],'undefined.txt').splitlines()];assert all(s.startswith('__imp__')for s in symbols),symbols
remaining={s[7:]for s in symbols};providers={};libraries=[]
files={}
for system,case in [('98fe',E/'windows/fe-cursor-2'),('me',E/'windows/me-graphics-8')]:
 f=fat_class()(case/'disk.img')if(case/'disk.img').exists()else fat_view(case)
 try:
  files[system]={name:f.read('WINDOWS/SYSTEM/'+name)for name in ['KERNEL32.DLL','USER32.DLL','GDI32.DLL','ADVAPI32.DLL']}
 finally:f.close()
for module in ['KERNEL32.DLL','USER32.DLL','GDI32.DLL','ADVAPI32.DLL']:
 all_exports={}
 for system in files:
  raw=files[system][module];p=pefile.PE(data=raw);all_exports[system]={e.name.decode()for e in p.DIRECTORY_ENTRY_EXPORT.symbols if e.name};p.close()
 common=all_exports['98fe']&all_exports['me'];matched=sorted(x for x in remaining if x.split('@')[0]in common);remaining.difference_update(matched)
 definition=out/(module+'.def');definition.write_text('LIBRARY '+module+'\nEXPORTS\n'+'\n'.join(matched)+'\n');lib=out/(module+'.a');run([bin/'dlltool.exe','-m','i386','--as-flags=--32','-k','-d',definition,'-l',lib,'-D',module],module+'-link.log');libraries.append(lib)
 providers[module]={'imports':matched,'provider_sha256':{s:hashlib.sha256(files[s][module]).hexdigest()for s in files}}
assert not remaining,remaining
exe=out/'R10EUX.EXE';run([bin/'gcc.exe']+flags+['-nostdlib','-Wl,--entry,_entry@0','-Wl,--subsystem,windows','-Wl,--image-base,0x400000','-Wl,--disable-dynamicbase,--disable-nxcompat','-Wl,--major-subsystem-version,4,--minor-subsystem-version,0,--major-os-version,4',obj]+libraries+['-o',exe],'link.log')
p=pefile.PE(str(exe));assert p.FILE_HEADER.Machine==0x14c;assert p.OPTIONAL_HEADER.MajorSubsystemVersion==4
write('integration-round1/'+out.name+'/build.json',{'UID':uid.hex(),'source_sha256':sha(src),'exe_sha256':sha(exe),'bytes':exe.stat().st_size,'imports':providers,'CPU':'i386, no MMX/SSE','CRT':False,'program_type':'Private diagnostics, no Windows binary patch','variant':variant,'phases':['Explorer desktop and Start menu','Notepad,Minesweeper,file browser,cursor,scroll,repaint','Native DirectDraw/DirectSound/DirectInput probes'if variant=='dx'else'Primary presentation with contrasting fills; earlier memory/Sound/Input results not repeated','Native reboot on first boot and native shutdown on second'],'persistent_file_bytes':16384,'runtime_results_not_yet_obtained':True})
print('Built native guest',exe.stat().st_size,'bytes UID',uid.hex(),flush=True)
