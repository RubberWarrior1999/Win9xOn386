"""Apply only the original Cirrus INF registry section through native SetupAPI.

This is a private configuration experiment, separate from the failed class
installer. The exact stock driver files are already present and remain intact.
"""
from pathlib import Path
import sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab/r10d-session')
sys.path.insert(0,str(P.parent/'r10b-sign-hybrid-audit/source'))
s=(P/'source/generated_driver_builder.py').read_text().replace('guest-expanded-driver','guest-registry-key')
needle="};imports['GDI32.dll']";assert needle in s;s=s.replace(needle,"};imports['SETUPAPI.dll']+=['SetupDiOpenDevRegKey','SetupDiCreateDevRegKeyA','SetupOpenInfFileA','SetupCloseInfFile','SetupInstallFromInfSectionA'];imports['GDI32.dll']",1)
a=s.index(" pre=[f'push {marker}'");b=s.index(' dm=d+0x3300;',a)
block=r'''
 guid=d+0x3000;device=d+0x3020;hwid=d+0x3200;devset=d+324;driverkey=d+0x3220;hinf=d+0x3224
 db[0x3000:0x3010]=bytes.fromhex('68e9364d25e3ce11bfc108002be10318');struct.pack_into('<I',db,0x3020,28);db[0x3200:0x320a]=b'*PNP0905'+bytes(2)
 inf=cstring(r'C:\R10DCIR.INF');section=cstring('Cirrus');logfile=cstring(r'C:\R10DREG.LOG')
 pre=[f'push {marker}',call('GetFileAttributesA'),'cmp eax,-1','jne driver_configured',f'mov dword ptr [{d+332}],1','push 2','push 0','push 0',f'push {guid}',call('SetupDiGetClassDevsA'),f'mov [{devset}],eax','cmp eax,-1','je registry_failed']
 for stage,api,args in [(2,'SetupDiEnumDeviceInfo',[f'push {device}','push 0',f'push dword ptr [{devset}]']),(3,'SetupDiSetDeviceRegistryPropertyA',['push 10',f'push {hwid}','push 1',f'push {device}',f'push dword ptr [{devset}]'])]:
  pre +=[f'mov dword ptr [{d+332}],{stage}']+args+[call(api),'test eax,eax','jz registry_failed']
 pre +=[f'mov dword ptr [{d+332}],4','push 0xf003f','push 2','push 0','push 1',f'push {device}',f'push dword ptr [{devset}]',call('SetupDiOpenDevRegKey'),'cmp eax,-1','je registry_create_key','test eax,eax','jnz registry_have_key','registry_create_key:',call('GetLastError'),f'mov [{d+340}],eax','push 0','push 0','push 2','push 0','push 1',f'push {device}',f'push dword ptr [{devset}]',call('SetupDiCreateDevRegKeyA'),'cmp eax,-1','je registry_failed','test eax,eax','jz registry_failed',f'mov dword ptr [{d+344}],1','registry_have_key:',f'mov [{driverkey}],eax',f'mov dword ptr [{d+332}],5','push 0','push 2','push 0',f'push {inf}',call('SetupOpenInfFileA'),f'mov [{hinf}],eax','cmp eax,-1','je registry_failed','test eax,eax','jz registry_failed',f'mov dword ptr [{d+332}],6','push 0','push 0','push 0','push 0','push 0','push 0',f'push dword ptr [{driverkey}]','push 4',f'push {section}',f'push dword ptr [{hinf}]','push 0',call('SetupInstallFromInfSectionA'),'test eax,eax','jz registry_failed',f'mov dword ptr [{d+332}],7',f'push dword ptr [{driverkey}]',call('RegFlushKey'),'test eax,eax','jz registry_flush_ok',f'mov [{d+336}],eax','jmp registry_failed_record','registry_flush_ok:',f'push dword ptr [{hinf}]',call('SetupCloseInfFile'),f'push dword ptr [{driverkey}]',call('RegCloseKey'),f'push dword ptr [{devset}]',call('SetupDiDestroyDeviceInfoList'),f'mov dword ptr [{d+332}],999','jmp registry_write_log','registry_failed:',call('GetLastError'),f'mov [{d+336}],eax','registry_failed_record:',f'inc dword ptr [{d+24}]','registry_write_log:','push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {logfile}',call('CreateFileA'),f'mov [{d+328}],eax','push 0',f'push {d+0x3240}','push 32',f'push {d+332}','push eax',call('WriteFile'),f'push dword ptr [{d+328}]',call('CloseHandle'),f'cmp dword ptr [{d+332}],999','je registry_complete',f'mov dword ptr [{d+12}],98','registry_wait:','push 100',call('Sleep'),'jmp registry_wait','registry_complete:','push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {marker}',call('CreateFileA'),'push eax',call('CloseHandle'),f'mov dword ptr [{d+12}],99','push 0','push 2',call('ExitWindowsEx'),'registry_reboot:','push 100',call('Sleep'),'jmp registry_reboot','driver_configured:']
 at=code.index('push 10000');code[at:at]=pre

'''
s=s[:a]+block+s[b:];dest=P/'source/generated_registry_builder.py';dest.write_text(s);compile(s,str(dest),'exec');exec(compile(s,str(dest),'exec'),{'__name__':'__main__','__file__':__file__})
