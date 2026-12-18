"""Existing twelve graphics phases with the qualified216-move cursor phase6."""
from pathlib import Path
import sys,ast
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
I=E/'integration-round1'
sys.path.insert(0,str(B/'source'));sys.path.insert(0,str(D/'source'))
s=(D/'source/generated_pixel_builder.py').read_text().replace('r10d-session','r10e-admission/integration-round1')
# All buffers remain disjoint: extended recordsB040..BE00, cursorC000..E940,
# scalar oracle10000..18000, signed run identity3C0..3DF.
tree=ast.parse((E/'source/build_cursor_probe.py').read_text())
cursor=next(n.value.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='new' for t in n.targets))
cursor=cursor[:cursor.index('  elif phase==99:')].replace('  if phase==1:','  elif phase==6:',1)
needle="      code +=[f'push dword ptr [{slot+8}]'";assert needle in cursor
cursor=cursor.replace(needle,"      code +=[f'mov dword ptr [{d+0x3a0}],{(6<<24)|(k*72+repeat*9+points.index((x,y))+1)}']\n"+needle,1)
a=s.index('  elif phase==6:');b=s.index('  elif phase==7:',a);s=s[:a]+cursor+'\n'+s[b:]
needle='ib=bytearray(8192)';assert needle in s
s=s.replace(needle,"imports['KERNEL32.dll']+=['GetModuleHandleA'];imports['USER32.dll']+=['RegisterClassA','UnregisterClassA','DefWindowProcA','CreateCursor','CreateIconIndirect','DestroyCursor','SetCursor','PeekMessageA','DispatchMessageA'];imports['GDI32.dll']+=['CreateBitmap'];"+needle,1)
s=s.replace("f'begin_{phase}:',call('GetTickCount')","f'begin_{phase}:',f'mov dword ptr [{d+0x3a0}],{phase<<24}',call('GetTickCount')",1)
needle="'forever:',f'inc dword ptr [{d+0x3e0}]','push 100'";assert needle in s
s=s.replace(needle,"'forever:',f'inc dword ptr [{d+0x3e0}]',f'cmp dword ptr [{d+16}],13','je native_shutdown','push 100'",1)
needle='code+=EXT.helpers(d,call,hdc);';assert needle in s
s=s.replace(needle,"code+=['native_shutdown:',f'mov dword ptr [{d+16}],0',f'mov dword ptr [{d+12}],14','push 0','push 1',call('ExitWindowsEx'),f'mov [{d+0xba4}],eax',call('GetLastError'),f'mov [{d+0xba8}],eax','shutdown_wait:','push 100',call('Sleep'),'jmp shutdown_wait'];"+needle,1)
dest=I/'source/generated_fe_guest.py';dest.write_text(s,encoding='utf-8')
exec(compile(s,str(dest),'exec'),{'__name__':'__main__','__file__':str(dest)})
write('integration-round1/guest-expanded-pixels/contract.json',{'source_sha256':sha(D/'source/generated_pixel_builder.py'),'cursor_source_sha256':sha(E/'source/build_cursor_probe.py'),'all12phases':True,'phase6_moves':216,'cursor_cases':3,'native_shutdown':True,'fresh_UID_required':True,'per_move_measurement_key':hex(6<<24)+' | ordinal1..216','no_internal_DIBENG_calls':True,'no_Windows_module_edits':True})
