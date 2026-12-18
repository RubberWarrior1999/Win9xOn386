from pathlib import Path
p=Path(__file__).parent
s=(p/'build_windows_workload_r5.py').read_text()
s=s.replace("['Sleep','GetTickCount','VirtualLock']","['Sleep','GetTickCount','VirtualLock','GetFileAttributesA','CreateFileA','CloseHandle']")
s=s.replace("(1240,b'96\\0')","(1240,b'96\\0'),(1600,b'C:\\\\R10READY.TST\\0')")
s=s.replace(" pre=['push 0'"," pre=[f'push {d+1600}',call('GetFileAttributesA'),'cmp eax,-1','jne registry_done','push 0'",1)
s=s.replace("f'mov dword ptr [{d+12}],99'","'push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {d+1600}',call('CreateFileA'),'push eax',call('CloseHandle'),f'mov dword ptr [{d+12}],99'")
s=s.replace("guest=O/'guest-r5'","guest=O/'guest-r6'")
(p/'build_windows_workload_r6.py').write_text(s)
s=(p/'prepare_windows_profile_r5.py').read_text().replace("'-386-r5'","'-386-r6'").replace("O/'guest-r5/BENCH.EXE'","O/'guest-r6/BENCH.EXE'");(p/'prepare_windows_profile_r6.py').write_text(s)
s=(p/'windows_profile_r5.py').read_text().replace("(system+'-386-r5')","(system+'-386-r6')");(p/'windows_profile_r6.py').write_text(s)
print('Prepared file-sentinel controlled boot sources')
