"""Hash-grounded stock/private disk audit; static CFG is not execution evidence."""
from pathlib import Path
import sys,json,hashlib,collections,datetime,struct
N=Path(__file__).resolve().parents[1]; E=N.parent;P=E.parent;D=P.parent
sys.path[:0]=[str(D/'xp486-cpuid/tools/python')]
import pefile,capstone
MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True
names=['InterlockedIncrement','InterlockedDecrement','InterlockedExchange','InterlockedExchangeAdd','InterlockedCompareExchange']
stocks={'98fe':P/'full-audit/stock/98fe/WIN98_33/kernel32.dll',
 '98se':P/'full-audit/stock/98se/WIN98_31/kernel32.dll',
 'me':P/'full-audit/stock/me/WIN_11/kernel32.dll'}
def sha(b):return hashlib.sha256(b).hexdigest()
def decode(raw,pe,start,limit=192):
 rows=[];pc=start;end=start+limit
 while pc<end:
  try:b=pe.get_data(pc,min(16,end-pc)); ins=next(MD.disasm(b,pc))
  except (StopIteration,pefile.PEFormatError):break
  row={'rva':hex(pc),'bytes':bytes(ins.bytes).hex(),'asm':ins.mnemonic+' '+ins.op_str}
  if bytes(ins.bytes)==b'\xcd\x20':
   service=pe.get_data(pc+2,4)
   if len(service)!=4:break
   row.update(VxD_service_bytes=service.hex(),VxD_service_id=hex(int.from_bytes(service,'little')),
              note='inline service DWORD is data, not four subsequent instructions')
   pc+=6
  else:pc+=ins.size
  rows.append(row)
  # Stock functions are tiny. Preserve a bounded suffix for their internal slow paths.
  if ins.mnemonic in ['ret','retf'] and pc-start>90:break
 return rows
def audit(tag,path,raw):
 pe=pefile.PE(data=raw);exports={s.name.decode('ascii','replace'):s for s in pe.DIRECTORY_ENTRY_EXPORT.symbols if s.name}
 found={k:v for k,v in exports.items() if 'interlocked' in k.lower()}; funcs=[]
 for name,s in sorted(found.items(),key=lambda kv:kv[1].address):
  rows=decode(raw,pe,s.address,96)
  funcs.append({'name':name,'ordinal':s.ordinal,'entry_RVA':hex(s.address),
   'forwarder':s.forwarder.decode() if s.forwarder else None,
   'entry_32_bytes':pe.get_data(s.address,32).hex(),'bounded_disassembly':rows,
   'executed_in_Windows_this_session':False})
 return {'system':tag,'path':str(path),'sha256':sha(raw),'image_base':hex(pe.OPTIONAL_HEADER.ImageBase),
  'file_bytes':len(raw),'exported_Interlocked_count':len(found),'functions':funcs,
  'expected_five_exports_present':all(n in found for n in names),
  'scope':'On-disk bytes only. Bounded disassembly includes suffixes, not proven function ownership or dynamic reachability.'}
rows=[audit(system,path,path.read_bytes()) for system,path in stocks.items()]
ns={'__name__':'readonly_preserved_FAT16'}
exec(compile((P/'r6/source/win9x-r6-fat.py').read_text(),'<preserved FAT16>','exec'),ns)
disk=E/'windows/me-apps-11/disk.img';f=ns['Fat16'](disk)
try:
 raw=f.read('WINDOWS/SYSTEM/KERNEL32.DLL');assert raw
 rows.append(audit('me11-private-on-disk',str(disk)+'::WINDOWS/SYSTEM/KERNEL32.DLL',raw))
finally:f.close()
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,
 'resident_bytes_compared':False,'guest_disk_written':False,'new_binary_written':False,
 'claims':['XCHG memory exchange is already present in stock Exchange; do not count it as a new optimization.',
 'A conditional CMPXCHG is not an unconditional exchange loop.',
 'INT20 service DWORDs must not be decoded as normal code.',
 'A CPU test or fallback present on disk is not evidence of its runtime frequency.']}
(N/'Interlocked-disk-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
for row in rows:
 print(row['system'],row['sha256'],[(x['name'],x['entry_RVA'],x['entry_32_bytes']) for x in row['functions']])
