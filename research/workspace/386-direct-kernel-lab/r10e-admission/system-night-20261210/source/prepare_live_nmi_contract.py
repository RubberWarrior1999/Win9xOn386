"""Read closed Me11 W4 in RAM; save only small exact native NMI binding windows."""
from pathlib import Path
import sys,json,struct,hashlib,datetime
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent
sys.path[:0]=[str(E/'source'),str(P/'r10b-sign-hybrid-audit/source'),str(N/'source')]
from le_readonly_v3 import LE
from resources import require
require('prepare-readonly-live-NMI-contract',1_000_000)
source=(E/'source/extract_vmm32.py').read_text();prefix=source[:source.index('v=next(x for x in directory')]
needle="f=fat_class()(D/'windows/fe-A3/disk.img')";assert prefix.count(needle)==1
prefix=prefix.replace(needle,"f=fat_class()(E/'windows/me-apps-11/disk.img')")
ns={'__name__':'closed_Me11_NMI_contracts','E':E};exec(compile(prefix,'readonly-W4-NMI-contracts','exec'),ns)
modules={r['name'].upper():r for r in ns['directory']}
def module(name,windows):
 entry=modules[name];le=LE(ns['w3'],entry['LE_header']);rows=[]
 for label,o,a,n in windows:
  fields=[]
  for r in le.records:
   if r['source'][0]!=o:continue
   at=r['source'][1]
   if at<a+n and at+r['width']>a:
    assert a<=at and at+r['width']<=a+n
    assert r['source_type']==7 and r['width']==4 and r['target'] and r['additive'] is None
    fields.append({'offset':at-a,'target':r['target']})
  rows.append({'label':label,'object':o,'offset':a,'length':n,'bytes':le.at(o,a,n).hex(),'HIGHLOW_internal_fields':fields})
 return {'DDB':le.ddb_info(),'directory':entry,'windows':rows,
  'object_sizes':{o['object']:o['size'] for o in le.objects}},le
vmm,vl=module('VMM',[('getter_setter',6,0x199a,14),('NMI_helper',1,0xb89c,0x37)])
parity,pl=module('PARITY',[('handler_prefix',1,0x63,0x1b)])
assert vl.ddb_info()['service_count']==448
assert vl.target(1,14408+4*0x16)==(6,0x199a)
assert vl.target(1,14408+4*0x17)==(6,0x19a1)
assert vl.at(6,0x19a7,1)==b'\xc3'
assert pl.ddb_info()['control']==(1,0x58)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'installed_VMM32_SHA256':hashlib.sha256(ns['raw']).hexdigest(),
 'in_RAM_W3_SHA256':hashlib.sha256(ns['w3']).hexdigest(),'VMM':vmm,'PARITY':parity,
 'NMI_cells_object1':{'head':0x52dc,'saved_ESP':0x52e0,'saved_SS':0x52e4,'pending_count':0x3fec,'event_list_handle':0x3ff0},
 'PARITY_handler_offset':0x63,'PARITY_predecessor_cell':0x50,
 'no_runtime_bases_or_loaded_chain_inferred':True,'full_RAM_or_W3_saved':False,
 'Windows_or_ISO_or_disk_modified':False}
dest=N/'Me11-live-NMI-byte-contract.json';assert not dest.exists(),'preserve prior contract'
dest.write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'VMM_windows':len(vmm['windows']),'PARITY_windows':len(parity['windows']),
 'small_template_bytes':sum(w['length'] for m in [vmm,parity] for w in m['windows']),'disk_modified':False}))
