from lab import *
s=(O/'source/generated_setupapi_builder.py').read_text(encoding='utf-8')
s=s.replace("'USER32.dll':['ExitWindowsEx'","'USER32.dll':['EnumDisplaySettingsA','ChangeDisplaySettingsA','ExitWindowsEx'")
needle=" for cap,at in [(12,32),(8,36),(10,40),(14,44)]:"
assert needle in s
extra=r'''
 dm=d+0x3300;mode_marker=cstring(r'C:\R10B.CS8');mode_log=cstring(r'C:\R10MODE.LOG')
 struct.pack_into('<H',db,0x3300+36,156)
 modecode=[f'push {mode_marker}',call('GetFileAttributesA'),'cmp eax,-1','jne mode8_configured','push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {mode_marker}',call('CreateFileA'),'push eax',call('CloseHandle'),f'push {dm}','push -1','push 0',call('EnumDisplaySettingsA'),f'mov [{d+360}],eax',f'mov dword ptr [{dm+40}],0x001c0000',f'mov dword ptr [{dm+104}],8',f'mov dword ptr [{dm+108}],640',f'mov dword ptr [{dm+112}],480','push 1',f'push {dm}',call('ChangeDisplaySettingsA'),f'mov [{d+364}],eax','push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {mode_log}',call('CreateFileA'),f'mov [{d+368}],eax','push 0',f'push {d+372}','push 8',f'push {d+360}','push eax',call('WriteFile'),f'push dword ptr [{d+368}]',call('CloseHandle'),f'cmp dword ptr [{d+364}],1','jne mode8_configured','push 0','push 2',call('ExitWindowsEx'),'mode8_reboot:','push 100',call('Sleep'),'jmp mode8_reboot','mode8_configured:']
 at=code.index('push 10000');code[at:at]=modecode
'''
s=s.replace(needle,extra+'\n'+needle,1).replace("guest=O/'guest-setupapi'","guest=O/'guest-mode8'")
(O/'source/generated_mode8_builder.py').write_text(s,encoding='utf-8');exec(compile(s,'R10b-display-mode-API','exec'),dict(__name__='__main__',__file__=__file__))
