from pathlib import Path
import json,hashlib
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r9-maximum-performance';source=O/'components/amd_am5x86_133';folder=O/'components/amd_am5x86_160';assert not(folder/'manifest.json').exists();folder.mkdir(exist_ok=True);r=json.loads((source/'manifest.json').read_text());t=json.loads((O/'extended-profile-timing/am5x86_160/results.json').read_text());assert abs(t['info']['cpu_hz']-160000000)<2;lookup={x['name']:x for x in t['tests']}
for label in['original','strict','maximum']:
 dst=folder/(label+'.bin');assert not dst.exists();dst.write_bytes((source/(label+'.bin')).read_bytes());assert hashlib.sha256(dst.read_bytes()).hexdigest()==r['sha256'][label]
r['profile']='amd_am5x86_160';r['cpu_fixture']='am5x86_160'
for entry in r['entries']:
 q=lookup[entry['name']];assert max(q['new_PIT_ticks'])<min(q['old_PIT_ticks']);entry.update(PIT_source=str(O/'extended-profile-timing/am5x86_160/results.json'),PIT_old=q['old_median'],PIT_new=q['new_median'])
r['functional_proofs_reused_by_exact_code_hash']=True;r['scope']='Same exact immutable component bytes as the verified 133 MHz profile. CPU-specific whole-sequence PIT measured independently at 160 MHz; Windows integration and promotion remain pending.';(folder/'manifest.json').write_text(json.dumps(r,indent=2));(O/'component-build-160.json').write_text(json.dumps(r,indent=2));print('Added independent Am5x86-160 component profile; exact-code functional proofs reused',flush=True)
