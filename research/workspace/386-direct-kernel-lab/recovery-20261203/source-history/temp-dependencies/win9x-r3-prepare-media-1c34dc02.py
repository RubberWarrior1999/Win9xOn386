from pathlib import Path
import json,sys,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r3';V=R/'386-cpuid-dispatch-v2'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pycdlib
assert not json.loads((O/'tests.json').read_text())['failures']
patches={s:{}for s in ['98fe','98se','me']}
def add(system,name,path,allowed):
 old=patches[system].get(name.lower(),{})
 patches[system][name.lower()]={'path':str(path),'allowed_source_sha256':sorted(set(old.get('allowed_source_sha256',[]))|set(x for x in allowed if x)),
                              'sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest()}
vhash={(r['system'],r['file'].lower()):r['output_sha256']for r in json.loads((V/'PE-build.json').read_text())}
vhash.update({('me',r['file'].lower()):r['sha256']for r in json.loads((V/'media-VMM-build.json').read_text())})
for r in json.loads((P/'r2/PE/build.json').read_text()):add(r['system'],r['file'],r['output'],[r['original_sha256'],r['baseline_sha256'],vhash.get((r['system'],r['file'].lower()))])
for r in json.loads((P/'r2/exchange-build.json').read_text())['records']:add(r['system'],'NTKERN.VXD',r['output'],[r['input_sha256'],vhash.get((r['system'],'ntkern.vxd'))])
tcp=next(r for r in json.loads((P/'build-report.json').read_text())['binaries']if r['output'].lower().endswith('tcpip.sys'))
add('me','TCPIP.SYS',P/'r2/me/TCPIP.SYS',[tcp['input_sha256'],vhash.get(('me','tcpip.sys'))])
for r in json.loads((O/'PE/build.json').read_text()):add(r['system'],r['file'],r['output'],[r['original_sha256'],vhash.get((r['system'],r['file'].lower()))])
for r in json.loads((O/'native/build.json').read_text()):add(r['system'],r['file'],r['output'],[r['original_sha256']])
(O/'patches.json').write_text(json.dumps(patches,indent=2))
sources=[]
for system,label,sub in [('98fe','Windows 98 FE','WIN98'),('98se','Windows 98 SE','WIN98'),('me','Windows Me','WIN9X')]:
 iso=R/(label+' - CPU family fallback v2.iso');target=O/'baseline-main'/system;target.mkdir(parents=True,exist_ok=True)
 c=pycdlib.PyCdlib();c.open(str(iso));members=[]
 for parent,_,names in c.walk(iso_path='/'+sub):
  if parent.upper()!='/'+sub:continue
  for name in names:
   if not name.upper().split(';')[0].endswith('.CAB'):continue
   path=parent.rstrip('/')+'/'+name;dest=target/name.split(';')[0]
   with dest.open('wb')as f:c.get_file_from_iso_fp(f,iso_path=path)
   members.append({'iso_path':path,'file':str(dest),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()})
 c.close();sources.append({'system':system,'iso':str(iso),'cabinets':members});print(system,'baseline cabinets',len(members),'replacement binaries',len(patches[system]),flush=True)
(O/'baseline.json').write_text(json.dumps(sources,indent=2))

# Keep the established multi-cabinet folder reconstruction and FDI checks,
# but use the current v2 media as the source to retain every earlier repair.
s=(V/'build_cabinets.py').read_text()
s=s.replace("O=R/'386-cpuid-dispatch-v2'","O=R/'386-direct-kernel-lab/r3'")
begin=s.index("pe=json.loads((O/'PE-build.json')")
end=s.index(" cabs={",begin)
s=s[:begin]+'''manifest=json.loads((O/'patches.json').read_text());summaries=[]
for system in ['98fe','98se','me']:
 root=O/'baseline-main'/system;out=O/'cabs'/system;out.mkdir(parents=True,exist_ok=True)
 patches={n:Path(v['path'])for n,v in manifest[system].items()}
 expected={n:v['allowed_source_sha256']for n,v in manifest[system].items()}
'''+s[end:]
s=s.replace("b=path.read_bytes();flags=struct.unpack_from('<H',b,30)[0]","b=path.read_bytes()\n if b[:4]!=b'MSCF':return None\n flags=struct.unpack_from('<H',b,30)[0]")
s=s.replace("assert sha(old)==expected[e['name'].lower()]","assert sha(old)in expected[e['name'].lower()]")
s=s.replace("  if (out/p.name).exists():dest.write_bytes((out/p.name).read_bytes())\n  elif not dest.exists():os.link(p,dest)","  assert dest.parent.resolve()==validation.resolve()\n  if dest.exists():dest.unlink()\n  if (out/p.name).exists():dest.write_bytes((out/p.name).read_bytes())\n  else:os.link(p,dest)")
(O/'build_cabinets.py').write_text(s)
print('Prepared merged patch manifest and cabinet builder',flush=True)
