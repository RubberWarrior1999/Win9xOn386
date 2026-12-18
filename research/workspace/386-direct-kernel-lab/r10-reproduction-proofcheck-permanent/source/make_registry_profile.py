"""Controlled cold-path test: DPI REG_SZ parsing during a second guest boot.

Registry changes occur only in newly copied guest disks, never on the host.
"""
from pathlib import Path
root=Path(__file__).parent
s=(root/'build_windows_workload_r3.py').read_text()
s=s.replace("'USER32.dll':['GetDC'","'ADVAPI32.dll':['RegCreateKeyExA','RegQueryValueExA','RegSetValueExA','RegFlushKey','RegCloseKey'],'USER32.dll':['ExitWindowsEx','GetDC'")
needle=" code=['cld'"
data=""" for at,textdata in [(1024,b'Display\\\\Settings\\0'),(1100,b'DPILogicalX\\0'),(1120,b'DPILogicalY\\0'),(1140,b'DPIPhysicalX\\0'),(1160,b'DPIPhysicalY\\0'),(1200,b'W9P_R10_Prepared\\0'),(1240,b'96\\0')]:db[at:at+len(textdata)]=textdata
 struct.pack_into('<I',db,1260,1)
"""
assert needle in s;s=s.replace(needle,data+needle,1)
regcode=""" key=d+300;typ=d+308;length=d+312;value=d+316
 pre=['push 0',f'push {key}','push 0','push 0xf003f','push 0','push 0','push 0',f'push {d+1024}','push 0x80000005',call('RegCreateKeyExA'),'test eax,eax','jz registry_open',f'inc dword ptr [{d+24}]','jmp registry_done','registry_open:',f'mov dword ptr [{length}],4',f'push {length}',f'push {value}',f'push {typ}','push 0',f'push {d+1200}',f'push dword ptr [{key}]',call('RegQueryValueExA'),'test eax,eax','jnz registry_prepare',f'cmp dword ptr [{value}],1','je registry_close','registry_prepare:']
 for k,at in enumerate([1100,1120,1140,1160]):
  pre+=['push 3',f'push {d+1240}','push 1','push 0',f'push {d+at}',f'push dword ptr [{key}]',call('RegSetValueExA'),'test eax,eax',f'jz registry_set_ok_{k}',f'inc dword ptr [{d+24}]',f'registry_set_ok_{k}:']
 pre+=['push 4',f'push {d+1260}','push 4','push 0',f'push {d+1200}',f'push dword ptr [{key}]',call('RegSetValueExA'),f'push dword ptr [{key}]',call('RegFlushKey'),'test eax,eax','jz registry_flushed',f'inc dword ptr [{d+24}]','registry_flushed:',f'push dword ptr [{key}]',call('RegCloseKey'),f'mov dword ptr [{d+12}],99','push 0','push 2',call('ExitWindowsEx'),'await_reboot:','push 100',call('Sleep'),'jmp await_reboot','registry_close:',f'push dword ptr [{key}]',call('RegCloseKey'),'registry_done:']
 insert=code.index('push 10000');code[insert:insert]=pre
"""
assert ' for phase in [1,5,6]:'in s;s=s.replace(' for phase in [1,5,6]:',regcode+' for phase in [1,5,6]:')
s=s.replace("guest=O/'guest-r3'","guest=O/'guest-r5'")
(root/'build_windows_workload_r5.py').write_text(s)
s=(root/'prepare_windows_profile_r3.py').read_text().replace("'-386-r3'","'-386-r5'").replace("O/'guest-r3/BENCH.EXE'","O/'guest-r5/BENCH.EXE'")
(root/'prepare_windows_profile_r5.py').write_text(s)
# Use the completed diagnostic controller but watch for the second launch only.
s=(root/'windows_profile_r4.py').read_text().replace("(system+'-386-r4')","(system+'-386-r5')")
extra="""src=src.replace('for phase in range(1,7):','for phase in [1,5,6]:')
src=src.replace("and struct.unpack_from('<I',data,28)[0]!=0","and struct.unpack_from('<I',data,28)[0]!=0 and 1<=struct.unpack_from('<I',data,12)[0]<=7")
src=src.replace('for n in range(240):','for n in range(720):',1)
src=src.replace("for n in range(720):\\n   client.command('step 1000')","last_gdi=0\\n  for n in range(720):\\n   client.command('step 500')\\n   snap=client.command('w9p stats');hits=sum(b['retired_entries']for b in snap['buckets']if b['id']==2)\\n   if hits>last_gdi:\\n    resolve();(case/'boot-hit-checkpoint.json').write_text(json.dumps({'stats':snap,'qualified':qualify(snap)},indent=2));last_gdi=hits;print(system,'GDI decimal-parser entries',hits,flush=True)")
"""
s=s.replace("exec(compile(src,'windows-profile-diagnostic-r3'",extra+"exec(compile(src,'windows-profile-diagnostic-r5'")
(root/'windows_profile_r5.py').write_text(s)
print('Prepared controlled registry boot sources')
