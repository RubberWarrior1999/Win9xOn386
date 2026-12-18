from pathlib import Path
import sys, struct, json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
root=Path(__file__).resolve().parent
b=(root/'emulator70/86Box.exe').read_bytes(); q=pefile.PE(data=b,fast_load=True)
at=q.FILE_HEADER.PointerToSymbolTable; n=q.FILE_HEADER.NumberOfSymbols; st=at+n*18; i=0; symbols={}
print('COFF',at,n,flush=True)
while i<n:
    e=b[at+i*18:at+(i+1)*18]
    if e[:4]==bytes(4):
        a=st+struct.unpack_from('<I',e,4)[0]; name=b[a:b.find(b'\0',a)].decode(errors='replace')
    else: name=e[:8].split(b'\0')[0].decode(errors='replace')
    v,sec,typ,cl,aux=struct.unpack_from('<IhHBB',e,8)
    if sec>0 and (name.lstrip('_') in ['cr3','cr2','cpu_state','abrt','flags','eflags','is386','is486','cpu_386','cpu_386_flags','abrt_error','abort_code','cpu_reset','ram'] or 'doabrt' in name):
        symbols[name]=q.sections[sec-1].VirtualAddress+v
    i+=1+aux
(root/'reports/install-386-v2/boot-failure/emulator70-symbols.json').write_text(json.dumps(symbols,indent=2))
print(json.dumps({k:hex(v) for k,v in symbols.items()},indent=2))
