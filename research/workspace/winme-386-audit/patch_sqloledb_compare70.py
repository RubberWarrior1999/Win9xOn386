from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'patch_shlwapi_compare70.py').read_text()
s=s.replace("'installed/WINDOWS/SYSTEM/SHLWAPI.DLL'","'regsvr32-sqloledb-live/installed/PROGRA~1/COMMON~1/SYSTEM/OLEDB~1/SQLOLEDB.DLL'")
s=s.replace('SHLWAPI','SQLOLEDB').replace('shlwapi','sqloledb').replace('0x1164','0x65048').replace('0x139c','0x65020').replace('0x172a5','0x1d1e')
s=s.replace('558bec8b4d088b550c8b4510f00fb1115dc20c00','558bec568b75088b45108b4d0cf00fb10e5e5dc20c00')
s=s.replace('0x50000','0x85000').replace('0x4f000','0x84000').replace('0x631972b1','0x75371d2b').replace('0x63180000','0x75370000')
exec(compile(s,str(__file__),'exec'))
import capstone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.skipdata=True;checks=0
for i in md.disasm(original[text.PointerToRawData:text.PointerToRawData+text.Misc_VirtualSize],text.VirtualAddress):
 if i.mnemonic.startswith('j')or i.mnemonic=='call':
  try:t=int(i.op_str,16)
  except ValueError:continue
  checks+=1;assert not src_rva<t<src_rva+5
for block in pe.DIRECTORY_ENTRY_BASERELOC:
 for rel in block.entries:assert not src_rva<=rel.rva<src_rva+5
report['direct_branch_checks']=checks;report['relocations_unchanged']=True
(out/'sqloledb-compare-patch.json').write_text(json.dumps(report,indent=2));print('Direct branches verified:',checks)
