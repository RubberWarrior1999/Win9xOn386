from pathlib import Path
import sys,json
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
sys.path.insert(0,str(ROOT/'xp486-cpuid/tools/python'))
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
md=Cs(CS_ARCH_X86,CS_MODE_32);md.skipdata=True
results=[]
for p in (OUT/'installed').rglob('*'):
    if not p.is_file() or p.suffix.upper() not in ('.DLL','.EXE','.OCX'):continue
    if len(sys.argv)>1 and p.name.upper() not in {s.upper() for s in sys.argv[1:]}:continue
    if len(sys.argv)>1:print('Scanning',p.name,flush=True)
    try:pe=pefile.PE(str(p))
    except pefile.PEFormatError:continue
    hits=[];calls=[];iat={i.address:(lib.dll.decode()+'!'+(i.name.decode() if i.name else '#'+str(i.ordinal))) for lib in getattr(pe,'DIRECTORY_ENTRY_IMPORT',[]) for i in lib.imports}
    base=pe.OPTIONAL_HEADER.ImageBase
    for sec in pe.sections:
        if not sec.Characteristics&0x20000000:continue
        ins=list(md.disasm(sec.get_data(),base+sec.VirtualAddress))
        for n,i in enumerate(ins):
            if any(x in i.mnemonic.split() for x in ('cmpxchg','xadd','bswap','cmpxchg8b','cpuid')):
                hits.append({'va':hex(i.address),'rva':hex(i.address-base),'file_offset':hex(pe.get_offset_from_rva(i.address-base)),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str})
            if p.name=='MSINFO32.EXE' and i.mnemonic in ('call','jmp'):
                name=next((name for a,name in iat.items() if hex(a) in i.op_str and any(s in name for s in ('ShellExecute','WinExec','CreateProcess','CoCreateInstance'))),None)
                if name:calls.append({'api':name,'va':hex(i.address),'context':[(hex(q.address),q.mnemonic,q.op_str) for q in ins[max(0,n-14):n+8]]})
    r={'path':str(p.relative_to(OUT/'installed')),'base':hex(base),'candidate_instructions':hits,'launch_calls':calls}
    results.append(r)
    if p.name in ('MSINFO32.EXE','HELPCTR.EXE','WBEMCORE.DLL','WBEMCOMN.DLL','WINMGMT.EXE','MSISYS.OCX','WMICORE.DLL'):
        print(p.name,'candidates',len(hits),[(h['rva'],h['instruction']) for h in hits[:10]])
        for c in calls:print(json.dumps(c))
(OUT/('component-additional-scan.json' if len(sys.argv)>1 else 'component-instruction-scan.json')).write_text(json.dumps(results,indent=2))
print('Scanned',len(results),'PEs. Static disassembly candidates do not prove execution.')
