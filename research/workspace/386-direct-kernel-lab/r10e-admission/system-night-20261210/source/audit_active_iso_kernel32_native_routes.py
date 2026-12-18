"""Read-only three-ISO KERNEL32 route audit and in-RAM stock restoration plan.
FDI's small extracted members are discarded only when a byte-identical existing
project file is verified; unique evidence is retained. No CAB/ISO/disk changes.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(D/'xp486-cpuid/tools/python'),str(D/'386-cpu-identification-audit/iso-update'),str(N.parent/'source')]
from resources import require
require('three-ISO-KERNEL32-route-audit',4_000_000)
import pycdlib,pefile
from microsoft_fdi import extract
contracts=json.loads((N/'Interlocked-init-selector-contract.json').read_text());rows=[]
existing=[x for x in P.rglob('kernel32.dll') if not x.is_relative_to(N)]
for m in contracts['modules']:
 system=m['system'];label={'98fe':'Windows 98 FE','98se':'Windows 98 SE','me':'Windows Me'}[system];sub='WIN9X' if system=='me' else 'WIN98'
 iso=D/(label+' - 386 ISA R6e experimental.iso');cabdir=P/'r6/media-e/cabs'/system/'validation';cab=Path(m['source']).parent.name+'.CAB'
 dest=N/'active-ISO-KERNEL32-evidence'/system;assert not dest.exists();dest.mkdir(parents=True)
 fdi=extract(cabdir/cab,dest,['kernel32.dll']);assert fdi['Microsoft_FDICopy_success'] and not fdi['callback_errors'] and len(fdi['extracted'])==1
 member=fdi['extracted'][0];file=dest/member['name'];assert file.resolve().is_relative_to(dest.resolve()) and file.name.lower()=='kernel32.dll';data=file.read_bytes();assert hashlib.sha256(data).hexdigest()==member['sha256']
 used={cab}|{e['name'].upper() for e in fdi['events'] if e['type']==4};c=pycdlib.PyCdlib();c.open(str(iso));cabs=[]
 with iso.open('rb') as stream:
  for name in sorted(used):
   rec=c.get_record(iso_path='/'+sub+'/'+name);stream.seek(rec.extent_location()*2048);x=stream.read(rec.data_length);expected=(cabdir/name).read_bytes();assert x==expected
   cabs.append({'name':name,'bytes':len(x),'extent':rec.extent_location(),'SHA256':hashlib.sha256(x).hexdigest(),'ISO_byte_equal':True})
 c.close();stock=Path(m['source']).read_bytes();assert hashlib.sha256(stock).hexdigest()==m['sha256'];pe=pefile.PE(data=stock);patched=pefile.PE(data=data)
 assert len(data)==len(stock) and pe.OPTIONAL_HEADER.ImageBase==patched.OPTIONAL_HEADER.ImageBase
 diffs=[i for i,(a,b) in enumerate(zip(stock,data)) if a!=b];planned=[];expected_diffs=[];targets={p['native_RVA'] for p in m['pointers']}
 for ptr in m['pointers']:
  a=ptr['native_RVA'];off=pe.get_offset_from_rva(a);expected_diffs.extend([off,off+1]);before=data[off:off+2];after=stock[off:off+2]
  assert before==bytes([0xeb,(ptr['initial_slow_RVA']-a-2)&255])
  assert patched.get_data(ptr['pointer_RVA'],4)==pe.get_data(ptr['pointer_RVA'],4)==struct.pack('<I',ptr['initial_slow_VA'])
  planned.append({'RVA':hex(a),'file_offset':hex(off),'current':before.hex(),'stock_restoration':after.hex(),'default_pointer_RVA':hex(ptr['pointer_RVA']),'default_pointer_value':hex(ptr['initial_slow_VA'])})
 assert sorted(diffs)==sorted(expected_diffs) and len(diffs)==8
 restoration=bytearray(data)
 for pos in diffs:restoration[pos]=stock[pos]
 assert bytes(restoration)==stock
 init=int(m['entry_RVA'],16);assert patched.get_data(init,51)==pe.get_data(init,51)==bytes.fromhex(m['original_hex'])
 absolute=[]
 for ptr in m['pointers']:
  needle=struct.pack('<I',ptr['native_VA']);a=stock.find(needle);hits=[]
  while a>=0:hits.append({'file_offset':hex(a),'RVA':hex(pe.get_rva_from_offset(a))});a=stock.find(needle,a+1)
  absolute.append({'native_RVA':hex(ptr['native_RVA']),'all_raw_VA_occurrences':hits})
 direct=[]
 for sec in pe.sections:
  b=sec.get_data();base=sec.VirtualAddress
  for j,op in enumerate(b):
   forms=[]
   if op in [0xe8,0xe9] and j+5<=len(b):forms.append((j+5+int.from_bytes(b[j+1:j+5],'little',signed=True),'rel32'))
   if op in list(range(0x70,0x80))+[0xeb,0xe0,0xe1,0xe2,0xe3] and j+2<=len(b):forms.append((j+2+int.from_bytes(b[j+1:j+2],'little',signed=True),'rel8'))
   if op==0x0f and j+6<=len(b) and 0x80<=b[j+1]<=0x8f:forms.append((j+6+int.from_bytes(b[j+2:j+6],'little',signed=True),'Jcc_rel32'))
   for offset,kind in forms:
    if base+offset in targets:direct.append({'source_RVA':hex(base+j),'target_RVA':hex(base+offset),'encoding':kind,'raw_match_not_automatically_code':True})
 aliases=[{'ordinal':e.ordinal,'name':e.name.decode(errors='replace') if e.name else None,'RVA':hex(e.address)} for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if e.address in targets]
 duplicate=None
 for candidate in existing:
  if candidate.stat().st_size==len(data) and hashlib.sha256(candidate.read_bytes()).hexdigest()==member['sha256']:
   assert candidate.read_bytes()==data;duplicate=candidate;break
 retained=str(file)
 if duplicate is not None:
  assert file.resolve().is_relative_to(N.resolve()) and file.name.lower()=='kernel32.dll';file.unlink();retained=str(duplicate)
 rows.append({'system':system,'ISO':str(iso),'FDI_result':fdi,'CABs_compared_to_ISO':cabs,'payload_SHA256':member['sha256'],'verified_payload_content_reference':retained,
  'temporary_duplicate_removed_only_after_byte_comparison':duplicate is not None,'stock_SHA256':m['sha256'],'whole_DLL_diff_bytes':8,'initializer_identical_to_stock':True,
  'restoration_plan_only':planned,'in_RAM_restoration_equals_entire_stock_DLL':True,'all_raw_native_entry_VA_references':absolute,'all_byte_direct_near_transfer_matches':direct,'exports_aliasing_private_native_entries':aliases,
  'fixed_base_required':bool(pe.FILE_HEADER.Characteristics&1),'global_computed_entry_and_slot_writer_closure':False})
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,'proposal':'Consider removing obsolete unconditional fast-entry JMPs rather than adding a new initializer, only after current CPU386 dispatch and complete valid-entry/slot contracts are demonstrated.',
 'CPU386_condition':'If original WF_CPU386 bit4 is set and initial slow slots remain unchanged, public Interlocked stubs already choose the stock386 path; a new AC selector has no assumed per-call saving.',
 'CPU486_condition':'Restoring original entry bytes would make the stock native path available when selected; no measured speedup or fresh486Windows regression is claimed.',
 'remaining':['Fresh live CPU386 initialization and dispatch frequency','Computed/external direct-entry and slot-writer closure','CPU486+ native route compatibility and private regressions'],
 'candidate_DLL_written':False,'Windows_disk_CAB_or_ISO_modified':False,'admitted':False}
p=N/'KERNEL32-native-route-restoration-review.json';assert not p.exists();p.write_text(json.dumps(r,indent=2),encoding='utf-8');print(json.dumps([{'system':x['system'],'diff':x['whole_DLL_diff_bytes'],'raw_direct_matches':len(x['all_byte_direct_near_transfer_matches']),'stock_identity_after_in_RAM_restoration':True} for x in rows]))
