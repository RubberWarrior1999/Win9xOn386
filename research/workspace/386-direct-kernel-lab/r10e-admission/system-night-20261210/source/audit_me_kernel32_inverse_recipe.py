"""Certify complete delta footprint and in-memory reversibility; write no DLL."""
from pathlib import Path
import sys,json,struct,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import pefile
m=next(x for x in json.loads((N/'Interlocked-init-selector-contract.json').read_text())['modules'] if x['system']=='me')
r=next(x for x in json.loads((N/'KERNEL32-active-ISO-native-route-review.json').read_text())['modules'] if x['system']=='me')
active=Path(r['payload_content_reference']).read_bytes();stock=Path(m['source']).read_bytes()
assert hashlib.sha256(active).hexdigest()==r['payload_SHA256'] and hashlib.sha256(stock).hexdigest()==m['sha256']
pe=pefile.PE(data=active);old=pefile.PE(data=stock);allowed=[];fields=[]
def field(obj,prior,name):
 a=obj.get_field_absolute_offset(name);size=obj.get_field_absolute_offset(obj.__keys__[[x[0] for x in obj.__keys__].index(name)+1][0])-a if name!='CheckSum' else 4
 # All selected fields are DWORDs; do not infer arbitrary ABI field sizes.
 size=4;allowed.append((a,a+size));fields.append({'name':name,'file_offset':hex(a),'old_bytes':stock[a:a+size].hex(),'active_bytes':active[a:a+size].hex()})
field(pe.OPTIONAL_HEADER,old.OPTIONAL_HEADER,'SizeOfImage');field(pe.OPTIONAL_HEADER,old.OPTIONAL_HEADER,'CheckSum')
field(pe.OPTIONAL_HEADER.DATA_DIRECTORY[5],old.OPTIONAL_HEADER.DATA_DIRECTORY[5],'VirtualAddress')
for name in ['Misc','SizeOfRawData','Characteristics']:field(pe.sections[-1],old.sections[-1],name)
hooks=[]
for p,h in zip(m['pointers'],r['helpers']):
 a=int(h['hook_RVA'],16);end=p['initial_slow_RVA'];lo=old.get_offset_from_rva(a);hi=old.get_offset_from_rva(end)
 assert pe.get_offset_from_rva(a)==lo and 0<hi-lo<=7
 allowed.append((lo,hi));hooks.append({'native_instruction_RVA':hex(a),'file_offset':hex(lo),'length':hi-lo,
  'stock_bytes':stock[lo:hi].hex(),'active_bytes':active[lo:hi].hex(),'helper_RVA':h['helper_RVA']})
differences=[a for a,(x,y) in enumerate(zip(active,stock)) if x!=y]
unclassified=[a for a in differences if not any(lo<=a<hi for lo,hi in allowed)]
assert not unclassified and len(active)-len(stock)==4096
tail=active[len(stock):];assert tail[0x240:]==bytes(len(tail)-0x240)
assert pe.OPTIONAL_HEADER.DATA_DIRECTORY[5].Size==old.OPTIONAL_HEADER.DATA_DIRECTORY[5].Size==0
assert pe.FILE_HEADER.Characteristics&1 and old.FILE_HEADER.Characteristics&1
rebuilt=bytearray(active[:len(stock)])
for lo,hi in allowed:rebuilt[lo:hi]=stock[lo:hi]
assert bytes(rebuilt)==stock
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'active_SHA256':r['payload_SHA256'],'stock_SHA256':m['sha256'],
 'original_prefix_different_bytes':len(differences),'unclassified_differences':unclassified,'PE_fields':fields,'hooks':hooks,
 'appended_file_bytes':len(tail),'appended_nonzero_bytes':sum(x!=0 for x in tail),'helper_allocation_extent_bytes':0x240,
 'unused_appended_zero_bytes':len(tail)-0x240,'resources_original_payload_unchanged':True,
 'resource_section_original_protection':hex(old.sections[-1].Characteristics),'resource_section_active_protection':hex(pe.sections[-1].Characteristics),
 'reversal_recipe':['Require exact active SHA256 before applying','Restore the six DWORD header fields and four fast-body windows from recorded stock bytes',
  'Truncate only the certified appended 4096-byte page','Require resulting SHA256 to equal exact stock SHA256'],
 'in_memory_reversal_byte_equal_stock':True,'new_DLL_written':False,'ISO_CAB_Windows_disk_modified':False,
 'potential_file_and_image_virtual_bytes_removed':4096,'actual_working_set_saving_not_measured':True,
 'relocations_stripped_in_both':True,'empty_relocation_directory_RVA_is_not_an_added_relocation':True,
 'admitted':False,'remaining':['CPU detection and public/private dispatch assumptions','Indirect entries and runtime slot writers',
 'Native component timing','Windows fault recovery, installation, reboot, applications and stability regressions']}
p=N/'Me-KERNEL32-complete-delta-and-inverse-recipe.json';assert not p.exists();p.write_text(json.dumps(out,indent=2));print(json.dumps({k:out[k] for k in ['original_prefix_different_bytes','unclassified_differences','appended_file_bytes','in_memory_reversal_byte_equal_stock','new_DLL_written']}))
