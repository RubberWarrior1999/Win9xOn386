from pathlib import Path
import runpy
R=Path(r'C:\Users\user\Downloads');p=R/'386-direct-kernel-lab/r3/build_cabinets.py';s=p.read_text()
if 'reuse_verified_build_inputs'not in s:
 start=s.index(' chains=[];seen=set()');end=s.index(' validation=out/',start)
 block=s[start:end]
 head=''' # reuse_verified_build_inputs: only reuse exact source/payload/output hashes.
 cachepath=out/'build.json';cache=json.loads(cachepath.read_text())if cachepath.exists()else None
 reuse=bool(cache)
 if reuse:
  reuse=all(sha((root/x['cab']).read_bytes())==x['source_sha256']and Path(x['output']).exists()and sha(Path(x['output']).read_bytes())==x['output_sha256']for x in cache['builds'])
  reuse=reuse and all(m['expected_sha256']==sha(patches[m['name'].lower()].read_bytes())for chain in cache['chains']for m in chain['members']if m['patched'])
 if reuse:
  builds=cache['builds'];chain_reports=cache['chains'];print(system,'reusing exact built cabinet chains',flush=True)
 else:
'''
 s=s[:start]+head+'\n'.join(' '+line for line in block.splitlines())+'\n'+s[end:]
 s=s.replace('(oldprefix+growth+32767)//32768','(oldprefix+growth)//32768')
 s=s.replace('(system,name,r)','(system,name,r[\'ERF\'],r[\'callback_errors\'])')
 p.write_text(s)
runpy.run_path(str(p),run_name='__main__')
