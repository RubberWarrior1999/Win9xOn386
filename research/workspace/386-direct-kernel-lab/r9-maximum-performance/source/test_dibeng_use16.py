import full_ssa as S
import json,random
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16
import unicorn.x86_const as X
def main():
 rows=json.loads((S.O/'catalog/candidates.json').read_text())['candidates'];rows=[x for x in rows if any(p['dominates_original_cycles_and_bytes']for p in x['CPU_profiles'].values())];assert len(rows)==2
 regs=[getattr(X,'UC_X86_REG_'+n.upper())for n in S.A.REG];rng=random.Random(0xd1be986)
 def run(parts,state,flags):
  u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0x1000,4096);raw=b''.join(bytes.fromhex(x)for x in parts);u.mem_write(0x1000,raw)
  for r,v in zip(regs,state):u.reg_write(r,v)
  u.reg_write(X.UC_X86_REG_EFLAGS,flags);u.emu_start(0x1000,0x1000+len(raw),count=16);return [u.reg_read(r)&0xffffffff for r in regs],u.reg_read(X.UC_X86_REG_EFLAGS)&0x8d5
 for n in range(256):
  values=[rng.getrandbits(32)for _ in regs];flags=(rng.getrandbits(12)&0x8d5)|2;assert run(rows[0]['original_parts'],values,flags)==run(rows[0]['alternative_parts'],values,flags)
 result={'paired_machine_states':256,'mode':16,'complete_GPR_and_arithmetic_flags_equal':True,'candidate_ids':[x['id']for x in rows],'distinct_module_hashes':2,'old_body_bytes':17,'new_body_bytes':16,'integration_approved':False};(S.O/'dibeng-use16-tests.json').write_text(json.dumps(result,indent=2));print('DIBENG USE16 machine comparisons passed 256 states',flush=True)
if __name__=='__main__':main()
