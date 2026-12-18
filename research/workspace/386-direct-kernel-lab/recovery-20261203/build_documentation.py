"""Consolidate preserved patch evidence without rewriting historical claims."""
from pathlib import Path
import json,hashlib,re,shutil,collections
ROOT=Path(__file__).resolve().parent;DOWNLOADS=ROOT.parents[1];LAB=ROOT.parent;HISTORY=ROOT/'history';SOURCE=ROOT/'source-history'
SYSTEMS=['98fe','98se','me'];LABELS={'98fe':'Windows 98 FE','98se':'Windows 98 SE','me':'Windows Me'}
SELECTED_ISOS={s:DOWNLOADS/(LABELS[s]+' - 386 ISA R6e experimental.iso')for s in SYSTEMS}
SELECTED_DISKS={'98fe':LAB/'r6/bench/98fe-glustrict-1/disk.img','98se':None,'me':LAB/'r6/bench/me-glustrict-1/disk.img'}
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def hashfile(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2),encoding='utf-8')
def phase(path):
 text=path.as_posix().lower()
 for name in['r9-maximum-performance','r8-prefix-movzx','r7-exception-audit']:
  if name in text:return name.split('-')[0].upper()+' research only; not in active ISO'
 if '/r6/'in text:return 'R6 through R6e; exact final scope is identified in source'
 if '/r5/'in text:return 'R5'
 if '/r4/'in text:return 'R4'
 if '/r3/'in text:return 'R3'
 if '/r2/'in text:return 'R2'
 if 'cpuid-dispatch-v2'in text:return 'CPUID selector v2'
 if 'cpuid-dispatch'in text:return 'CPUID selector v1 superseded'
 return 'Historical installation and compatibility'
def specifications():
 rows=[]
 for directory in['386-windows-patch-documentation','386-cpuid-dispatch','386-cpuid-dispatch-v2']:
  root=DOWNLOADS/directory
  for p in root.iterdir():
   if p.is_file()and p.suffix.lower()in['.md','.json','.csv','.py']:rows.append(p)
 for directory in['386-cpu-identification-audit','win98fe-386-audit','win98se-386-audit','winme-386-audit']:
  rows.extend((DOWNLOADS/directory).glob('*.py'))
 for rev in['r2','r3','r4','r5','r6','r7-exception-audit','r8-prefix-movzx','r9-maximum-performance']:
  root=LAB/rev
  for p in root.iterdir():
   if p.is_file()and p.suffix.lower()in['.md','.json']and p.name!='DELIVERABLE-MANIFEST.json':rows.append(p)
  rows.extend((root/'source').glob('*.py'))
 # Detailed producers carry every entry address, exact instruction bytes,
 # selectors, helper payloads and relevant header/relocation information.
 details=['r2/PE/build.json','r2/exchange-build.json','r3/PE/build.json','r3/NE/build.json','r3/native/build.json','r3/native/VxD-review.json','r3/kernel32-interlocked-audit.json','r3/VxD-control-flow.json','r4/build.json','r4/instruction-counts.json','r5/build.json','r5/vga-review/build.json','r5/vga-review/analysis.json','r5/vga-review/summary.json','r5/instruction-counts.json','r6/replacement-ledger.json','r6/second-pass/bswap-caves/build.json','r6/second-pass/acpi-caves-v2/build.json','r6/second-pass/xadd/build.json','r6/compact-imports/XADD/build.json','r6/compact-imports-strict/GLU/build.json','r6/media-e/ISO-build.json','r6/iso-payload-R6e/verification.json','r9-maximum-performance/catalog/candidates.json','r9-maximum-performance/catalog/measurements.json','r9-maximum-performance/catalog/space-accounting.json']
 for rel in details:
  p=LAB/rel
  if p.exists():rows.append(p)
 return sorted(set(rows))
def inherited_system(path):
 name=path.name.lower()
 if name.startswith(('se-','windows-98-se','98se')):return '98se'
 if name.startswith(('me-','windows-me'))or name=='instruction-inventory.json':return 'me'
 if name.startswith('98fe'):return '98fe'
 return None
def walk_records(obj,trail,system,module,hashes,records,provenance):
 if isinstance(obj,list):
  for n,x in enumerate(obj):walk_records(x,trail+[n],system,module,hashes,records,provenance)
  return
 if not isinstance(obj,dict):return
 sys_value=obj.get('system')
 if sys_value in SYSTEMS:system=sys_value
 aliases=obj.get('aliases')
 if isinstance(aliases,list):
  alias_systems=sorted({x.get('system')for x in aliases if isinstance(x,dict)and x.get('system')in SYSTEMS});alias_modules={x.get('name')for x in aliases if isinstance(x,dict)and isinstance(x.get('name'),str)}
  if alias_systems:system='|'.join(alias_systems)
  if len(alias_modules)==1:module=next(iter(alias_modules))
 for key in['file','module','filename','binary','name']:
  value=obj.get(key)
  if isinstance(value,str)and Path(value).suffix.lower()in['.dll','.sys','.drv','.cpl','.vxd','.exe','.bin','.ax','.acm','.ocx']:
   module=Path(value).name;break
 hashes={**hashes,**{k:v for k,v in obj.items()if isinstance(v,str)and'sha256'in k and re.fullmatch('[0-9a-fA-F]{64}',v)}}
 address_keys=[k for k,v in obj.items()if isinstance(v,(int,str))and(k in['rva','address','entry_rva','file_offset','offset','entry_offset','head','CAS','CAS_call','original_CMPXCHG_RVA','gateway_RVA','original_offset','patch_offset']or k.endswith('_rva'))]
 instruction_keys=['instruction','original_instruction','original_instructions','bytes','original_span','original_bytes','original_loop','old_hex','original_hex','operation','replacement','replacement_instruction','fallback_hex','body','guard_hex','native_hex','fallback_copy_hex','original','alternative','inlined_payload_hex','original_native_bytes','old_entry_hex','replacement_entry_hex','init_hex','stub_hex','code_hex']
 if address_keys and any(k in obj for k in instruction_keys):
  original={k:obj[k]for k in instruction_keys if k in obj};where={k:obj[k]for k in address_keys};record={'id':len(records)+1,'system':system or'common_or_unclassified','module':module or'not identified in this record','phase':provenance['phase'],'source':provenance['copy'],'source_JSON_path':trail,'addresses_as_recorded':where,'segment':obj.get('segment'),'object':obj.get('object'),'format':obj.get('format'),'hashes':hashes,'instructions_and_bytes_as_recorded':original,'record':obj};records.append(record)
 for key,value in obj.items():walk_records(value,trail+[key],key if key in SYSTEMS else system,module,hashes,records,provenance)
def main():
 HISTORY.mkdir(exist_ok=True);SOURCE.mkdir(exist_ok=True);sources=[];records=[];key_pattern=re.compile(r'(?<![A-Za-z0-9])[A-Za-z0-9]{5}(?:-[A-Za-z0-9]{5}){4}(?![A-Za-z0-9])')
 for p in specifications():
  rel=p.relative_to(DOWNLOADS);target=(SOURCE if p.suffix.lower()=='.py'else HISTORY)/rel;target.parent.mkdir(parents=True,exist_ok=True);raw=p.read_bytes();sanitized=0
  # Patch documents do not need product keys. Preserve source evidence separately
  # and record any redaction instead of claiming the sanitized copy is byte exact.
  if p.suffix.lower()in['.md','.py','.csv']:
   try:text=raw.decode('utf-8')
   except UnicodeDecodeError:text=raw.decode('cp1252')
   text,sanitized=key_pattern.subn('[PRODUCT KEY OMITTED]',text);copied=text.encode('utf-8')
  else:copied=raw
  target.write_bytes(copied);source={'original':str(p),'source_sha256':hashlib.sha256(raw).hexdigest(),'copy':target.relative_to(ROOT).as_posix(),'copy_sha256':hashlib.sha256(copied).hexdigest(),'product_key_redactions':sanitized,'phase':phase(p)};sources.append(source)
  if p.suffix.lower()=='.json'and p.name!='bswap-examples.json':
   try:obj=json.loads(raw)
   except(json.JSONDecodeError,UnicodeDecodeError):continue
   walk_records(obj,[],inherited_system(p),None,{},records,source)
 save(ROOT/'source-evidence.json',{'sources':sources,'scope':'Source hashes identify originals. Copied text may have UTF8 normalization or explicitly recorded product-key redaction. Historical claims are preserved with their dates; current retention is governed by cleanup-report.json.'});save(ROOT/'instruction-offset-ledger.json',{'definitions':{'addresses':'RVA, file offset, NE segment offset and LE object offset are distinct. Only the recorded coordinate is shown; no interchange is inferred.','counts':'Records overlap across phases, selectors, prototypes and tests. Their sum is not the count of changed original instructions.','current_media':'R6e is active. R7/R8/R9 research has no new Windows ISO integration.','hashes':'Offsets apply only to the exact recorded input and output hashes.'},'records':records})
 current=[]
 for system in SYSTEMS:
  iso=SELECTED_ISOS[system];disk=SELECTED_DISKS[system];current.append({'system':system,'ISO':str(iso),'ISO_sha256':hashfile(iso),'ISO_bytes':iso.stat().st_size,'disk':str(disk)if disk else None,'disk_sha256':hashfile(disk)if disk else None,'disk_bytes':disk.stat().st_size if disk else None,'disk_state':'Latest strict-GLU validation clone, not a fresh full R6e installation'if disk else'No installed SE HDD image found locally; no replacement is fabricated.'})
 save(ROOT/'retained-media.json',{'systems':current,'retention':'One latest ISO and one latest existing installed HDD test image per system. SE has no existing installed HDD image.'})
 for system in SYSTEMS:
  folder=ROOT/system;folder.mkdir(exist_ok=True);rows=[x for x in records if system in x['system'].split('|')];save(folder/'instructions-offsets.json',{'system':system,'records':rows});lines=[f'# {LABELS[system]} instruction and offset history','', 'Each numbered entry is linked to an exact source manifest and JSON position. Records span different revisions and may overlap. They are not additive counts of original instructions. The complete bytes, original/new helper bodies, checks and hashes are in instructions-offsets.json.','']
  for record in rows:
   fields=record['instructions_and_bytes_as_recorded'];parts=[]
   for key in['instruction','original_instruction','operation','bytes','original_span','original_loop','replacement','replacement_instruction','fallback_hex','body','guard_hex','native_hex']:
    if key in fields:parts.append(f"{key}: `{fields[key]}`")
   lines.extend([f"## Record {record['id']}",'',f"{record['phase']} — {record['module']}. Addresses: `{json.dumps(record['addresses_as_recorded'])}`. Segment: {record['segment']}; object: {record['object']}.",f"Evidence: `{record['source']}`; JSON path `{json.dumps(record['source_JSON_path'])}`.",'',*parts,''])
  (folder/'OFFSETS.md').write_text('\n'.join(lines),encoding='utf-8')
 report={'source_files':len(sources),'instruction_address_records':len(records),'per_system_records':dict(collections.Counter(x['system']for x in records)),'originals_edited':False};save(ROOT/'documentation-build.json',report);print(json.dumps(report),flush=True)
if __name__=='__main__':main()
