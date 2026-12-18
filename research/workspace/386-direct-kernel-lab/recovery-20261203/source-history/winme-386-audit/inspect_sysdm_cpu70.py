from pathlib import Path
import contextlib, io, sys, re, struct
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile, capstone
from read_creg70 import parse
root=Path(__file__).resolve().parent
src=(root/'extract_boot_files.py').read_text()
old="['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']"
for label, disk in [('me',root/'vm70/Me - 386 - boot diagnosis/disk.img'),('98fe',root.parent/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7/disk.img')]:
    folder='reports/install-386-v2/boot-failure/sysdm-identification70/'+label+'/installed'
    code=src.replace("'reports/install-386-v2/boot-failure/installed'",repr(folder)).replace("root/'vm/install-386-v2/disk.img'",repr(str(disk))).replace("with ("+repr(str(disk))+").open('rb')", "with Path("+repr(str(disk))+").open('rb')")
    code=code.replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)').replace(old,"['SYSDM.CPL','SYSTEM.DAT']")
    scope={'__file__':str(__file__)}
    with contextlib.redirect_stdout(io.StringIO()):exec(compile(code,str(__file__),'exec'),scope)
    out=root/folder
    b=(out/'WINDOWS/SYSTEM/SYSDM.CPL').read_bytes();ne=struct.unpack_from('<I',b,60)[0]
    if b[ne:ne+2]==b'NE':
        u=lambda off:struct.unpack_from('<H',b,off)[0]
        print(label,'NE module')
        for match in re.finditer(rb'[\x20-\x7e]{5,}', b):
            if re.search(rb'cpu|processor|GetSystemInfo|intel|386|486|pentium', match.group(), re.I):print('ASCII',hex(match.start()),match.group().decode('ascii'))
        rt=ne+u(ne+0x24);shift=u(rt);at=rt+2
        while u(at):
            typ,count=u(at),u(at+2);at+=8
            for _ in range(count):
                off,size,flags,rid=struct.unpack_from('<4H',b,at);at+=12
                if typ==0x8006:
                    data=b[off<<shift:(off+size)<<shift];pos=0
                    for i in range(16):
                        n=data[pos];pos+=1;s=data[pos:pos+n].decode('cp1252');pos+=n
                        if re.search('386|486|Pentium|Processor|Intel|AMD|Cyrix|Genuine',s,re.I):print('STRING',((rid&32767)-1)*16+i,repr(s))
        modtab=ne+u(ne+0x28);imptab=ne+u(ne+0x2a);mods=[]
        for i in range(u(ne+0x1e)):
            pos=imptab+u(modtab+i*2);mods.append(b[pos+1:pos+1+b[pos]].decode('ascii'))
        print('MODULES',mods)
        md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16)
        for i in range(u(ne+0x1c)):
            sec=ne+u(ne+0x22)+i*8;off,size,flags=struct.unpack_from('<3H',b,sec);off<<=u(ne+0x32);size=size or 65536
            if not off or not flags&0x100:continue
            if i==0:
                print('CPU DETECT RAW',b[off+0x19d:off+0x1cc].hex())
                md.skipdata=True
                for ins in md.disasm(b[off+0x19e:off+0x1cc],0x19e):print(hex(ins.address),ins.mnemonic,ins.op_str)
            if not flags&1:
                for match in re.finditer(b'\x0f\xa2',b[off:off+size]):
                    site=match.start();print('CPUID bytes',i+1,hex(site))
                    for ins in md.disasm(b[off+max(0,site-40):off+site+110],max(0,site-40)):print(hex(ins.address),ins.mnemonic,ins.op_str)
            rel=off+size;count=u(rel)
            for k in range(count):
                source,kind,site,mod,ordinal=struct.unpack_from('<BB3H',b,rel+2+k*8)
                if kind&3==1 and 1<=mod<=len(mods) and mods[mod-1]=='KERNEL' and ordinal==132:
                    print('GETWINFLAGS',i+1,hex(site))
                    for ins in md.disasm(b[off+site-1:off+site+130],site-1):print(hex(ins.address),ins.mnemonic,ins.op_str)
        for key,values in parse(out/'WINDOWS/SYSTEM.DAT'):
            if 'centralprocessor' in key.lower():print('CPU REGISTRY',key,[(n,k,d.hex() if k!=1 else d.rstrip(b'\0').decode('cp1252')) for n,k,d in values])
        continue
    pe=pefile.PE(data=b)
    print(label, 'base',hex(pe.OPTIONAL_HEADER.ImageBase))
    imports={}
    for lib in pe.DIRECTORY_ENTRY_IMPORT:
        for imp in lib.imports:
            if imp.name:imports[imp.address]=imp.name.decode()
    md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
    for section in pe.sections:
        if not section.Characteristics&0x20000000:continue
        instructions=list(md.disasm(section.get_data(),pe.OPTIONAL_HEADER.ImageBase+section.VirtualAddress))
        for i,ins in enumerate(instructions):
            hit=next((name for addr,name in imports.items() if hex(addr) in ins.op_str and name in ['GetSystemInfo','IsProcessorFeaturePresent']),None)
            if hit:
                print('CALL',hit)
                for q in instructions[max(0,i-8):i+55]:print(hex(q.address),q.mnemonic,q.op_str)
    for typ in pe.DIRECTORY_ENTRY_RESOURCE.entries:
        if typ.id!=6:continue
        for block in typ.directory.entries:
            for lang in block.directory.entries:
                data=pe.get_data(lang.data.struct.OffsetToData,lang.data.struct.Size);at=0
                for i in range(16):
                    n=struct.unpack_from('<H',data,at)[0];at+=2;s=data[at:at+n*2].decode('utf-16-le');at+=n*2
                    if re.search('386|486|Pentium|Processor|Intel|AMD|Cyrix',s,re.I):print('STRING',(block.id-1)*16+i,repr(s))
    for key,values in parse(out/'WINDOWS/SYSTEM.DAT'):
        if 'centralprocessor' in key.lower():
            print('CPU REGISTRY',key,[(n,k,d.hex() if k!=1 else d.rstrip(b'\0').decode('cp1252')) for n,k,d in values])
