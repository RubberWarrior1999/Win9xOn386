from lab import *
s=(O/'source/generated_graphics_builder.py').read_text(encoding='utf-8')
s=s.replace("'ADVAPI32.dll':", "'SETUPAPI.dll':['SetupDiGetClassDevsA','SetupDiEnumDeviceInfo','SetupDiSetDeviceRegistryPropertyA','SetupDiGetDeviceInstallParamsA','SetupDiSetDeviceInstallParamsA','SetupDiBuildDriverInfoList','SetupDiSelectBestCompatDrv','SetupDiCallClassInstaller','SetupDiDestroyDeviceInfoList'],'ADVAPI32.dll':")
s=s.replace("'WinExec']","'WinExec','GetLastError','WriteFile']")
a=s.index(' configurations=[');b=s.index(" pre+=['push 0','push 0x80'",a)
replacement=r'''
 guid=d+0x3000;device=d+0x3020;params=d+0x3060;hwid=d+0x3200;devset=d+324
 db[0x3000:0x3010]=bytes.fromhex('68e9364d25e3ce11bfc108002be10318');struct.pack_into('<I',db,0x3020,28);struct.pack_into('<I',db,0x3060,296);db[0x3200:0x320a]=b'*PNP0905'+bytes(2)
 inf=cstring(r'C:CIRRUS.INF');logfile=cstring(r'C:R10INST.LOG')
 pre+=['push 2','push 0','push 0',f'push {guid}',call('SetupDiGetClassDevsA'),f'mov [{devset}],eax','cmp eax,-1','jne set_ok','jmp driver_install_failed','set_ok:']
 calls=[('SetupDiEnumDeviceInfo',[f'push {device}','push 0',f'push dword ptr [{devset}]']),('SetupDiSetDeviceRegistryPropertyA',['push 10',f'push {hwid}','push 1',f'push {device}',f'push dword ptr [{devset}]']),('SetupDiGetDeviceInstallParamsA',[f'push {params}',f'push {device}',f'push dword ptr [{devset}]'])]
 for n,(api,arguments)in enumerate(calls):pre+=[f'mov dword ptr [{d+332}],{n+1}']+arguments+[call(api),'test eax,eax',f'jnz stage_ok_{n}','jmp driver_install_failed',f'stage_ok_{n}:']
 pre +=[f'or dword ptr [{params+4}],0x01810000',f'mov esi,{inf}',f'mov edi,{params+36}',f'mov ecx,{len("C:/CIRRUS.INF")+1}','rep movsb']
 calls=[('SetupDiSetDeviceInstallParamsA',[f'push {params}',f'push {device}',f'push dword ptr [{devset}]']),('SetupDiBuildDriverInfoList',['push 2',f'push {device}',f'push dword ptr [{devset}]']),('SetupDiSelectBestCompatDrv',[f'push {device}',f'push dword ptr [{devset}]']),('SetupDiCallClassInstaller',[f'push {device}',f'push dword ptr [{devset}]','push 2'])]
 for n,(api,arguments)in enumerate(calls,3):pre+=[f'mov dword ptr [{d+332}],{n+1}']+arguments+[call(api),'test eax,eax',f'jnz stage_ok_{n}','jmp driver_install_failed',f'stage_ok_{n}:']
 pre +=[f'push dword ptr [{devset}]',call('SetupDiDestroyDeviceInfoList'),f'mov dword ptr [{d+332}],999','jmp write_install_log','driver_install_failed:',call('GetLastError'),f'mov [{d+336}],eax',f'inc dword ptr [{d+24}]','write_install_log:','push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {logfile}',call('CreateFileA'),f'mov [{d+328}],eax','push 0',f'push {d+344}','push 32',f'push {d+332}','push eax',call('WriteFile'),f'push dword ptr [{d+328}]',call('CloseHandle'),f'cmp dword ptr [{d+332}],999','je install_complete',f'mov dword ptr [{d+12}],98','setup_failed_wait:','push 100',call('Sleep'),'jmp setup_failed_wait','install_complete:']
'''
s=s[:a]+replacement+s[b:];s=s.replace("guest=O/'guest'","guest=O/'guest-setupapi'")
# Record number of planes too; BITSPIXEL alone is 1 in planar VGA16.
s=s.replace('[(12,32),(8,36),(10,40)]','[(12,32),(8,36),(10,40),(14,44)]')
(O/'source/generated_setupapi_builder.py').write_text(s,encoding='utf-8');exec(compile(s,'R10b-SetupAPI-display-install','exec'),dict(__name__='__main__',__file__=__file__))
