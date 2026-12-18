"""Reproducible entry-range counts, separate from incompatible-opcode counts."""
from pathlib import Path
import sys,json
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-media'
sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'));import pefile,capstone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);rows=[]
def count(name,original,patched,sites,unsupported):
 pe=pefile.PE(data=original);items=[]
 for entry,size in sites:
  off=pe.get_offset_from_rva(entry);before=original[off:off+size+15];after=patched[off:off+size+15];ins=[i for i in md.disasm(before,entry)if i.address<entry+size];assert sum(i.size for i in ins)>=size
  changed=sum(bytes(i.bytes)!=after[i.address-entry:i.address-entry+i.size]for i in ins)
  items.append({'RVA':hex(entry),'overwritten_bytes':size,'original_instruction_positions':len(ins),'original_instruction_encodings_changed':changed})
 rows.append({'file':name,'entry_sites':len(sites),'original_positions_in_entry_ranges':sum(x['original_instruction_positions']for x in items),'original_encodings_changed_in_entry_ranges':sum(x['original_instruction_encodings_changed']for x in items),'incompatible_opcode_instances':unsupported,'sites':items})
for x in json.loads((R/'reports/se-runtime-complete-audit/runtime-patch-manifest.json').read_text()):
 old=R/'reports/se-runtime-complete-audit/original'/x['file'];new=Path(x['patched_file'])
 count(old.name,old.read_bytes(),new.read_bytes(),[(int(p['entry_rva'],0),int(p['size'],0))for p in x['patches']],{'CMPXCHG':x['unsupported_cmpxchg_instances']})
for name,sites,ops in [('MSXML',[(0x194b,5),(0x13d5,5)],{'CMPXCHG':1,'XADD':1}),('MSJAVA',[(0x1448,18)],{'CMPXCHG':1})]:
 base=R/'reports/se-msxml-load-error';count(name+'.DLL',(base/(name+'.DLL')).read_bytes(),(base/'runtime-patch'/(name+'-386.DLL')).read_bytes(),sites,ops)
positions=sum(x['original_positions_in_entry_ranges']for x in rows);changed=sum(x['original_encodings_changed_in_entry_ranges']for x in rows);entries=sum(x['entry_sites']for x in rows)
report={'scope':'Original instruction positions and exact encodings intersecting overwritten entry ranges, including partially overwritten entry instructions; new helper/trampoline instructions and PE metadata changes excluded. A displaced instruction is counted as encoding changed at its old address even when semantically retained in the trampoline.','runtime_files':rows,'runtime_entry_sites':entries,'runtime_original_positions_in_entry_ranges':positions,'runtime_original_encodings_changed_at_entries':changed,'runtime_incompatible_opcode_instances':{'CMPXCHG':24,'XADD':1},'separate_SYSDM_JE_instructions_changed':2,'separate_W98SETUP_TEST_instructions_changed':1,'entry_sites_including_installer_and_CPU_name':entries+3,'original_positions_in_entry_ranges_including_installer_and_CPU_name':positions+3,'original_encodings_changed_at_entries_including_installer_and_CPU_name':changed+3}
(O/'instruction-counts.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items()if k not in['runtime_files','scope']},indent=2))
