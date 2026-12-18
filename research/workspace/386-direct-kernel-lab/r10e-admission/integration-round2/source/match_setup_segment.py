"""Read-only possible owners of the sampled Win16 CS limit, not a live binding."""
from pathlib import Path
import sys,struct,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
f=fat_view(E/'windows/me-apps-4');rows=[];scanned=0;target=10688
try:
 for directory in ['WINDOWS','WINDOWS/SYSTEM']:
  d=f.find(directory)
  for e in f.directory(d['cluster']):
   if e['attr']&16 or e['size']<128 or e['size']>2_000_000 or not e['name'].upper().endswith(('.DLL','.EXE','.DRV','.CPL')):continue
   path=directory+'/'+e['name'];data=f.read(path);scanned+=1
   if data[:2]!=b'MZ':continue
   h=struct.unpack_from('<I',data,60)[0]
   if h+0x40>len(data)or data[h:h+2]!=b'NE':continue
   n=struct.unpack_from('<H',data,h+0x1c)[0];at=h+struct.unpack_from('<H',data,h+0x22)[0];shift=struct.unpack_from('<H',data,h+0x32)[0]
   for j in range(n):
    sector,size,flags,minimum=struct.unpack_from('<4H',data,at+8*j);size=size or 65536
    candidates={max(size,minimum or 65536),((max(size,minimum or size)+15)//16)*16}
    if not(flags&1)and target in candidates:rows.append({'path':path,'segment':j+1,'size':size,'minimum_raw':minimum,'flags':hex(flags),'file_start':sector<<shift,'bytes_near_sample_PC':data[(sector<<shift)+0x1772:(sector<<shift)+0x1772+32].hex(),'sha256':hashlib.sha256(data).hexdigest(),'match_basis':'Exact logical size OR paragraph-rounded body/minimum; both are unverified loader hypotheses'})
finally:f.close()
out={'UTC':now(),'sampled_CS_limit_plus1':target,'files_scanned':scanned,'candidates':rows,'source':'Closed Me4 checkpoint, not live Me5 filesystem','qualification':'Size candidates only: require live code fingerprint and current page tables before identifying owner or declaring a hang.'};write('integration-round2/setup-CS-owner-candidates.json',out);print(json.dumps(out,indent=2))
