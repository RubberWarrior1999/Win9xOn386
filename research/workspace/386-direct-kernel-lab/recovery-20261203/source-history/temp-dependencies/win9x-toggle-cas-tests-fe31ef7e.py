from pathlib import Path
import json,random,struct
source=Path(__file__).with_name('win9x-user-cpl3-tests.py');ns={'__file__':str(source)};exec(source.read_text().split('controls=[]')[0],ns);globals().update(ns)
O=P/'toggle-cas-review';profile=('386',False,False,0)
rng=random.Random(38602);values=[0,1,0x7f,0x80,0xff,0x100,0x7fff,0x8000,0xffff,0x10000,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]+[rng.getrandbits(32)for _ in range(58)]
not_tests=[];negative=[]
for bits,operand,reg in [(8,'byte','dl'),(16,'word','dx'),(32,'dword','edx')]:
 native=lab.asm('mov eax,[ecx];retry:mov edx,eax;not '+reg+';lock cmpxchg '+operand+' ptr [ecx],'+reg+';jne retry;mov eax,0x12345678;mov edx,0x87654321;ret',BASE)
 plain=lab.asm('lock not '+operand+' ptr [ecx];mov eax,0x12345678;mov edx,0x87654321;ret',BASE)
 fixed=lab.asm('lock not '+operand+' ptr [ecx];mov eax,0x12345678;mov edx,0x87654321;cmp eax,eax;ret',BASE)
 a,b,c=CPU(native),CPU(fixed),CPU(plain);count=0;retries=0
 for old in values:
  for flags in [0x202,0xcd7]:
   for align in range(4):
    for inject in [False,True]:
     x=a.run(BASE,END,old,0,flags,profile,align=align,inject=inject);y=b.run(BASE,END,old,0,flags,profile,align=align,inject=inject)
     assert x==y,(bits,old,flags,align,inject,x,y)
     if inject and flags&0x200:assert a.attempts==2 and b.attempts==1;retries+=1
     count+=1
 x=a.run(BASE,END,0,0,0x202,profile);z=c.run(BASE,END,0,0,0x202,profile)
 assert x[0]==z[0]and x[2:]==z[2:]and x[1]!=z[1]
 negative.append({'operation':'LOCK NOT','bits':bits,'issue':'plain NOT leaves incoming flags; successful CMPXCHG sets equal-comparison flags','original_EFLAGS':hex(x[1]),'plain_NOT_EFLAGS':hex(z[1]),'memory_and_registers_match':True})
 not_tests.append({'operand_bits':bits,'comparisons':count,'forced_retry_inputs':retries,'contract':'pure retry; stable ordinary RAM target; full old/new register results dead; successful CAS flags remain live and are reconstructed by CMP reg,reg','candidate_hex':fixed.hex()})
 print('NOT passed',bits,count,flush=True)

def indexed_run(cpu,old,index,flags,align,inject):
 u=cpu.u;ptr=0x200080+align;cpu.events=[];cpu.attempts=0;cpu.injection=False
 cpu.config={'profile':profile,'gated':False,'pointer':ptr,'inject':inject}
 for r,v in zip(lab.REG,[0x99887766,ptr,0x76543210,index,0x31415926,0x87654321,0x202000,SP]):u.reg_write(r,v)
 u.reg_write(UC_X86_REG_EFLAGS,flags);u.mem_write(0x200000,b'\xa5'*256);u.mem_write(ptr,struct.pack('<I',old));u.mem_write(SP,struct.pack('<4I',END,ptr,index,0x13579bdf))
 u.emu_start(BASE,END,count=400)
 assert not cpu.events and u.reg_read(UC_X86_REG_EIP)==END
 assert u.reg_read(UC_X86_REG_CS)&3==3 and u.reg_read(UC_X86_REG_SS)&3==3
 return([u.reg_read(r)for r in lab.REG],u.reg_read(UC_X86_REG_EFLAGS),bytes(u.mem_read(0x200000,256)),bytes(u.mem_read(SP,16)))
native=lab.asm('mov eax,[ecx];retry:mov edx,eax;btc edx,ebx;lock cmpxchg [ecx],edx;jne retry;bt eax,ebx;setc al;movzx eax,al;xor edx,edx;ret',BASE)
fixed=lab.asm('push ebx;and ebx,31;lock btc dword ptr [ecx],ebx;setc al;movzx eax,al;pop ebx;xor edx,edx;ret',BASE)
plain=lab.asm('lock btc dword ptr [ecx],ebx;setc al;movzx eax,al;xor edx,edx;ret',BASE)
a,b,c=CPU(native),CPU(fixed),CPU(plain);indices=[0,3,31,32,63,64,0xffffffff];count=0;retries=0
for old in values[:14]:
 for index in indices:
  for flags in [0x202,0xcd7]:
   for align in range(4):
    for inject in [False,True]:
     x=indexed_run(a,old,index,flags,align,inject);y=indexed_run(b,old,index,flags,align,inject)
     assert x==y,(old,index,flags,align,inject,x,y)
     if inject and flags&0x200:assert a.attempts==2 and b.attempts==1;retries+=1
     count+=1
for index in [32,63,64,0xffffffff]:
 x=indexed_run(a,0,index,0x202,0,False);z=indexed_run(c,0,index,0x202,0,False)
 assert x[2]!=z[2]
 negative.append({'operation':'LOCK BTC register index','index':hex(index),'issue':'register BTC wraps within operand; unmasked memory BTC addresses a neighboring operand','memory_mismatch':True})
btc={'comparisons':count,'forced_retry_inputs':retries,'indices':[hex(x)for x in indices],'candidate_hex':fixed.hex(),'contract':'index explicitly masked to 0..31 and restored; only old bit returned, full old/new values dead; final XOR normalizes flags'}
for code in [bytes.fromhex(x['candidate_hex'])for x in not_tests]+[fixed]:
 assert not any(any(k in i.mnemonic for k in ['cmpxchg','xadd','bswap','cli','sti','hlt'])for i in lab.MD.disasm(code,BASE))
record={'CPL':3,'IOPL':0,'new_synthetic_comparisons':sum(x['comparisons']for x in not_tests)+count,'NOT':not_tests,'variable_BTC':btc,'negative_controls':negative,'prior_unchanged_BTC_constant_index_tests':'bit-cas-review/single-bit-tests.json: 8192 comparisons, not rerun or counted here','new_Windows_sites':0,'scope':'Synthetic instruction fixtures, not Windows guest boots. One context-preserving RAM change before first atomic operation when IF=1; no concurrent scheduler, MMIO or NMI proof.'}
(O/'toggle-tests.json').write_text(json.dumps(record,indent=2));print(json.dumps({'new_comparisons':record['new_synthetic_comparisons'],'negative_controls':len(negative)}),flush=True)
