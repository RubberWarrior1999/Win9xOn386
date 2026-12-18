from pathlib import Path
O=Path(__file__).resolve().parent.parent
p=O/'source/matrix_guest_parts.py';s=p.read_text(encoding='utf-8')
old="'mov ecx,4','rep movsd'";assert old in s or "'mov ecx,16','rep movsb'" in s;s=s.replace(old,"'mov ecx,16','rep movsb'",1)
old="f'push dword ptr [{fh}]',call('CloseHandle'),'mx_report_done:'"
assert old in s or 'mx_file_flushed' in s
new="f'cmp dword ptr [{written}],1600','je mx_file_complete',f'inc dword ptr [{d+24}]','mx_file_complete:',f'push dword ptr [{fh}]',call('FlushFileBuffers'),'test eax,eax','jnz mx_file_flushed',f'inc dword ptr [{d+24}]','mx_file_flushed:',f'push dword ptr [{fh}]',call('CloseHandle'),'mx_report_done:'"
s=s.replace(old,new,1);p.write_text(s,encoding='utf-8')
p=O/'source/build_matrix_guest.py';s=p.read_text(encoding='utf-8');needle="s=s.replace(\"'GDI32.dll':['GetDeviceCaps'\""
assert needle in s
if 'FlushFileBuffers' not in s:s=s.replace(needle,"s=s.replace(\"'KERNEL32.dll':['GetSystemInfo'\",\"'KERNEL32.dll':['FlushFileBuffers','GetSystemInfo'\",1)\n"+needle,1)
p.write_text(s,encoding='utf-8')
print('Finalized byte-copy assembly and durable per-run matrix report',flush=True)
