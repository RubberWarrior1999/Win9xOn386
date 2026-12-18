"""Independent emulator checks of the selected automatically generated pairs."""
import full_ssa as S
import json,random
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
import unicorn.x86_const as X
REG=[getattr(X,'UC_X86_REG_'+n.upper())for n in S.A.REG];BASE=0x100000
def run(parts,state,flags):
 code=b''.join(bytes.fromhex(p)for p in parts);u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(BASE,4096);u.mem_write(BASE,code)
 for r,v in zip(REG,state):u.reg_write(r,v)
 u.reg_write(X.UC_X86_REG_EFLAGS,flags);u.emu_start(BASE,BASE+len(code),count=64)
 return [u.reg_read(r)&0xffffffff for r in REG],u.reg_read(X.UC_X86_REG_EFLAGS)&0x8d5
def main():
 rows=json.loads((S.O/'generated-timing-v2/386/selection.json').read_text());rng=random.Random(0x986386);counts=[]
 for item in rows:
  # The caller wrapper exists only in the timing harness; compare the original
  # unconstrained instruction sequences here, not one fixed benchmark input.
  assert item['local_proof']['equivalence']=='unsat'
  for n in range(128):
   state=[rng.getrandbits(32)for _ in REG];flags=(rng.getrandbits(12)&0x8d5)|2
   assert run(item['original_parts'],state,flags)==run(item['selected_parts'],state,flags),(item['fixture'],n)
  counts.append({'fixture':item['fixture'],'paired_random_states':128,'full_GPR_and_arithmetic_flags_equal':True})
 (S.O/'generated-machine-tests.json').write_text(json.dumps({'paired_states':sum(x['paired_random_states']for x in counts),'cases':counts,'scope':'Independent Unicorn USE32 execution with 8/16/32-bit register operations. It does not measure 386 timing or Windows exception handlers.'},indent=2));print('Generated sequence machine checks passed',128*len(rows),'paired states',flush=True)
if __name__=='__main__':main()
