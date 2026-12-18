"""Compare stock allocation witnesses to closed Me11, read-only W4 in RAM."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent
sys.path[:0]=[str(E/'source'),str(P/'r10b-sign-hybrid-audit/source'),str(N/'source')]
from le_readonly_v3 import LE,modules
from resources import require
require('Me11-readonly-heap0-witness-identity',1_000_000)
s=(E/'source/extract_vmm32.py').read_text();prefix=s[:s.index('v=next(x for x in directory')]
a="f=fat_class()(D/'windows/fe-A3/disk.img')";assert prefix.count(a)==1;prefix=prefix.replace(a,"f=fat_class()(E/'windows/me-apps-11/disk.img')")
ns={'__name__':'closed_Me11_heap_identity','E':E};exec(compile(prefix,'readonly-W4-heap0-comparison','exec'),ns)
h=next(x['LE_header'] for x in ns['directory'] if x['name'].upper()=='VMM');installed=LE(ns['w3'],h)
r=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(r['source']).read_bytes();stock=LE(raw,dict(modules(raw))['VMM'])
regions=[('allocator',1,0x11326,0x143),('allocator_internal',1,0x1107a,0x2ac),('heap0_initialization',21,0x164f0,0x177),('heap_initializer',18,0x189a,0xcb),('new_pages',18,0x182f,0x6b),('PageAllocate_entry',11,0xb2f,0x100)]
rows=[]
for name,o,a,n in regions:
 x=stock.at(o,a,n);y=installed.at(o,a,n)
 def records(le):
  return [{k:v for k,v in f.items() if k not in ['record_file_offset','equivalent_page_record_offsets']} for f in le.records if f['source'][0]==o and f['source'][1]<a+n and f['source'][1]+f['width']>a]
 fx,fy=records(stock),records(installed)
 # Record physical order is immaterial; compare semantic entries by source.
 fx.sort(key=lambda z:z['source']);fy.sort(key=lambda z:z['source'])
 rows.append({'label':name,'object':o,'offset':hex(a),'length':n,'stock_SHA256':hashlib.sha256(x).hexdigest(),'installed_SHA256':hashlib.sha256(y).hexdigest(),
 'bytes_equal':x==y,'semantic_fixups_equal':fx==fy,'fixup_count':len(fx),'differing_offsets':[hex(a+i) for i,(u,v) in enumerate(zip(x,y)) if u!=v][:32]})
report={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'installed_VMM32_SHA256':hashlib.sha256(ns['raw']).hexdigest(),'in_RAM_W3_SHA256':hashlib.sha256(ns['w3']).hexdigest(),
 'stock_VMM32_SHA256':r['source_sha256'],'windows':rows,'all_witness_bytes_and_semantic_fixups_equal':all(x['bytes_equal'] and x['semantic_fixups_equal'] for x in rows),
 'not_live_identity_or_lifetime_certificate':True,'no_full_W3_saved':True,'disk_or_ISO_modified':False,'integration_approved':False}
path=N/'Me11-heap0-witness-identity.json';assert not path.exists();path.write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({'windows':len(rows),'all_bytes_and_fixups_equal':report['all_witness_bytes_and_semantic_fixups_equal'],'disk_modified':False}))
