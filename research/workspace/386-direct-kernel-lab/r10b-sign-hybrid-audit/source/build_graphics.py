from lab import *
s=(BASE/'source/build_windows_workload_r4.py').read_text(encoding='utf-8').replace("O=P/'r10-performance-integration'",'O=Path('+repr(str(O))+')').replace("guest=O/'guest-r4'","guest=O/'guest'")
s=s.replace("['Sleep','GetTickCount','VirtualLock']","['Sleep','GetTickCount','VirtualLock','GetFileAttributesA','CreateFileA','CloseHandle','WinExec']").replace("'USER32.dll':['GetDC'","'ADVAPI32.dll':['RegCreateKeyExA','RegSetValueExA','RegFlushKey','RegCloseKey'],'USER32.dll':['ExitWindowsEx','FindWindowA','FindWindowExA','SendMessageA','SetWindowPos','GetDC'").replace("'GDI32.dll':['PatBlt'","'GDI32.dll':['GetDeviceCaps','PatBlt'")
s=s.replace('for phase in range(1,7):','for phase in range(1,9):').replace('  else:\n   count=60;','  elif phase==6:\n   count=60;').replace("f'mov dword ptr [{d+12}],7'","f'mov dword ptr [{d+12}],9'")
pre=r'''
 cursor_data=0x600
 def string(value):
  nonlocal_dummy=None
  global_unused=0
  return value
 strings={};data_at=0x600
 def cstring(value):
  nonlocal data_at
  if value in strings:return strings[value]
  raw=value.encode('ascii')+bytes([0]);at=data_at;db[at:at+len(raw)]=raw;data_at+=len(raw);assert data_at<0x1000;strings[value]=d+at;return d+at
 marker=cstring(r'C:\R10B.VGA');notepad=cstring(r'notepad.exe C:\R10B.TXT');mine=cstring('winmine.exe');notetitle=cstring('R10B - Notepad');minetitle=cstring('Minesweeper');editclass=cstring('Edit');key=d+300
 pre=[f'push {marker}',call('GetFileAttributesA'),'cmp eax,-1','jne driver_configured']
 configurations=[(0x80000002,r'System\CurrentControlSet\Services\Class\Display\0000',{'Ver':'4.0','DevLoader':'*vdd','DriverDesc':'Cirrus Logic ISA profiling','InfPath':'dxcirrus.inf','InfSection':'Cirrus'}),(0x80000002,r'System\CurrentControlSet\Services\Class\Display\0000\DEFAULT',{'Mode':'8,640,480','drv':'cirrus.drv','vdd':'*vdd,*vflatd','minivdd':'cirrus.vxd'}),(0x80000002,r'System\CurrentControlSet\Services\Class\Display\0000\MODES\8\640,480',{'':'60,75'}),(0x80000005,r'Display\Settings',{'BitsPerPixel':'8','Resolution':'640,480'})]
 for n,(hive,path,values)in enumerate(configurations):
  pre+=['push 0',f'push {key}','push 0','push 0xf003f','push 0','push 0','push 0',f'push {cstring(path)}',f'push {hive}',call('RegCreateKeyExA'),'test eax,eax',f'jz regopen_{n}',f'inc dword ptr [{d+24}]',f'jmp regdone_{n}',f'regopen_{n}:']
  for j,(name,value)in enumerate(values.items()):
   pre+=[f'push {len(value)+1}',f'push {cstring(value)}','push 1','push 0',f'push {cstring(name)}',f'push dword ptr [{key}]',call('RegSetValueExA'),'test eax,eax',f'jz regvalue_{n}_{j}',f'inc dword ptr [{d+24}]',f'regvalue_{n}_{j}:']
  pre+=[f'push dword ptr [{key}]',call('RegFlushKey'),f'push dword ptr [{key}]',call('RegCloseKey'),f'regdone_{n}:']
 pre+=['push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {marker}',call('CreateFileA'),'push eax',call('CloseHandle'),f'mov dword ptr [{d+12}],99','push 0','push 2',call('ExitWindowsEx'),'wait_reboot:','push 100',call('Sleep'),'jmp wait_reboot','driver_configured:']
 insert=code.index('push 10000');code[insert:insert]=pre
 for cap,at in [(12,32),(8,36),(10,40)]:code +=[f'push {cap}',f'push dword ptr [{hdc}]',call('GetDeviceCaps'),f'mov [{d+at}],eax']
'''
# cstring emits actual NUL bytes in the PE data, not a backslash+n sequence.
s=s.replace(' for phase in range(1,9):',pre+'\n for phase in range(1,9):')
extra=r'''
  elif phase==7:
   count=20;code+=['push 1',f'push {notepad}',call('WinExec'),'push 2000',call('Sleep'),f'push {notetitle}','push 0',call('FindWindowA'),f'mov [{font}],eax','test eax,eax','jnz note_found',f'inc dword ptr [{d+24}]','jmp note_done','note_found:','push 0',f'push {editclass}','push 0','push eax',call('FindWindowExA'),f'mov [{oldfont}],eax',f'mov ebx,{count}',loop+':','push 0','push 220','push 400','push 40','mov eax,ebx','and eax,31','add eax,20','push eax','push 0',f'push dword ptr [{font}]',call('SetWindowPos'),'push 12','push 0','push 0xb6',f'push dword ptr [{oldfont}]',call('SendMessageA'),'push 30',call('Sleep'),'dec ebx',f'jnz {loop}','push 0','push 0','push 0x10',f'push dword ptr [{font}]',call('SendMessageA'),'note_done:',f'mov dword ptr [{rec+8}],{count}']
  else:
   count=12;code+=['push 1',f'push {mine}',call('WinExec'),'push 2000',call('Sleep'),f'push {minetitle}','push 0',call('FindWindowA'),f'mov [{font}],eax','test eax,eax','jnz mine_found',f'inc dword ptr [{d+24}]','jmp mine_done','mine_found:',f'mov ebx,{count}',loop+':','push 0x480010','push 1','push 0x201',f'push dword ptr [{font}]',call('SendMessageA'),'push 0x480010','push 0','push 0x202',f'push dword ptr [{font}]',call('SendMessageA'),'push 40',call('Sleep'),'dec ebx',f'jnz {loop}','push 0','push 0','push 0x10',f'push dword ptr [{font}]',call('SendMessageA'),'mine_done:',f'mov dword ptr [{rec+8}],{count}']
'''
needle="  code +=[call('GetTickCount')";assert needle in s;s=s.replace(needle,extra+'\n'+needle)
# Use a supported 16-bpp source bitmap instead of R10's failed 32-bpp phase.
s=s.replace('bpp={2:24,3:32,4:8}','bpp={2:24,3:16,4:8}')
(O/'source/generated_graphics_builder.py').write_text(s,encoding='utf-8');exec(compile(s,'R10b-graphics-workload','exec'),dict(__name__='__main__',__file__=__file__))
