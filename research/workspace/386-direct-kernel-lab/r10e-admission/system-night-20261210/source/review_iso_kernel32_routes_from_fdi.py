"""Classify closed selected-member FDI evidence without repeating extraction.
Active ISO identities are kept separate from installed Me11's eight-byte patch.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(D/'xp486-cpuid/tools/python')]
import pefile,pycdlib,capstone as C
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True;rows=[]
contracts=json.loads((N/'Interlocked-init-selector-contract.json').read_text());existing=[x for x in P.rglob('kernel32.dll') if not x.is_relative_to(N)]
for m in contracts['modules']:
 system=m['system'];dest=N/'active-ISO-KERNEL32-evidence'/system;cert=dest/'FDI-extraction.json';fdi=json.loads(cert.read_text());assert fdi['Microsoft_FDICopy_success'] and not fdi['callback_errors'] and len(fdi['extracted'])==1
 member=fdi['extracted'][0];path=dest/member['name']
 if not path.exists():path=next(x for x in existing if hashlib.sha256(x.read_bytes()).hexdigest()==member['sha256'])
 raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==member['sha256'];stock=Path(m['source']).read_bytes();assert hashlib.sha256(stock).hexdigest()==m['sha256']
 pe=pefile.PE(data=raw);op=pefile.PE(data=stock);assert pe.OPTIONAL_HEADER.ImageBase==op.OPTIONAL_HEADER.ImageBase
 label={'98fe':'Windows 98 FE','98se':'Windows 98 SE','me':'Windows Me'}[system];iso=D/(label+' - 386 ISA R6e experimental.iso');cabdir=P/'r6/media-e/cabs'/system/'validation';cab=Path(m['source']).parent.name+'.CAB'
 used={cab}|{e['name'].upper() for e in fdi['events'] if e['type']==4};cd=pycdlib.PyCdlib();cd.open(str(iso));cabrows=[]
 with iso.open('rb') as stream:
  for name in sorted(used):
   rec=cd.get_record(iso_path='/'+('WIN9X' if system=='me' else 'WIN98')+'/'+name);stream.seek(rec.extent_location()*2048);b=stream.read(rec.data_length);assert b==(cabdir/name).read_bytes();cabrows.append({'name':name,'extent':rec.extent_location(),'bytes':len(b),'SHA256':hashlib.sha256(b).hexdigest(),'ISO_byte_equal':True})
 cd.close();init=int(m['entry_RVA'],16);same_init=pe.get_data(init,51)==op.get_data(init,51);native=[];helpers=[]
 for ptr in m['pointers']:
  a=ptr['native_RVA'];body=pe.get_data(a,24);old=op.get_data(a,24);instructions=list(md.disasm(body,a))
  native.append({'entry_RVA':hex(a),'active_bytes_24':body.hex(),'stock_bytes_24':old.hex(),'default_slot':hex(ptr['pointer_RVA']),'default_value':hex(struct.unpack('<I',pe.get_data(ptr['pointer_RVA'],4))[0]),'stock_default_slow':struct.unpack('<I',pe.get_data(ptr['pointer_RVA'],4))[0]==ptr['initial_slow_VA']})
  hooks=[i for i in instructions if i.mnemonic=='jmp' and i.operands[0].type==C.x86.X86_OP_IMM and i.operands[0].imm>=op.OPTIONAL_HEADER.SizeOfImage]
  if hooks:
   i=hooks[0];h=i.operands[0].imm;hb=pe.get_data(h,0x90);hi=list(md.disasm(hb,h));prefix=bytearray(hb[:0x61]);assert prefix[0x5c]==0xe9;prefix[0x5d:0x61]=bytes(4)
   helpers.append({'hook_RVA':hex(i.address),'hook_bytes':i.bytes.hex(),'helper_RVA':hex(h),'helper_bytes_0x90':hb.hex(),
    'selector_prefix_normalized_SHA256':hashlib.sha256(prefix).hexdigest(),'static_CPUID_instructions':[hex(j.address) for j in hi if j.mnemonic=='cpuid'],
    'native_instruction_addresses':[hex(j.address) for j in hi if j.mnemonic in ['xadd','cmpxchg']],
    'contains_per_operation_CPU_probe':True})
 targets={p['native_RVA'] for p in m['pointers']};direct=[]
 for sec in pe.sections:
  b=sec.get_data();base=sec.VirtualAddress
  for j,opbyte in enumerate(b):
   t=None
   if opbyte in [0xe8,0xe9] and j+5<=len(b):t=base+j+5+int.from_bytes(b[j+1:j+5],'little',signed=True)
   elif opbyte in list(range(0x70,0x80))+[0xeb,0xe0,0xe1,0xe2,0xe3] and j+2<=len(b):t=base+j+2+int.from_bytes(b[j+1:j+2],'little',signed=True)
   elif opbyte==0x0f and j+6<=len(b) and 0x80<=b[j+1]<=0x8f:t=base+j+6+int.from_bytes(b[j+2:j+6],'little',signed=True)
   if t in targets:direct.append({'source_RVA':hex(base+j),'target_RVA':hex(t),'raw_match_not_automatically_code':True})
 refs=[]
 for ptr in m['pointers']:
  value=struct.pack('<I',ptr['native_VA']);at=raw.find(value);hits=[]
  while at>=0:hits.append(hex(pe.get_rva_from_offset(at)));at=raw.find(value,at+1)
  refs.append({'native_entry_RVA':hex(ptr['native_RVA']),'raw_absolute_VA_references':hits})
 aliases=[e.ordinal for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if e.address in targets]
 retained=path
 for x in existing:
  if x.stat().st_size==len(raw) and hashlib.sha256(x.read_bytes()).hexdigest()==member['sha256']:
   assert x.read_bytes()==raw;retained=x
   if path.resolve().is_relative_to(N.resolve()):path.unlink()
   break
 rows.append({'system':system,'ISO':str(iso),'FDI_certificate':str(cert),'FDI_certificate_SHA256':hashlib.sha256(cert.read_bytes()).hexdigest(),'CABs_compared_to_ISO':cabrows,
 'payload_SHA256':member['sha256'],'payload_content_reference':str(retained),'stock_SHA256':m['sha256'],'file_bytes':len(raw),'stock_file_bytes':len(stock),
 'classification':'entire_stock_DLL' if raw==stock else 'guarded_native_tails_with_CPU_helpers' if len(helpers)==4 else 'other_changes',
 'initializer_identical_to_stock':same_init,'native_entries':native,'helpers':helpers,'all_raw_near_transfers_to_native_entries':direct,'raw_VA_references':refs,'exports_directly_aliasing_native_entries':aliases,
 'whole_stock_replacement_would_remove_file_bytes':len(raw)-len(stock),'SizeOfImage_difference':pe.OPTIONAL_HEADER.SizeOfImage-op.OPTIONAL_HEADER.SizeOfImage,
 'global_indirect_entry_or_runtime_slot_writer_closure':False})
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,
 'important_identity_distinction':'Installed Me11 has the older eight-byte fast-entry JMP redirections. Active FE/SE ISO payloads are stock; active Me ISO must be assessed by its own extended helper implementation.',
 'candidate_policy':'No new initializer assumed necessary. Consider complete stock restoration only after confirming actual ISO CPU flags, legitimate dispatch entries and CPU-profile regressions. Never use installed Me11 timing as if it measured the active ISO helper path.',
 'candidate_binary_written':False,'ISO_CAB_Windows_disk_modified':False,'admitted':False}
p=N/'KERNEL32-active-ISO-native-route-review.json';assert not p.exists();p.write_text(json.dumps(r,indent=2),encoding='utf-8');print(json.dumps([{'system':x['system'],'classification':x['classification'],'helpers':len(x['helpers']),'file_growth':x['whole_stock_replacement_would_remove_file_bytes'],'direct_raw_matches':len(x['all_raw_near_transfers_to_native_entries'])} for x in rows]))
