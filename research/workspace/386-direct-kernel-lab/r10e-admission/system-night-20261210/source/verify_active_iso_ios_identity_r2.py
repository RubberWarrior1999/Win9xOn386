"""Selected IOS identity; no full-chain extraction/rebuild or Windows write."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(N/'source'),str(D/'xp486-cpuid/tools/python'),str(D/'386-cpu-identification-audit/iso-update'),str(N.parent/'source')]
from le_readonly_v3 import LE
from microsoft_fdi import extract
from resources import require
import pycdlib
require('selected-IOS-active-ISO-identity',2_000_000)
contracts=json.loads((N/'IOS-FLAGS-local-contract.json').read_text());existing=list(P.rglob('ios.vxd'));rows=[]
for site in contracts['sites']:
 system=site['system'];orig=json.loads((N/'core-LE'/f'{system}-ios_vxd.json').read_text());stock=Path(orig['source']).read_bytes()
 assert hashlib.sha256(stock).hexdigest()==orig['source_sha256']
 label={'98fe':'Windows 98 FE','98se':'Windows 98 SE','me':'Windows Me'}[system];iso=D/(label+' - 386 ISA R6e experimental.iso')
 cabs=P/'r6/media-e/cabs'/system/'validation';cab=Path(orig['source']).parent.name+'.CAB';dest=N/'active-ISO-IOS-evidence-r2'/system
 dest.mkdir(parents=True,exist_ok=False);fdi=extract(cabs/cab,dest,['ios.vxd']);(dest/'FDI-extraction.json').write_text(json.dumps(fdi,indent=2));assert fdi['Microsoft_FDICopy_success'] and not fdi['callback_errors'] and len(fdi['extracted'])==1
 used={cab}|{e['name'].upper() for e in fdi['events'] if e['type']==4};cd=pycdlib.PyCdlib();cd.open(str(iso));cabrows=[]
 with iso.open('rb') as stream:
  for name in sorted(used):
   rec=cd.get_record(iso_path='/'+('WIN9X' if system=='me' else 'WIN98')+'/'+name);stream.seek(rec.extent_location()*2048);b=stream.read(rec.data_length)
   assert b==(cabs/name).read_bytes();cabrows.append(dict(name=name,extent=rec.extent_location(),bytes=len(b),SHA256=hashlib.sha256(b).hexdigest(),byte_equal_ISO=True))
 cd.close();member=fdi['extracted'][0];path=dest/member['name'];raw=path.read_bytes();h=hashlib.sha256(raw).hexdigest();assert h==member['sha256']
 a=LE(raw);b=LE(stock);obj,off=site['site'];entryobj,entry=site['function_entry']
 assert a.at(obj,off,7)==bytes.fromhex(site['original']) and a.at(entryobj,entry,off-entry+8)==b.at(entryobj,entry,off-entry+8)
 callee_equal=[]
 for i in site['callee_superset_CFG']:
  data=bytes.fromhex(i['bytes']);assert a.at(site['preceding_call']['callee'][0],i['offset'],len(data))==data
  callee_equal.append(i['offset'])
 retained=path;deduplicated=False
 for candidate in existing:
  if candidate.stat().st_size==len(raw) and hashlib.sha256(candidate.read_bytes()).hexdigest()==h:
   assert candidate.read_bytes()==raw and path.resolve().is_relative_to(N.resolve());retained=candidate;path.unlink();deduplicated=True;break
 certificate=dest/'FDI-extraction.json';assert certificate.exists()
 rows.append(dict(system=system,ISO=str(iso),FDI_certificate=str(certificate),FDI_certificate_SHA256=hashlib.sha256(certificate.read_bytes()).hexdigest(),
  CAB_inputs=cabrows,payload_SHA256=h,payload_content_reference=str(retained),file_bytes=len(raw),stock_bytes=len(stock),
  entire_file_equals_stock=raw==stock,site_object=obj,site_offset=hex(off),site_bytes=a.at(obj,off,7).hex(),
  service_entry_window_and_all_previously_decoded_callee_instructions_equal=True,callee_instructions_checked=len(callee_equal),
  objects=len(a.objects),duplicate_payload_removed_after_byte_comparison=deduplicated,
  fresh_installed_or_live_identity=False))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),modules=rows,
 scope='One selected IOS member per system; all FDI-requested CAB inputs compared to protected ISO extents. Not a repeat of full-chain extraction or installation.',
 no_new_optimization_or_selector_integrated=True,Windows_disks_CAB_ISO_modified=False)
p=N/'Active-ISO-IOS-identity-and-FLAGS-sites.json';assert not p.exists();p.write_text(json.dumps(out,indent=2));print(json.dumps([dict(system=x['system'],stock=x['entire_file_equals_stock'],bytes=x['file_bytes'],site=x['site_offset']) for x in rows]))
