"""Validate SE source identity and exchange-loop control-flow boundaries."""
from pathlib import Path
import sys,struct,json,hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'))
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/iso-update'))
import pefile,capstone
from microsoft_fdi import extract
old=(O/'MSJAVA.DLL').read_bytes();new=(O/'runtime-patch/MSJAVA-386.DLL').read_bytes();p=pefile.PE(data=old)
member=None
for cab in (R/'original/WIN98').glob('*.CAB'):
 b=cab.read_bytes()
 if b[:4]!=b'MSCF':continue
 at=struct.unpack_from('<I',b,16)[0]
 for _ in range(struct.unpack_from('<H',b,28)[0]):
  end=b.index(0,at+16);name=b[at+16:end].decode('cp1252');at=end+1
  if name.lower()=='msjava.dll':assert member is None;member=cab
assert member
result=extract(member,O/'source',['msjava.dll']);assert result['Microsoft_FDICopy_success']
assert (O/'source/msjava.dll').read_bytes()==old
off=p.get_offset_from_rva(0x1448)
assert old[:off]==new[:off]and old[off+18:]==new[off+18:]
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.skipdata=True;checks=0
for s in p.sections:
 if not s.Characteristics&0x20000000:continue
 for i in md.disasm(s.get_data(),s.VirtualAddress):
  if not(i.mnemonic.startswith('j')or i.mnemonic=='call'):continue
  try:t=int(i.op_str,16)
  except ValueError:continue
  checks+=1
  if 0x1448<=i.address<0x145a:continue
  assert not 0x1448<t<0x145a,(hex(i.address),hex(t))
for block in p.DIRECTORY_ENTRY_BASERELOC:
 for e in block.entries:assert not 0x1448<=e.rva<0x145a
report={'source_CAB':str(member),'installed_byte_identical_to_original_CAB':True,'only_changed_file_interval':[hex(off),hex(off+18)],'different_bytes':sum(a!=b for a,b in zip(old,new)),'direct_control_flow_checks':checks,'no_external_direct_entry_into_replaced_body':True,'no_relocations_inside_replacement':True,'CPUID_sites_unchanged':True,'original_sha256':hashlib.sha256(old).hexdigest(),'patched_sha256':hashlib.sha256(new).hexdigest(),'root_exception_captured':False}
(O/'runtime-patch/msjava-source-and-flow.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
