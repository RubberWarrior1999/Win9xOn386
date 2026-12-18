"""Freeze the 22 proved beneficial R9 alternatives; validate full USE16 state."""
from pathlib import Path
import sys,json,hashlib,random,collections
import vm_support
P=Path(r'C:\Users\user\Downloads/386-direct-kernel-lab');R9=P/'r9-maximum-performance';O=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10-reproduction-proofcheck-permanent');sys.path.insert(0,str(R9/'source'));import full_ssa as S
S.O=O
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16
import unicorn.x86_const as X
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2),encoding='utf-8')
def main():
 rows=json.loads((R9/'catalog/candidates.json').read_text())['candidates'];selected=[];groups={};rng=random.Random(0x109836);registers=[getattr(X,'UC_X86_REG_'+name.upper())for name in S.A.REG]
 for row in rows:
  if row['proof'].get('equivalence')!='unsat':continue
  if not(row['bytes_alternative']<row['bytes_original']or any(p['estimated_alternative_cycles']<p['estimated_original_cycles']for p in row['CPU_profiles'].values())):continue
  selected.append(row);key=(tuple(row['original_parts']),tuple(row['alternative_parts']),row['site']['mode']);g=groups.setdefault(key,{'id':hashlib.sha256(repr(key).encode()).hexdigest(),'original_parts':row['original_parts'],'alternative_parts':row['alternative_parts'],'mode':row['site']['mode'],'original_asm':row['original_instructions'],'alternative_asm':row['alternative_instructions'],'aliases':[]});g['aliases'].append({'candidate_id':row['id'],'module_sha256':row['source_module_sha256'],'module_aliases':row['aliases'],'site':row['site']})
 assert len(selected)==22 and len(groups)==9
 def execute(parts,state,flags):
  u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0x1000,4096);raw=b''.join(parts);u.mem_write(0x1000,raw)
  for r,v in zip(registers,state):u.reg_write(r,v)
  u.reg_write(X.UC_X86_REG_EFLAGS,flags);u.emu_start(0x1000,0x1000+len(raw),count=32)
  return [u.reg_read(r)&0xffffffff for r in registers],u.reg_read(X.UC_X86_REG_EFLAGS)&0x8d5
 for n,g in enumerate(groups.values(),1):
  assert g['mode']==16;a=[bytes.fromhex(p)for p in g['original_parts']];b=[bytes.fromhex(p)for p in g['alternative_parts']];proof=S.compare(a,b,16,timeout_ms=10000);assert proof['equivalence']=='unsat','A full observation must pass independently of R9 liveness masks';g['full_state_proof']=proof
  for k in range(256):
   state=[rng.getrandbits(32)for _ in registers];flags=(rng.getrandbits(12)&0x8d5)|2;assert execute(a,state,flags)==execute(b,state,flags),(n,k)
  g['USE16_machine_pairs']=256;g['original_bytes']=sum(map(len,a));g['alternative_bytes']=sum(map(len,b));g['growth_bytes']=g['alternative_bytes']-g['original_bytes'];print('Validated sequence',n,'/',len(groups),g['original_asm'],g['alternative_asm'],flush=True)
 provenance={p.name:hashlib.sha256(p.read_bytes()).hexdigest()for p in[R9/'catalog/candidates.csv',R9/'catalog/measurements.csv',R9/'catalog/candidates.json']}
 save(O/'priority-catalogue.json',{'selected_records':selected,'distinct_sequences':list(groups.values()),'counts':{'proved_advantage_alternatives':22,'distinct_USE16_sequences':9,'full_state_UNSAT_proofs':9,'independent_machine_pairs':2304},'prior_catalogue_hashes':provenance,'CPU_profiles':['386','dx2','dx4','am5x86','am5x86_160'],'helper_priority':['XADD','CMPXCHG','BSWAP'],'integration_approved':False});print('Priority catalogue frozen; 22 alternatives, 9 full-state proofs, 2304 USE16 pairs',flush=True)
if __name__=='__main__':main()
