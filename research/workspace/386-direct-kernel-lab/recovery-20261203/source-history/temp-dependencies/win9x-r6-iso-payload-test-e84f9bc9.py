from pathlib import Path
import sys,json,hashlib,struct,os
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';revision=sys.argv[1]if len(sys.argv)>1 else'R6c';O=P/'r6'/('iso-payload-'+revision);O.mkdir(exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'386-cpu-identification-audit/iso-update')];import pycdlib;from microsoft_fdi import extract
ns={};exec((P/'r6/media-b/build_cabinets.py').read_text().split('manifest=json.loads')[0],ns);parse=ns['parse'];sha=ns['sha'];reports=[]
for system,label,sub in [('98fe','Windows 98 FE','WIN98'),('98se','Windows 98 SE','WIN98'),('me','Windows Me','WIN9X')]:
 iso=R/(label+' - 386 ISA '+revision+' experimental.iso');c=pycdlib.PyCdlib();c.open(str(iso));root=P/('r6/media-e/cabs'if revision=='R6e'else'r6/media-d/cabs'if revision=='R6d'else'r6/media-b/cabs')/system/'validation';expected={}
 folders=['compact-imports-strict/GLU','second-pass/acpi-caves-v2','compact-imports/XADD','second-pass/bswap-caves']if revision=='R6e'else['compact-imports/GLU','second-pass/acpi-caves-v2','compact-imports/XADD','second-pass/bswap-caves']if revision=='R6d'else['graphics-selector','second-pass/acpi-caves-v2','second-pass/xadd','second-pass/bswap-caves']
 for folder in folders:
  for r in json.loads((P/'r6'/folder/'build.json').read_text()):
   if r['system']==system:expected[Path(r['output']).name.lower()]=r['sha256']
 dest=O/system;dest.mkdir(exist_ok=True);cabdir=dest/'cabs';cabdir.mkdir(exist_ok=True)
 for f in root.glob('*.CAB'):
  target=cabdir/f.name
  if not target.exists():os.link(f,target)
 cases=[];checked=set();found=set();failures=[]
 with iso.open('rb')as handle:
  for f in root.glob('*.CAB'):
   row=parse(f)
   if row is None:continue
   names=[e['name']for e in row['entries']if e['name'].lower()in expected and e['folder']not in [0xfffd,0xffff]]
   if not names:continue
   result=extract(cabdir/f.name,dest/'files',names);assert result['Microsoft_FDICopy_success']and not result['callback_errors'];used={f.name}|{e['name']for e in result['events']if e['type']==4}
   for name in used:
    if name in checked:continue
    record=c.get_record(iso_path='/'+sub+'/'+name.upper());handle.seek(record.extent_location()*2048);data=handle.read(record.data_length)
    if sha(data)!=sha((cabdir/name).read_bytes()):failures.append({'CAB':name,'reason':'ISO bytes differ from independently expected final CAB'})
    checked.add(name)
   for member in result['extracted']:
    name=member['name'].lower();found.add(name)
    if member['sha256']!=expected[name]:failures.append({'module':name,'actual':member['sha256'],'expected':expected[name]})
    cases.append({'module':name,'sha256':member['sha256'],'expected_sha256':expected[name]})
 assert found==set(expected)
 report={'system':system,'revision':revision,'ISO':str(iso),'expected_latest_prototypes':expected,'CABs_compared_directly_with_ISO_bytes':sorted(checked),'extracted_payloads':cases,'failures':failures,'scope':'FDI operates on the independently expected final CAB chain; every CAB FDI reads is compared byte-for-byte by hash with its actual ISO extent. This independently detects stale CAB selection, beyond the ISO builder comparing against its own replacement list.'};reports.append(report);print(system,revision,'independent payload failures',len(failures),flush=True);c.close()
(O/'verification.json').write_text(json.dumps(reports,indent=2))
if any(r['failures']for r in reports):raise SystemExit('Independent payload verification FAILED; see report')
