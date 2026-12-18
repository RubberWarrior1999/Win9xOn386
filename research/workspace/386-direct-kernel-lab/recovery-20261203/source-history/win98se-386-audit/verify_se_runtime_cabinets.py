"""Verify every member of modified CABs through Microsoft's FDI API."""
from pathlib import Path
import sys,json,hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-media'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/iso-update'))
from microsoft_fdi import extract
sha=lambda b:hashlib.sha256(b).hexdigest()
build=json.loads((O/'cabinet-build.json').read_text());inv={x['cab']:x for x in json.loads((O/'original-cab-inventory.json').read_text())}
targets={e['name'].lower():e['expected_sha256']for chain in build['chains']for e in chain['members']if e['patched']}
previous={}
for row in inv.values():
 if any(e['folder']in[0xfffe,0xffff]for e in row['entries']):previous[(row['links'][-2],0)]=(row['cab'],len(row['folders'])-1)
def first_cab(row,e):
 i=0 if e['folder']==0xfffd else len(row['folders'])-1 if e['folder']==0xfffe else e['folder']
 assert i!=0xffff
 n=(row['cab'],i)
 while n in previous:n=previous[n]
 return n[0]
rows=[]
for cab in build['cabinets']:
 name=cab['cab'];names=[e['name']for e in inv[name]['entries']];before=O/'host-FDI-original'/name;after=O/'host-FDI-patched'/name
 start=min((first_cab(inv[name],e)for e in inv[name]['entries']),key=lambda s:int(Path(s).stem.split('_')[-1]))
 for begin in dict.fromkeys([start,name]):
  a=extract(R/'original/WIN98'/begin,before,names);z=extract(O/'cabinets/validation-chain'/begin,after,names)
  assert a['Microsoft_FDICopy_success']and z['Microsoft_FDICopy_success']and not a['callback_errors']and not z['callback_errors'],(name,a,z)
 same=patched=0
 for member in names:
  old=(before/member).read_bytes();new=(after/member).read_bytes();expected=targets.get(member.lower())
  if expected:assert sha(new)==expected,(name,member);patched+=1
  else:assert new==old,(name,member);same+=1
 rows.append({'cab':name,'CAB_sha256':cab['patched_sha256'],'all_members_exact':True,'members_compared':len(names),'unchanged_members':same,'patched_member_instances':patched,'host_FDI_original_and_patched_success':True})
 print(name,'verified',len(names),'members',flush=True)
assert len(targets)==10
(O/'host-FDI-verification.json').write_text(json.dumps({'cabinets':rows,'unique_patched_members':10,'all_members_exact':True,'unchanged_member_instances':sum(x['unchanged_members']for x in rows),'full_Setup_installation_tested':False},indent=2))
