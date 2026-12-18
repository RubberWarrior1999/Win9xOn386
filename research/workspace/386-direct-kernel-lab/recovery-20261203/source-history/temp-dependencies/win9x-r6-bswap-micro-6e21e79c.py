from pathlib import Path
import json,sys
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab'
code=(T/'win9x-r6-microbench.py').read_text().replace("O=P/'r6/second-pass/microbench'","O=P/'r6/second-pass/bswap-caves/microbench'")
a=code.index('record=next(');z=code.index("code=['cli'",a)
code=code[:a]+'''record=next(r for r in json.loads((P/'r6/second-pass/bswap-caves/build.json').read_text())if r['system']=='98fe')
BASE=0x10000;MAIL=0x220000;ITERATIONS=500
variant=sys.argv[1];assert variant in ['guard','inline'];case=O/variant;assert not(case/'results.json').exists();case.mkdir(exist_ok=True)
path=record['output']if variant=='inline'else record['baseline'];p=pefile.PE(path);image=bytearray(p.get_memory_mapped_image(ImageBase=BASE));s=record['sites'][0];head=BASE+s['entry_rva'];ptr=0x248000-0x58
MAIN=(BASE+len(image)+4095)&~4095
assert MAIN+6000<0xa0000
'''+code[z:]
code=code.replace('mov esp,0x90000','mov esp,0x240000').replace('mov ebp,0x8f000','mov ebp,0x248000')
code=code.replace("f'mov dword ptr [{ptr}],0'","f'mov dword ptr [{ptr}],0x12345678'")
code=code.replace('This is an isolated kernel-block microbenchmark, not a Windows boot or application speedup.','This is the actual first 1394BUS BSWAP block and old/initialized routes. The new one-time initializer runs from reused old guard padding. It is an isolated block benchmark, not driver-device or Windows throughput validation.')
exec(compile(code,'BSWAP-selector-bypass-Am386-PIT-benchmark','exec'),globals())
