"""Small code fingerprint from the certified Me11 disk; fixed-base aware."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent
sys.path[:0]=[str(D/'xp486-cpuid/tools/python')]
import pefile
ns={'__name__':'readonly_FAT_runtime_contract'}
exec(compile((P/'r6/source/win9x-r6-fat.py').read_text(),'preserved-readonly-FAT','exec'),ns)
f=ns['Fat16'](E/'windows/me-apps-11/disk.img')
try:raw=f.read('WINDOWS/SYSTEM/KERNEL32.DLL')
finally:f.close()
expected='ac9bf4fc4f6d03e1ccc1f0a9293b3e5d196aa9d8bad825629ab533f65e804a25'
assert hashlib.sha256(raw).hexdigest()==expected
pe=pefile.PE(data=raw);start=0x4310;length=0xc0;region=pe.get_data(start,length);assert len(region)==length
relocations=[]
for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]):
 for r in block.entries:
  if start<=r.rva<start+length:
   assert r.type==3 and r.rva+4<=start+length
   relocations.append(r.rva-start)
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_module_SHA256':expected,
 'preferred_image_base':pe.OPTIONAL_HEADER.ImageBase,'start_RVA':start,'length':length,
 'bytes':region.hex(),'HIGHLOW_offsets_in_region':relocations,
 'fixed_base_required':not hasattr(pe,'DIRECTORY_ENTRY_BASERELOC'),
 'PE_characteristics':hex(pe.FILE_HEADER.Characteristics),
 'relocation_rule':'When PE relocations are absent, require actual base=preferred base. Otherwise apply only recorded HIGHLOW fields.',
 'preflight_negative':'The initial harness assumed DIRECTORY_ENTRY_BASERELOC existed; this fixed-base KERNEL32 has stripped relocations (directory0/0, characteristics0x210f). No VM was started and no bytes written.',
 'scope':'Exact live Interlocked code-region fingerprint, including the existing four short fallback JMPs; dispatch data slots intentionally checked separately.',
 'disk_written':False,'new_VM_started':False}
(N/'Me11-KERNEL32-live-byte-contract.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps({'region_bytes':length,'HIGHLOW_fields':len(relocations)}))
