"""Independent machine comparisons, including restart after synthetic faults.

Unicorn is not a Windows page-fault handler nor an Intel hardware proof.
"""
import sys,json,random
from vm_support import P,O
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import unicorn as U
import unicorn.x86_const as X
d=json.loads((O/'block2194-proof.json').read_text());codes=[bytes.fromhex(d[k])for k in ['old_hex','new_hex']]
regs=[getattr(X,'UC_X86_REG_'+n)for n in ['EAX','ECX','EDX','EBX','ESP','EBP','ESI','EDI']]
def run(raw,state,flags,start=0x2194,fault=None):
 u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_16);u.mem_map(0,0x20000);u.mem_write(start,raw);data=((state[5]&65535)-30)&65535;assert not(start-8<=data<start+len(raw))
 initial=b'\x11\x22\x33\x44';u.mem_write(data,initial)
 for reg,val in zip(regs,state):u.reg_write(reg,val)
 u.reg_write(X.UC_X86_REG_EFLAGS,flags);writes=[];faults=[]
 u.hook_add(U.UC_HOOK_MEM_WRITE,lambda uc,access,addr,size,value,user:writes.append([addr,size,value&((1<<(size*8))-1)]))
 if fault=='fetch':u.mem_unmap(0x3000,4096)
 elif fault=='write':u.mem_protect(data&~4095,4096,U.UC_PROT_READ)
 elif fault=='data-page':u.mem_unmap(data&~4095,4096)
 def recover(uc,access,address,size,value,user):
  faults.append({'access':access,'address':address,'size':size,'eip':uc.reg_read(X.UC_X86_REG_EIP),'registers':[uc.reg_read(r)for r in regs],'flags':uc.reg_read(X.UC_X86_REG_EFLAGS)&0x8d5})
  page=address&~4095
  if fault=='write':uc.mem_protect(page,4096,U.UC_PROT_ALL)
  else:
   uc.mem_map(page,4096)
   if fault=='fetch':uc.mem_write(page,raw[page-start:])
   else:uc.mem_write(data,initial)
  return True
 u.hook_add(U.UC_HOOK_MEM_INVALID,recover);u.emu_start(start,start+len(raw),count=16)
 return {'registers':[u.reg_read(r)&0xffffffff for r in regs],'flags':u.reg_read(X.UC_X86_REG_EFLAGS)&0x8d5,'memory':bytes(u.mem_read(data,4)).hex(),'writes':writes,'faults':faults}
rng=random.Random(0x219410);tests=[];random_pairs=0
for n in range(512):
 state=[rng.getrandbits(32)for _ in regs];state[4]=0x18000
 # Avoid writing into the code, keep all operand values including high halves.
 state[5]=(state[5]&0xffff0000)|((n*101+0x801e)&65535)
 if 0x2100<=((state[5]-30)&65535)<0x2300:continue
 flags=(rng.getrandbits(12)&0x8d5)|2;a=run(codes[0],state,flags);b=run(codes[1],state,flags);assert a==b,(n,a,b);random_pairs+=1
# Unicorn decodes a translation block ahead of retirement. Its fetch callback
# can expose the entry state, not the architecturally faulting instruction.
state=[0x89abcdef,0x12345678,0x98765432,0x10203040,0x18000,0x7654801e,0x55555555,0xaaaaaaaa]
(O/'block2194-Unicorn-fetch-limit.json').write_text(json.dumps({'old':run(codes[0],state,0x8d7,0x2ff4,'fetch'),'new':run(codes[1],state,0x8d7,0x2ff4,'fetch'),'not_used_as_architectural_fault_evidence':True,'reason':'Translation-block fetch-ahead exposes pre-block registers and different decoder request sizes. Do not mistake these callbacks for the 80386 architectural #PF checkpoint.'},indent=2))
for fault,start in [('write',0x2194),('data-page',0x2194)]:
 for eax in [0x89abcdef,0xc9abcdef]:
  state=[eax,0x12345678,0x98765432,0x10203040,0x18000,0x7654801e,0x55555555,0xaaaaaaaa];a=run(codes[0],state,0x8d7,start,fault);b=run(codes[1],state,0x8d7,start,fault);assert len(a['faults'])==len(b['faults'])==1
  aa=json.loads(json.dumps(a));bb=json.loads(json.dumps(b));aa['faults'][0].pop('eip');bb['faults'][0].pop('eip');assert aa==bb,(fault,start,a,b)
  tests.append({'fault':fault,'code_start':hex(start),'eax':hex(eax),'old_context':a,'new_context':b,'allowed_difference':'Only restart EIP relocates to the corresponding new instruction; register/flag/address/width/final data and writes agree.'})
(O/'block2194-machine-tests.json').write_text(json.dumps({'random_state_pairs':random_pairs,'fault_and_restart_pairs':tests,'passed':True,'scope':'Independent Unicorn USE16 instruction/memory model; synthetic unmapped data and read-only operand pages are restored by the test callback. Fetch-ahead limitation retained separately. Not a Windows handler or physical CPU test.','integration_approved':False},indent=2))
print('Block29 machine states and 4 operand-fault/restart pairs passed',flush=True)
