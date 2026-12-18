"""Selected two-member ISO audit: actual VWIN32 worker and VMM32 DOS CPU path.
No rebuilding or boot. Keep unique evidence; remove verified duplicate extracts only.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(N/'source'),str(D/'xp486-cpuid/tools/python'),str(D/'386-cpu-identification-audit/iso-update'),str(N.parent/'source')]
from le_readonly_v3 import LE
from resources import require
require('three-ISO-VWIN32-and-DOS-CPU-identity',8_000_000)
import pycdlib
from microsoft_fdi import extract
contracts=json.loads((N/'Win32-Interlocked-worker-contracts.json').read_text());rows=[]
history=D/'386-cpu-identification-audit/me/ac-detection-patch';hb=json.loads((history/'patch-build-and-tests.json').read_text());historical=(history/'VMM32-ac-detection.VXD').read_bytes();assert hashlib.sha256(historical).hexdigest()==hb['patched_sha256']
site=int(hb['replaced_instruction_offset'],16);stub=int(hb['stub_file_offset'],16);stubraw=bytes.fromhex(hb['stub_bytes']);expectedsite=bytes.fromhex(hb['replacement_bytes'])
existing=[x for x in P.rglob('*.vxd') if not x.is_relative_to(N) and x.name.lower() in ['vwin32.vxd','vmm32.vxd']]
for m in contracts['modules']:
 system=m['system'];label={'98fe':'Windows 98 FE','98se':'Windows 98 SE','me':'Windows Me'}[system];sub='WIN9X' if system=='me' else 'WIN98';iso=D/(label+' - 386 ISA R6e experimental.iso');cabdir=P/'r6/media-e/cabs'/system/'validation';cab=Path(m['source']).parent.name+'.CAB'
 dest=N/'active-ISO-VWIN32-loader-evidence'/system;assert not dest.exists();dest.mkdir(parents=True)
 result=extract(cabdir/cab,dest,['vwin32.vxd','vmm32.vxd']);assert result['Microsoft_FDICopy_success'] and not result['callback_errors'] and len(result['extracted'])==2
 (dest/'FDI-extraction.json').write_text(json.dumps(result,indent=2));used={cab}|{x['name'].upper() for x in result['events'] if x['type']==4};cd=pycdlib.PyCdlib();cd.open(str(iso));cabs=[]
 with iso.open('rb') as stream:
  for name in sorted(used):
   rec=cd.get_record(iso_path='/'+sub+'/'+name);stream.seek(rec.extent_location()*2048);b=stream.read(rec.data_length);assert b==(cabdir/name).read_bytes();cabs.append({'name':name,'bytes':len(b),'extent':rec.extent_location(),'SHA256':hashlib.sha256(b).hexdigest(),'ISO_byte_equal':True})
 cd.close();members={}
 for member in result['extracted']:
  path=dest/member['name'];assert path.resolve().is_relative_to(N.resolve());b=path.read_bytes();assert hashlib.sha256(b).hexdigest()==member['sha256'];members[member['name'].lower()]={'bytes':b,'SHA256':member['sha256'],'reference':str(path)}
  for x in existing:
   if x.name.lower()==member['name'].lower() and x.stat().st_size==len(b) and hashlib.sha256(x.read_bytes()).hexdigest()==member['sha256']:
    assert x.read_bytes()==b;path.unlink();members[member['name'].lower()]['reference']=str(x);break
 v=members['vwin32.vxd'];stock=Path(m['source']).read_bytes();assert hashlib.sha256(stock).hexdigest()==m['source_sha256'];le=LE(v['bytes']);sl=LE(stock);w=next(x for x in m['workers'] if x['ordinal']=='0x5a');start=w['target'][1]
 assert le.at(1,start,32)==sl.at(1,start,32)
 fields=[r for r in le.records if r['source'][0]==1 and r['source'][1]<start+32 and r['source'][1]+r['width']>start];assert not fields
 loader=members['vmm32.vxd'];h=struct.unpack_from('<I',loader['bytes'],60)[0];cpu={'secondary_signature':loader['bytes'][h:h+2].decode('ascii',errors='replace'),'DOS_prefix_bytes':h,'DOS_prefix_SHA256':hashlib.sha256(loader['bytes'][:h]).hexdigest()}
 if system=='me':
  hist_h=struct.unpack_from('<I',historical,60)[0];common=min(h,hist_h)
  cpu.update(AC_patch_site_matches_historical=loader['bytes'][site:site+len(expectedsite)]==expectedsite,
   AC_stub_matches_historical=loader['bytes'][stub:stub+len(stubraw)]==stubraw,
   entire_common_DOS_prefix_matches_historical=loader['bytes'][:common]==historical[:common],
   CPU_site_bytes=loader['bytes'][site:site+len(expectedsite)].hex(),historical_site_bytes=expectedsite.hex(),
   fresh_ISO_installation_CPU_flags_not_observed=True)
 else:
  original=next((P/'full-audit/stock'/system).glob('*/vmm32.vxd')).read_bytes();oh=struct.unpack_from('<I',original,60)[0];common=min(h,oh)
  cpu.update(entire_common_DOS_prefix_matches_stock=loader['bytes'][:common]==original[:common],fresh_ISO_installation_CPU_flags_not_observed=True)
 rows.append({'system':system,'ISO':str(iso),'CABs_compared_to_ISO':cabs,
  'VWIN32':{'SHA256':v['SHA256'],'reference':v['reference'],'entire_file_equals_stock':v['bytes']==stock,'compare_worker_object':1,'compare_worker_offset':hex(start),'actual_worker_bytes':le.at(1,start,32).hex(),'worker_equals_proved_original':True,'fixup_fields_in_worker':0,'objects':len(le.objects)},
  'VMM32':{'SHA256':loader['SHA256'],'reference':loader['reference'],'bytes':len(loader['bytes']),'CPU_loader':cpu}})
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,'no_new_extraction_of_full_CAB_chain':True,
 'scope':'Two selected members per system and every CAB FDI requested compared directly to protected ISO extents. Not a new full installation/boot or all-chain extraction regression.',
 'Windows_disk_CAB_or_ISO_modified':False,'admitted':False}
p=N/'Active-ISO-VWIN32-and-CPU-loader-identity.json';assert not p.exists();p.write_text(json.dumps(r,indent=2),encoding='utf-8');print(json.dumps([{'system':x['system'],'VWIN32_stock':x['VWIN32']['entire_file_equals_stock'],'worker_proof_bytes_equal':True,'CPU':x['VMM32']['CPU_loader']} for x in rows]))
