"""Closed standalone register components, not modified Windows vendor modules."""
from pathlib import Path
import json,hashlib,random,sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r9-maximum-performance';R8=P/'r8-prefix-movzx'
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python');import unicorn,capstone
from unicorn.x86_const import *
CPUS={'am386_dx40':'386','intel_486dx2_66':'dx2','intel_dx4_100':'dx4','amd_am5x86_133':'am5x86'}
REGS=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
def main():
 seeds=json.loads((R8/'lea-sequences/seed-proofs.json').read_text())['cases'];chosen=[seeds[n]for n in[0,1,3]];build=[];rng=random.Random(0x9386486);comparisons=0
 for profile,cpu in CPUS.items():
  folder=O/'components'/profile;folder.mkdir(parents=True,exist_ok=True);measure=json.loads((R8/'lea-sequences/timing'/cpu/'results.json').read_text());timing={r['name']:r for r in measure['tests']};lines={k:bytearray()for k in['original','strict','maximum']};entries=[]
  for r in chosen:
   name=r['name'];old=bytes.fromhex(''.join(r['original']))+b'\xc3';new=bytes.fromhex(''.join(r['alternative']))+b'\xc3';t=timing[name];assert max(t['new_PIT_ticks'])<min(t['old_PIT_ticks']),name
   assert r['proof']['GPR_equivalence']==r['proof']['defined_flag_equivalence']=='unsat';assert not r['proof']['undefined_original_flags']and not r['proof']['undefined_alternative_flags']
   strict=new if r['proof']['strict_local_equivalence']else old;offsets={}
   for label,data in [('original',old),('strict',strict),('maximum',new)]:offsets[label]=len(lines[label]);lines[label]+=data
   entries.append({'name':name,'offsets':offsets,'sizes':{'original':len(old),'strict':len(strict),'maximum':len(new)},'PIT_source':str(R8/'lea-sequences/timing'/cpu/'results.json'),'PIT_old':t['old_median'],'PIT_new':t['new_median'],'profile_gain_reproducible_in_fixture':True,'old_debug_trace_required_for_maximum':False})
  hashes={}
  for label,data in lines.items():
   f=folder/(label+'.bin');assert not f.exists(),'Keep previous component revisions';f.write_bytes(data);hashes[label]=hashlib.sha256(data).hexdigest()
   md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);decoded=list(md.disasm(bytes(data),0));assert sum(i.size for i in decoded)==len(data)and all(i.mnemonic in['lea','mov','ret']for i in decoded)
  for e in entries:
   for n in range(128):
    state=[rng.getrandbits(32)for _ in REGS];state[4]=0x9ff0;flags=2|(rng.getrandbits(12)&0xcd5);observed=[]
    for label in['original','strict','maximum']:
     u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x1000,0x3000,unicorn.UC_PROT_READ|unicorn.UC_PROT_EXEC);u.mem_map(0x8000,0x2000,unicorn.UC_PROT_READ|unicorn.UC_PROT_WRITE);u.mem_write(0x1000,bytes(lines[label]));u.mem_write(state[4],(0x3000).to_bytes(4,'little'))
     for reg,value in zip(REGS,state):u.reg_write(reg,value)
     u.reg_write(UC_X86_REG_EFLAGS,flags);u.emu_start(0x1000+e['offsets'][label],0x3000,count=32);assert u.reg_read(UC_X86_REG_EIP)==0x3000 and u.reg_read(UC_X86_REG_ESP)==state[4]+4
     observed.append([u.reg_read(reg)for reg in REGS]+[u.reg_read(UC_X86_REG_EFLAGS)])
    assert observed[0]==observed[1]==observed[2],(profile,e['name'],state,observed);comparisons+=1
  manifest={'profile':profile,'cpu_fixture':cpu,'entries':entries,'sha256':hashes,'bytes':{k:len(v)for k,v in lines.items()},'code_bytes_recovered_vs_strict':len(lines['strict'])-len(lines['maximum']),'physical_pages_recovered':0,'trampolines_removed':0,'component_contract':'Closed entry table; inputs EBX/ESI and incoming EAX upper half; result EAX, all other full GPRs/EFLAGS preserved, common RET and stack ABI. No operand memory writes, shared memory, atomics or privileged instructions. Code PIC and immutable RX.','scope':'Standalone component prototypes with complete controlled entries, not replacements for similarly shaped Windows instructions. No installation/OS stability claim.','promotion':'not_promoted'};(folder/'manifest.json').write_text(json.dumps(manifest,indent=2));build.append(manifest)
 native=O/'components/superior-native';native.mkdir(exist_ok=True);src=O/'components/am386_dx40/original.bin';dst=native/'original.bin';assert not dst.exists();dst.write_bytes(src.read_bytes())
 (O/'component-build.json').write_text(json.dumps({'profiles':build,'full_GPR_flags_stack_comparisons':comparisons,'states_per_function_profile':128,'failures':[],'Windows_binary_changes':0,'Windows_bytes_recovered':0,'promotion':'not_promoted'},indent=2));print('Built four independent component profiles;',comparisons,'three-way state/stack comparisons passed',flush=True)
if __name__=='__main__':main()
