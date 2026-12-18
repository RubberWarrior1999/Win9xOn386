from pathlib import Path
import json
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/bench/loadtest';O.mkdir(exist_ok=True)
r=next(x for x in json.loads((P/'r6/graphics-selector/build.json').read_text())if x['system']=='98fe')
s=(T/'win9x-r6-guest.py').read_text();a=s.index('imports=');z=s.index('ib=bytearray',a)
s=s[:a]+"imports={'KERNEL32.dll':['Sleep','LoadLibraryA','GetLastError','CreateFileA','WriteFile','FlushFileBuffers','CloseHandle']}\n"+s[z:]
a=s.index("text=b'Am386");z=s.index('machine=bytes(',a)
setup="db=bytearray(512);db[:8]=b'W9XBEN6\\0';struct.pack_into('<I',db,8,1);db[256:270]=b'C:\\\\GLU386.DLL\\0';db[320:334]=b'C:\\\\RESULT.BIN\\0'\n"
code=['push 20000',"call dword ptr [SLEEP]",'push NAME',"call dword ptr [LOAD]",'mov dword ptr [RESULT],eax','test eax,eax','jz failed','mov ebx,eax','mov dword ptr [HANDLE],ebx','mov dword ptr [MATCH],1']
for site in r['sites']:
 for j,b in enumerate(bytes.fromhex(site['replacement'])):code += [f'cmp byte ptr [ebx+{site["rva"]+j}],{b}','jne mismatch']
code += [f'mov dword ptr [COUNT],{len(r["sites"])}','jmp complete','mismatch:','mov dword ptr [MATCH],0','jmp complete','failed:',"call dword ptr [ERROR]",'mov dword ptr [ERRCODE],eax','complete:','mov dword ptr [DONE],1','push 0','push 0x80','push 2','push 0','push 3','push 0x40000000','push FILENAME','call dword ptr [CREATE]','mov ebx,eax','push 0','push WRITTEN','push 160','push BUFFER','push ebx','call dword ptr [WRITE]','push ebx','call dword ptr [FLUSH]','push ebx','call dword ptr [CLOSE]','finished:','push 1000',"call dword ptr [SLEEP]",'jmp finished']
asm='; '.join(code)
setup+='code='+repr(asm)+"\n"
setup+="for token,value in {'SLEEP':iats['Sleep'],'LOAD':iats['LoadLibraryA'],'ERROR':iats['GetLastError'],'FILENAME':d+320,'NAME':d+256,'RESULT':d+16,'HANDLE':d+32,'MATCH':d+28,'COUNT':d+24,'ERRCODE':d+20,'DONE':d+12,'CREATE':iats['CreateFileA'],'WRITE':iats['WriteFile'],'FLUSH':iats['FlushFileBuffers'],'CLOSE':iats['CloseHandle'],'WRITTEN':d+204,'BUFFER':d}.items():code=code.replace(token,hex(value))\ncode=code.split('; ')\n"
s=s[:a]+setup+s[z:]
s=s.replace("dest=O/'BENCH.EXE'","dest=O/'loadtest/BENCH.EXE'")
s=s.replace("(O/'guest-benchmark.json').write_text","(O/'loadtest/guest.json').write_text")
exec(compile(s,'real-Win98-GLU-loadtest','exec'),globals())
