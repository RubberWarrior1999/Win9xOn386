"""Prepare a small inverse recipe in memory; retain helpers, mappings and ISO."""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import pefile
recipe=json.loads((N/'Me-KERNEL32-complete-delta-and-inverse-recipe.json').read_text())
review=next(x for x in json.loads((N/'KERNEL32-active-ISO-native-route-review.json').read_text())['modules'] if x['system']=='me')
raw=Path(review['payload_content_reference']).read_bytes();assert hashlib.sha256(raw).hexdigest()==recipe['active_SHA256']
b=bytearray(raw);patches=[]
for h in recipe['hooks']:
 a=int(h['file_offset'],16);old=bytes.fromhex(h['active_bytes']);new=bytes.fromhex(h['stock_bytes']);assert b[a:a+len(old)]==old and len(old)==len(new)
 b[a:a+len(new)]=new;patches.append(dict(file_offset=hex(a),RVA=h['native_instruction_RVA'],expected=old.hex(),replacement=new.hex()))
before_checksum=hashlib.sha256(b).hexdigest();pe=pefile.PE(data=bytes(b));a=pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum');checksum=pe.generate_checksum()
patches.append(dict(file_offset=hex(a),RVA=hex(a),expected=raw[a:a+4].hex(),replacement=struct.pack('<I',checksum).hex(),meaning='PE checksum only'))
struct.pack_into('<I',b,a,checksum);after=pefile.PE(data=bytes(b));prior=pefile.PE(data=raw)
assert len(b)==len(raw) and after.generate_checksum()==after.OPTIONAL_HEADER.CheckSum
assert after.OPTIONAL_HEADER.SizeOfImage==prior.OPTIONAL_HEADER.SizeOfImage
assert [s.__pack__() for s in after.sections]==[s.__pack__() for s in prior.sections]
assert [(x.VirtualAddress,x.Size) for x in after.OPTIONAL_HEADER.DATA_DIRECTORY]==[(x.VirtualAddress,x.Size) for x in prior.OPTIONAL_HEADER.DATA_DIRECTORY]
rsrc=prior.sections[-1];lo=rsrc.PointerToRawData;assert b[lo:]==raw[lo:]
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'profile':'unadmitted Performance candidate, public native-window restoration only',
 'expected_active_file_SHA256':recipe['active_SHA256'],'result_SHA256_before_checksum':before_checksum,
 'result_SHA256_with_recomputed_checksum':hashlib.sha256(b).hexdigest(),'file_bytes_unchanged':len(b),
 'changed_code_window_bytes':sum(h['length'] for h in recipe['hooks']),'changed_total_byte_values':sum(x!=y for x,y in zip(raw,b)),
 'patches':patches,'all_section_headers_data_directories_and_SizeOfImage_unchanged':True,
 'resource_permissions_and_all_original_helpers_byte_identical':True,'helpers_not_marked_free_or_obsolete':True,
 'hypothetical_native_public_path_effect':'Four per-operation detours/probes bypassed; original opcode and RET addresses restored. Helper entry points remain available unchanged.',
 '386_public_slow_path_expected_effect_when_WF_CPU386_correct':'None; no call-frequency or whole-system saving claimed',
 'difference_from_full_stock_restoration':'Zero file/image-byte recovery; preserves .rsrc permissions/mapping, all helper targets and resource data. Full stock restoration is a distinct later resource-reclamation candidate.',
 'remaining':['Fresh CPU-flag/slot binding on current Windows','Native timing on target CPUs','Windows fault recovery and regression','Legitimate native-entry assumptions'],
 'candidate_DLL_written':False,'ISO_CAB_Windows_disk_modified':False,'admitted':False}
p=N/'Me-KERNEL32-minimal-native-window-recipe.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps({'code_window_bytes':out['changed_code_window_bytes'],'changed_values':out['changed_total_byte_values'],'new_DLL_written':False,'result_SHA256':out['result_SHA256_with_recomputed_checksum']}))
