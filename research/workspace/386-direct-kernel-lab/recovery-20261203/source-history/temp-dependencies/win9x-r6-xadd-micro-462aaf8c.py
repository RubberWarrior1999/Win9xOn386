from pathlib import Path
import json,sys
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab'
kind=sys.argv[1];assert kind in ['guard','inline','short','sib']
code=(T/'win9x-r6-microbench.py').read_text()
code=code.replace("O=P/'r6/second-pass/microbench'","O=P/'r6/second-pass/xadd/microbench'")
a=code.index("record=next(");z=code.index("code=['cli'",a)
replacement="""record=next(r for r in json.loads((P/'r6/second-pass/xadd/build.json').read_text())if r['system']=='98fe')
BASE=0x10000;MAIL=0x220000;ITERATIONS=500
variant=sys.argv[1];case=O/variant;assert not(case/'results.json').exists(),'Preserve earlier measurement';case.mkdir(exist_ok=True)
path=record['output']if variant!='guard'else record['source'];p=pefile.PE(path);image=bytearray(p.get_memory_mapped_image(ImageBase=BASE));site=record['sites'][0]
s={'entry_rva':site['rva'],'resume_rva':site['rva']+6};head=BASE+s['entry_rva'];ptr=0x210000
MAIN=(BASE+len(image)+4095)&~4095
assert MAIN+6000<0xa0000,'The real-mode loader must stay below VGA memory'
if variant!='guard':
 payload={'inline':bytes.fromhex('f001410033c0'),'short':bytes.fromhex('f0010133c0'),'sib':bytes.fromhex('f001042133c0')}[variant]
 image[site['rva']:site['rva']+len(payload)]=payload
 s['resume_rva']=site['rva']+len(payload)
"""
code=code[:a]+replacement+code[z:]
code=code.replace('mov esp,0x90000','mov esp,0x240000').replace('mov ebp,0x8f000','mov ebp,0x248000')
code=code.replace("if variant=='inline':\n image[record['original_init_rva']]=0xc3;code.append(f'call {BASE+record[\"init_rva\"]}')",'')
code=code.replace("f'mov eax,dword ptr [{ptr}]',f'call {head}'","'mov eax,1',f'mov ecx,{ptr}',f'call {head}'")
code=code.replace('target==0x12345678','target==ITERATIONS')
code=code.replace('This is an isolated kernel-block microbenchmark, not a Windows boot or application speedup.','This is an isolated formerly user-mode XADD block executed at ring 0 for the timing harness; no privileged instructions occur in the operation. It is not a Windows boot or application speedup. DLL initialization is checked separately. Short and SIB forms isolate encoding/fetch effects.')
exec(compile(code,'WBEM-XADD-Am386-PIT-benchmark','exec'),globals())
