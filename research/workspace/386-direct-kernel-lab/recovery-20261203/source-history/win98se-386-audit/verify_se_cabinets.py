"""Native libmspack extraction validates the original continued folder chain."""
from pathlib import Path
import subprocess,hashlib,json,sys,struct
def entries(b):
 at=struct.unpack_from('<I',b,16)[0];out=[]
 for _ in range(struct.unpack_from('<H',b,28)[0]):
  values=struct.unpack_from('<II4H',b,at);end=b.index(0,at+16)
  out.append({'at':at,'fields':values,'name':b[at+16:end].decode('cp1252'),'end':end+1});at=end+1
 return out
R=Path(__file__).resolve().parent;O=R/'cpu-detection';tool=R.parent/'winme-386-audit/tools/patcher9x/patcher9x.exe'
def extract(cab,names,folder):
 folder.mkdir(exist_ok=True)
 for p in range(0,len(names),24):
  r=subprocess.run([str(tool),'--cab-extract',str(cab),*names[p:p+24]],cwd=folder,capture_output=True,text=True)
  assert r.returncode==0,(cab,r.stdout[-2000:],r.stderr)
 for name in names:assert (folder/name).exists(),name
reports=[]
for name in ['WIN98_25.CAB','WIN98_26.CAB']:
 orig=R/'original/WIN98'/name;patched=O/'validation-chain'/name
 es=entries(orig.read_bytes());names=[e['name'] for e in es];assert not any("'" in s for s in names)
 before=O/(name+'.original-extracted');after=O/(name+'.patched-extracted')
 extract(orig,names,before);extract(patched,names+['sysdm.old'],after)
 same=0
 for member in names:
  expected=(O/'patched/SYSDM.CPL').read_bytes() if member.lower()=='sysdm.cpl' else (before/member).read_bytes()
  assert (after/member).read_bytes()==expected,(name,member)
  if member.lower()!='sysdm.cpl':same+=1
 assert (after/'sysdm.old').read_bytes()==(O/'original/sysdm.cpl').read_bytes()
 reports.append({'cabinet':name,'members_verified':len(names)+1,'other_original_members_identical':same,'patched_sysdm_exact':True,'split_sysdm_old_reassembled_exact':True,'native_extractor':'patcher9x libmspack'})
 print(reports[-1])
(O/'cabinet-verification.json').write_text(json.dumps(reports,indent=2))
