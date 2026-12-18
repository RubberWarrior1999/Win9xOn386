"""One-member FDI extraction from preserved CAB; compare all CAB inputs to ISO.
No CAB/ISO rebuilding; only one small module is saved as evidence.
"""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(D/'xp486-cpuid/tools/python'),str(D/'386-cpu-identification-audit/iso-update'),str(N.parent/'source')]
from resources import require
require('NIC-active-ISO-one-member-identity',1_000_000)
import pycdlib
from microsoft_fdi import extract
iso=D/'Windows Me - 386 ISA R6e experimental.iso';cabdir=P/'r6/media-e/cabs/me/validation';out=N/'active-ISO-NIC-evidence';out.mkdir(exist_ok=True)
result=extract(cabdir/'BASE2.CAB',out,['nic1394.sys']);assert result['Microsoft_FDICopy_success'] and not result['callback_errors']
used={'BASE2.CAB'}|{e['name'].upper() for e in result['events'] if e['type']==4};c=pycdlib.PyCdlib();c.open(str(iso));inputs=[]
with iso.open('rb') as f:
 for name in sorted(used):
  r=c.get_record(iso_path='/WIN9X/'+name);f.seek(r.extent_location()*2048);raw=f.read(r.data_length);expected=(cabdir/name).read_bytes();assert raw==expected
  inputs.append({'name':name,'extent':r.extent_location(),'bytes':len(raw),'SHA256':hashlib.sha256(raw).hexdigest(),'ISO_byte_equal':True})
c.close();assert len(result['extracted'])==1
member=result['extracted'][0];r4=P/'r4/PE/me/nic1394.sys';reference=hashlib.sha256(r4.read_bytes()).hexdigest();assert member['sha256']==reference
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ISO':str(iso),'ISO_SHA256_previously_verified':'d92eb9a60aa11140f16fd867077fddc70ad9d44d5a3fad2028710eba3aa33b3a',
 'FDI_result':result,'CABs_compared_directly_to_ISO':inputs,'reference':str(r4),'reference_SHA256':reference,
 'active_ISO_member_equals_PIT_reference':True,'not_installed_or_live_driver_identity':True,'ISO_or_CAB_modified':False}
dest=N/'NIC4360-active-ISO-payload-identity.json';assert not dest.exists();dest.write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps({'CAB_inputs':len(inputs),'member_SHA256':member['sha256'],'active_R6e_equals_R4_PIT_reference':True,'ISO_modified':False}))
