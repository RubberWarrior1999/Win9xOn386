"""Read-only extraction and CPU reporting trace for Windows 98 FE / Me."""
from pathlib import Path
import contextlib, io, json, struct, sys, hashlib
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile, capstone
root=Path(__file__).resolve().parent
outroot=root.parent/'386-cpu-identification-audit'
outroot.mkdir(exist_ok=True)
src=(root/'extract_boot_files.py').read_text()
old="['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']"
targets=['KRNL386.EXE','KERNEL32.DLL','SYSDM.CPL','DXDIAG.EXE','CPUID.INF']

def ne_entries(b):
    n=struct.unpack_from('<I',b,60)[0]
    u=lambda p:struct.unpack_from('<H',b,p)[0]
    assert b[n:n+2]==b'NE'
    segments=[]
    for i in range(u(n+0x1c)):
        s=n+u(n+0x22)+i*8
        off,size,flags,minimum=struct.unpack_from('<4H',b,s)
        segments.append({'file_offset':off<<u(n+0x32),'size':size or 65536,'flags':flags,'minimum':minimum})
    entries={};ordinal=1;at=n+u(n+4)
    while b[at]:
        count,segment=b[at:at+2];at+=2
        if segment==0:ordinal+=count;continue
        for _ in range(count):
            flags=b[at]
            if segment==255:
                seg=b[at+3];offset=u(at+4);at+=6
            else:seg=segment;offset=u(at+1);at+=3
            entries[ordinal]={'segment':seg,'offset':offset,'flags':flags}
            ordinal+=1
    return n,segments,entries

reports={}
for label,disk in [('me',root/'vm70/Me - 386 - boot diagnosis/disk.img'),('98fe',root.parent/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7/disk.img')]:
    out=outroot/label/'installed'
    code=src.replace("root / 'reports/install-386-v2/boot-failure/installed'",'Path('+repr(str(out))+')').replace("root/'vm/install-386-v2/disk.img'",'Path('+repr(str(disk))+')').replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)').replace("depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']",'depth<8').replace(old,repr(targets))
    with contextlib.redirect_stdout(io.StringIO()):exec(compile(code,str(__file__),'exec'),{'__file__':str(__file__)})
    lines=[];report={'disk':str(disk),'files':json.loads((out.parent/'installed-files.json').read_text())['extracted']}
    krnl=out/'WINDOWS/SYSTEM/KRNL386.EXE'
    if not krnl.exists():krnl=out/'WINDOWS/KRNL386.EXE'
    b=krnl.read_bytes();n,segments,entries=ne_entries(b)
    e=entries[132];s=segments[e['segment']-1];report['GetWinFlags']=e
    lines.append('KRNL386.EXE ordinal 132 GetWinFlags '+str(e))
    md16=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16)
    for ins in md16.disasm(b[s['file_offset']+e['offset']:s['file_offset']+min(e['offset']+140,s['size'])],e['offset']):lines.append(f'{ins.address:04x} {ins.mnemonic} {ins.op_str}')
    data_segment=struct.unpack_from('<H',b,n+0x0e)[0]
    ds=segments[data_segment-1]
    report['GetWinFlags_data']={'segment':data_segment,'offset':'0x13cc','initial_bytes':b[ds['file_offset']+0x13cc:ds['file_offset']+0x13d0].hex()}
    lines.append('FLAGS DATA '+str(report['GetWinFlags_data']))
    md16.skipdata=True
    for segidx,seg in enumerate(segments):
        if seg['flags']&1:continue
        instructions=list(md16.disasm(b[seg['file_offset']:seg['file_offset']+seg['size']],0))
        for idx,ins in enumerate(instructions):
            if '0x13cc' in ins.op_str or '0x13ce' in ins.op_str:
                lines.append('FLAGS REFERENCE segment '+str(segidx+1))
                for q in instructions[max(0,idx-12):idx+16]:lines.append(f'{q.address:04x} {q.mnemonic} {q.op_str}')
    p=pefile.PE(str(out/'WINDOWS/SYSTEM/KERNEL32.DLL'));base=p.OPTIONAL_HEADER.ImageBase
    ex=next(e for e in p.DIRECTORY_ENTRY_EXPORT.symbols if e.name==b'GetSystemInfo');report['GetSystemInfo']={'rva':hex(ex.address),'base':hex(base)}
    lines.append('KERNEL32 GetSystemInfo '+hex(base+ex.address))
    md32=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
    for ins in md32.disasm(p.get_data(ex.address,210),base+ex.address):lines.append(f'{ins.address:08x} {ins.mnemonic} {ins.op_str}')
    (out.parent/'initial-trace.txt').write_text('\n'.join(lines))
    reports[label]=report
    print(label+'\n'+'\n'.join(lines))
(outroot/'initial-evidence.json').write_text(json.dumps(reports,indent=2))
