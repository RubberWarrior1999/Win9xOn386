"""Audit SE equivalents of Me repair components and data-provider dependencies."""
from pathlib import Path
import sys,json,hashlib,collections
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-complete-audit';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'))
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
import pefile,capstone
names={'VMM32.VXD','VMM.VXD','NTKERN.VXD','KERNEL32.DLL','SHLWAPI.DLL','TCPIP.SYS','MSXML.DLL','MSDART32.DLL','ODBC32.DLL','SQLOLEDB.DLL','MTXDM.DLL','MSJAVA.DLL','MSOERT2.DLL','OLEDB32.DLL','MSADO15.DLL','MSDASQL.DLL','MSORCL32.DLL','MSADC.DLL','MSADCE.DLL','MSDATL2.DLL','MSDAPS.DLL','MSDAORA.DLL','MSDAER.DLL','MSJETOLE.DLL','MSJET40.DLL'}
rows=[];seen=set();md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.skipdata=True
with (R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img').open('rb')as f:
 def walk(path,depth=0):
  try:d=locate(f,path)[2]
  except AssertionError:return
  for at in range(0,len(d),32):
   e=d[at:at+32]
   if not e[0]:break
   if e[0]==229 or e[11]==15 or e[11]&8:continue
   n=e[:8].decode('cp437').strip();ext=e[8:11].decode('cp437').strip();name=n+('.'+ext if ext else '')
   if n in ['.','..']:continue
   if e[11]&16:
    if depth<6:walk(path+(name,),depth+1)
    continue
   if name not in names:continue
   data=locate(f,path+(name,))[0];dest=O/'original'/Path(*path)/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data);seen.add(name)
   row={'file':'/'.join(path+(name,)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'source_snapshot':str(dest),'sites':[],'format':'not PE; separate loader/VxD audit required'}
   try:p=pefile.PE(data=data)
   except pefile.PEFormatError:rows.append(row);continue
   row['format']='PE';row['image_base']=hex(p.OPTIONAL_HEADER.ImageBase);row['imports']={i.name.decode():hex(i.address-p.OPTIONAL_HEADER.ImageBase)for group in getattr(p,'DIRECTORY_ENTRY_IMPORT',[])for i in group.imports if i.name in [b'GetModuleHandleA',b'GetProcAddress',b'InterlockedCompareExchange',b'InterlockedExchangeAdd']}
   row['registration_export']=any(i.name==b'DllRegisterServer'for i in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[]))
   for section in p.sections:
    if not section.Characteristics&0x20000000:continue
    ins=list(md.disasm(section.get_data(),section.VirtualAddress))
    for idx,i in enumerate(ins):
     if i.mnemonic in ['cmpxchg','lock cmpxchg','xadd','lock xadd','bswap','cpuid','cmpxchg8b','lock cmpxchg8b']:
      row['sites'].append({'rva':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'context':[{'rva':hex(v.address),'bytes':v.bytes.hex(),'instruction':v.mnemonic+' '+v.op_str}for v in ins[max(0,idx-3):idx+4]],'execution_proven':False})
   row['instruction_counts']=dict(collections.Counter(s['instruction'].split(' dword')[0]if 'dword' in s['instruction']else s['instruction'].split()[0]for s in row['sites']))
   rows.append(row);print(name,len(row['sites']),flush=True)
 walk(('WINDOWS','SYSTEM'));walk(('PROGRA~1','COMMON~1','SYSTEM'))
report={'scope':'SE equivalents of all historical Me runtime repair binaries plus data-provider registration dependencies. Executable section disassembly is a candidate inventory, not proof that every site runs on 386.','requested_components':sorted(names),'not_present':sorted(names-seen),'files':rows}
(O/'inventory.json').write_text(json.dumps(report,indent=2));print('Saved audit:',len(rows),'files; absent:',sorted(names-seen))
