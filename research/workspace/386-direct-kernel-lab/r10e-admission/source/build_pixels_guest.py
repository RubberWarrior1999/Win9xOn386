"""Rebuild only the previously qualified pixel benchmark, no installer payload."""
from common import *
import sys
sys.path.insert(0,str(B/'source'));sys.path.insert(0,str(D/'source'))
s=(D/'source/generated_pixel_builder.py').read_text().replace(str(D),str(O)).replace('r10d-session','r10e-admission')
s=s.replace("imports.pop('ADVAPI32.dll');","imports['ADVAPI32.dll']=['RegFlushKey'];",1)
if '--cm-probe' in sys.argv:
 s=s.replace("imports.pop('SETUPAPI.dll');","imports['SETUPAPI.dll']=['SetupDiGetClassDevsA','SetupDiEnumDeviceInfo','SetupDiDestroyDeviceInfoList'];imports['CFGMGR32.dll']=['CM_Get_DevNode_Status','CM_Get_First_Log_Conf','CM_Free_Log_Conf_Handle'];",1)
for previous in [O/'guest-expanded-pixels/BENCH.EXE',O/'guest-expanded-pixels/assembly.txt']:
 if previous.exists():
  data=previous.read_bytes();digest=hashlib.sha256(data).hexdigest();archive=O/'instrumentation/pixel-predecessors'/(digest+'.zlib');archive.parent.mkdir(parents=True,exist_ok=True)
  if not archive.exists():archive.write_bytes(zlib.compress(data,9))
  assert zlib.decompress(archive.read_bytes())==data
if '--mode8' in sys.argv:
 needle=" code +=[f'push {d+0x3500}'";assert needle in s
 extra="""
 struct.pack_into('<H',db,0x3300+36,156)
 mode=[f'push {d+0x3300}','push -1','push 0',call('EnumDisplaySettingsA'),f'mov [{d+0xb80}],eax','test eax,eax','jz pixels_request_mode',f'cmp dword ptr [{d+0x3300+104}],8','jne pixels_request_mode',f'cmp dword ptr [{d+0x3300+108}],640','jne pixels_request_mode',f'cmp dword ptr [{d+0x3300+112}],480','je pixels_mode_ready','pixels_request_mode:',f'mov dword ptr [{d+0xb8c}],1',f'mov dword ptr [{d+0x3300+40}],0x001c0000',f'mov dword ptr [{d+0x3300+104}],8',f'mov dword ptr [{d+0x3300+108}],640',f'mov dword ptr [{d+0x3300+112}],480','push 1',f'push {d+0x3300}',call('ChangeDisplaySettingsA'),f'mov [{d+0xb84}],eax',call('GetLastError'),f'mov [{d+0xb88}],eax','push 0x80000002',call('RegFlushKey'),f'mov [{d+0xb90}],eax',f'mov dword ptr [{d+0xb94}],1',f'cmp dword ptr [{d+0xb84}],1','jne pixels_mode_ready',f'mov dword ptr [{d+12}],97','push 0','push 2',call('ExitWindowsEx'),f'mov [{d+0xb98}],eax','pixels_mode_reboot_wait:','push 100',call('Sleep'),'jmp pixels_mode_reboot_wait','pixels_mode_ready:']
 at=code.index(call('GetDC'))-1;assert code[at]=='push 0';code[at:at]=mode
"""
 s=s.replace(needle,extra+'\n'+needle,1)
if '--restore-isa-resources' in sys.argv:
 assert '--mode8' not in sys.argv and '--cm-probe' not in sys.argv
 s=s.replace("imports['ADVAPI32.dll']=['RegFlushKey'];","imports['ADVAPI32.dll']=['RegFlushKey','RegOpenKeyExA','RegQueryValueExA','RegSetValueExA','RegCloseKey'];",1)
 sys.path.insert(0,str(B/'source'));from vm_support import fat_class
 import types
 parserpath=P/'recovery-20261203/source-history/winme-386-audit/read_creg70.py';parser=types.ModuleType('resource_creg');exec(compile(parserpath.read_text(),str(parserpath),'exec'),parser.__dict__)
 class BytesPath:
  def __init__(self,data):self.data=data
  def read_bytes(self):return self.data
 f=fat_class()(O/'windows/fe-cursor-2/disk.img')
 try:hive=f.read('WINDOWS/SYSTEM.DAT')
 finally:f.close()
 rows=parser.parse(BytesPath(hive));target=next(v for k,v in rows if k.lower()=='\\enum\\root\\*pnp0900\\0000');boot=next(b for n,t,b in target if n=='BootConfig' and t==3)
 assert len(boot)<256 and boot[:4]==bytes.fromhex('0a040000')
 needle=" code +=[f'push {d+0x3500}'";assert needle in s
 extra="""
 boot=BOOT;db[0x3600:0x3600+len(boot)]=boot
 enumkey=cstring(r'Enum\\Root\\*PNP0900\\0000');bootname=cstring('BootConfig');profile=cstring(r'Config\\0001\\Display\\Settings')
 native=[f'mov dword ptr [{d+12}],1','resource_gate:',f'inc dword ptr [{d+0x3e0}]',f'cmp dword ptr [{d+16}],1','je resource_begin','push 20',call('Sleep'),'jmp resource_gate','resource_begin:',f'push {d+0xc04}','push 3','push 0',f'push {enumkey}','push 0x80000002',call('RegOpenKeyExA'),f'mov [{d+0xc00}],eax','test eax,eax','jnz resource_write_report',f'mov dword ptr [{d+0xc10}],256',f'push {d+0xc10}',f'push {d+0x3700}',f'push {d+0xc14}','push 0',f'push {bootname}',f'push dword ptr [{d+0xc04}]',call('RegQueryValueExA'),f'mov [{d+0xc08}],eax','cmp eax,2','jne resource_close_enum',f'push {len(boot)}',f'push {d+0x3600}','push 3','push 0',f'push {bootname}',f'push dword ptr [{d+0xc04}]',call('RegSetValueExA'),f'mov [{d+0xc0c}],eax',f'push dword ptr [{d+0xc04}]',call('RegFlushKey'),f'mov [{d+0xc18}],eax','resource_close_enum:',f'push dword ptr [{d+0xc04}]',call('RegCloseKey'),f'push {d+0xc24}','push 3','push 0',f'push {profile}','push 0x80000002',call('RegOpenKeyExA'),f'mov [{d+0xc20}],eax','test eax,eax','jnz resource_write_report']
 for j,(name,value) in enumerate([('fonts.fon','vgasys.fon'),('fixedfon.fon','vgafix.fon'),('oemfonts.fon','vgaoem.fon')]):
  nameptr=cstring(name);valueptr=cstring(value)
  native +=[f'push {len(value)+1}',f'push {valueptr}','push 1','push 0',f'push {nameptr}',f'push dword ptr [{d+0xc24}]',call('RegSetValueExA'),f'mov [{d+0xc28+j*4}],eax']
 native +=[f'push dword ptr [{d+0xc24}]',call('RegFlushKey'),f'mov [{d+0xc34}],eax',f'push dword ptr [{d+0xc24}]',call('RegCloseKey'),'resource_write_report:']
 log=cstring(r'C:\\R10ERES.BIN');native +=['push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {log}',call('CreateFileA'),f'mov [{d+0xc80}],eax','push 0',f'push {d+0xc84}','push 4096',f'push {d}','push eax',call('WriteFile'),f'push dword ptr [{d+0xc80}]',call('FlushFileBuffers'),f'push dword ptr [{d+0xc80}]',call('CloseHandle'),'jmp pixels_native_shutdown']
 at=code.index(call('GetDC'))-1;assert code[at]=='push 0';code[at:at]=native
""".replace('boot=BOOT;','boot='+repr(boot)+';')
 s=s.replace(needle,extra+'\n'+needle,1)
 write('guest-expanded-pixels/ISA-resource-source.json',{'source_profile':'fe-cursor-2, same ASUS386/Cirrus5422 hardware','source_hive_sha256':hashlib.sha256(hive).hexdigest(),'source_BootConfig_sha256':hashlib.sha256(boot).hexdigest(),'bytes':len(boot),'hex':boot.hex(),'serialized_version':'4.10 retained, not relabelled as Me','native_Me_acceptance_requires_next_boot_CM_read_and_real_driver_execution':True,'no_problem_or_status_flags_cleared':True})
if '--cm-probe' in sys.argv:
 needle=" code +=[f'push {d+0x3500}'";assert needle in s
 extra="""
 db[0x3000:0x3010]=bytes.fromhex('68e9364d25e3ce11bfc108002be10318');struct.pack_into('<I',db,0x3020,28)
 cm=['push 2','push 0','push 0',f'push {d+0x3000}',call('SetupDiGetClassDevsA'),f'mov [{d+0xb00}],eax','cmp eax,-1','je pixels_cm_done',f'push {d+0x3020}','push 0','push eax',call('SetupDiEnumDeviceInfo'),f'mov [{d+0xb04}],eax','test eax,eax','jz pixels_cm_destroy',f'mov eax,[{d+0x3020+20}]',f'mov [{d+0xb08}],eax','push 0','push eax',f'push {d+0xb14}',f'push {d+0xb10}',call('CM_Get_DevNode_Status'),f'mov [{d+0xb18}],eax','push 3',f'push dword ptr [{d+0x3020+20}]',f'push {d+0xb20}',call('CM_Get_First_Log_Conf'),f'mov [{d+0xb1c}],eax','test eax,eax','jnz pixels_cm_destroy',f'push dword ptr [{d+0xb20}]',call('CM_Free_Log_Conf_Handle'),f'mov [{d+0xb24}],eax','pixels_cm_destroy:',f'push dword ptr [{d+0xb00}]',call('SetupDiDestroyDeviceInfoList'),'pixels_cm_done:']
 at=code.index(call('GetDC'))-1;assert code[at]=='push 0';code[at:at]=cm
"""
 s=s.replace(needle,extra+'\n'+needle,1)
needle="'forever:',f'inc dword ptr [{d+0x3e0}]','push 100'";assert needle in s
s=s.replace(needle,"'forever:',f'inc dword ptr [{d+0x3e0}]',f'cmp dword ptr [{d+16}],13','je pixels_native_shutdown','push 100'",1)
needle='code+=EXT.helpers(d,call,hdc);';assert needle in s
shutdown="""code+=['pixels_native_shutdown:',f'mov dword ptr [{d+16}],0',f'mov dword ptr [{d+12}],14','push 0x80000002',call('RegFlushKey'),f'mov [{d+0xba0}],eax','push 0','push 1',call('ExitWindowsEx'),f'mov [{d+0xba4}],eax',call('GetLastError'),f'mov [{d+0xba8}],eax','pixels_shutdown_returned:',f'inc dword ptr [{d+0x3e0}]','push 100',call('Sleep'),'jmp pixels_shutdown_returned'];"""
guard="""i=code.index('begin_1:')+1;code[i:i]=[f'mov eax,[{d+32}]',f'imul eax,dword ptr [{d+44}]','cmp eax,8','jne pixels_native_shutdown',f'cmp dword ptr [{d+36}],640','jne pixels_native_shutdown',f'cmp dword ptr [{d+40}],480','jne pixels_native_shutdown'];"""
s=s.replace(needle,guard+shutdown+needle,1)
exec(compile(s,'r10e-original-pixel-benchmark','exec'),{'__name__':'__main__','__file__':str(O/'source/build_pixels_guest.py')})
metadata=read('guest-expanded-pixels/build.json')
metadata['phases']={'1':'20 screen PatBlt/BitBlt/TextOutA iterations (60 nominal operations)','2':'8 SetDIBitsToDevice RGB24 calls','3':'8 SetDIBitsToDevice RGB16 calls','4':'8 indexed8 uploads plus49 cross-format matrix cases','5':'12 font cases','6':'60 cursor positions','7':'20 Notepad window moves/scrolls','8':'12 Minesweeper interactions','9':'49 exact pixel ROP/mirroring cases','10':'6 clipped fills and3 dual text cases','11':'16 screen/bank transfers','12':'6 occluding-window cases'}
metadata['measurement']='Finite functional regression; host qualified-entry counters and guest GetTickCount are distinct. No Windows optimization or performance speedup claimed.'
write('guest-expanded-pixels/build.json',metadata)
write('guest-expanded-pixels/reuse-contract.json',{'source':str(D/'source/generated_pixel_builder.py'),'source_sha256':sha(D/'source/generated_pixel_builder.py'),'all_12_phases_preserved':True,'native_matrix_49_pairs':True,'new_exact_pixel_surfaces':80,'no_API_trace_strings_overwriting_bitmap_buffers':True,'no_driver_installer_calls':True,'native_display_mode_update_allowed':'ChangeDisplaySettingsA(CDS_UPDATEREGISTRY), only if current mode is not 640x480x8','native_registry_flush_and_shutdown':True,'no_Windows_binary_changes':True})
