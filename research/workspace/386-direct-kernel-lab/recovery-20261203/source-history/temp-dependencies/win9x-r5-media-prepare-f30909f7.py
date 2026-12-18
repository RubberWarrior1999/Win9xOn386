from pathlib import Path
import json,sys,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r5'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pycdlib
assert json.loads((O/'tests.json').read_text())['actual_binary_comparisons']==70400
vga=json.loads((O/'vga-review/build.json').read_text());vt=json.loads((O/'vga-review/tests.json').read_text());assert vt['sites_patched']==189 and vt['opcode_input_comparisons']==136302
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
records=json.loads((O/'build.json').read_text());patches={s:{}for s in ['98fe','98se','me']}
for r in records:patches[r['system']][r['file']]={'path':r['output'],'sha256':r['output_sha256'],'allowed_source_sha256':[r['baseline_sha256']]}
for r in vga:patches[r['system']][r['file']]={'path':r['output'],'sha256':r['output_sha256'],'allowed_source_sha256':[r['baseline_sha256']],'source_cabinets':[r['source_cab'].upper()]}
(O/'patches.json').write_text(json.dumps(patches,indent=2))
sources=[]
for previous in json.loads((P/'r4/ISO-build.json').read_text()):
 system=previous['system'];iso=Path(previous['output']);assert sha(iso)==previous['sha256'];sub='WIN9X'if system=='me'else'WIN98'
 root=O/'baseline-main'/system;root.mkdir(parents=True,exist_ok=True);c=pycdlib.PyCdlib();c.open(str(iso));members=[]
 for parent,_,names in c.walk(iso_path='/'+sub):
  if parent.upper()!='/'+sub:continue
  for name in names:
   if not name.upper().split(';')[0].endswith('.CAB'):continue
   path=parent.rstrip('/')+'/'+name;dest=root/name.split(';')[0]
   with dest.open('wb')as f:c.get_file_from_iso_fp(f,iso_path=path)
   members.append({'iso_path':path,'file':str(dest),'sha256':sha(dest)})
 c.close();sources.append({'system':system,'iso':str(iso),'sha256':previous['sha256'],'cabinets':members});print(system,'R4 baseline cabinets',len(members),flush=True)
(O/'baseline.json').write_text(json.dumps(sources,indent=2))
s=(P/'r4/build_cabinets.py').read_text().replace("O=R/'386-direct-kernel-lab/r4'","O=R/'386-direct-kernel-lab/r5'")
needle=" matches=[(row,e)for row in cabs.values()for e in row['entries']if e['name'].lower()in patches]"
assert needle in s
s=s.replace(needle," filters={n:set(v.get('source_cabinets',[]))for n,v in manifest[system].items()}\n matches=[(row,e)for row in cabs.values()for e in row['entries']if e['name'].lower()in patches and (not filters[e['name'].lower()]or row['cab'].upper()in filters[e['name'].lower()])]")
needle="  reuse=reuse and all(m['expected_sha256']==sha(patches[m['name'].lower()].read_bytes())for chain in cache['chains']for m in chain['members']if m['patched'])"
assert needle in s
s=s.replace(needle,needle+"\n  reuse=reuse and {m['name'].lower()for chain in cache['chains']for m in chain['members']if m['patched']}==set(patches)")
(O/'build_cabinets.py').write_text(s)
print('Prepared runtime VGA replacements; MINI cabinet excluded by explicit source-cabinet match',flush=True)

