"""Use retained R6e VMM member. Conditional path only: model ID/AC and CPUID results.
Stop at helper entry or native CAS instruction, before any shared memory operation."""
from guards import *
import itertools
def test():
 r=json.loads((A/'me-bound.json').read_bytes());b=Path(r['path']).read_bytes();assert sha(b)==r['sha256']
 le=LE(b,dict(modules(b))['VMM']);o=18;code=le.buffers[o]
 assert code[0x1d70:0x1d82].hex()=='e9fb4000009090908b44240c0fb111c20c00'
 for pc in (0x1e68,0x1ea4):
  assert code[pc]==0xe8 and pc+5+struct.unpack_from('<i',code,pc+1)[0]==0x1d70 and (o,pc+1) not in le.fixups
 assert not [(a,f) for (j,a),f in le.fixups.items() if j==o and (0x1d70<=a<0x1d82 or 0x5e30<=a<0x5efd)]
 assert not [f for f in le.records if f['target'] and f['target'][0]==18 and 0x1d70<=f['target'][1]<0x1d82]
 native=0x1d7c;slow=0x5e30;off=addr(o,0)
 uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(off,0x10000);uc.mem_write(off,code);uc.mem_map(0x300000,0x20000)
 rr=uc.reg_read;wr=uc.reg_write
 regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_ESP]
 data=[0xdeadbeef,0x31415926,0x14141414]
 def trace(uc,a,n,_):
  ip=a-off;path.append(ip)
  if ip in (native,slow):uc.emu_stop();return
  if ip in (0x5e7d,0x5eb7):
   # These are PUSHFD after attempted flag writes. Project only the selected capability.
   bit=0x200000 if ip==0x5e7d else 0x40000
   if not (has_id if ip==0x5e7d else has_ac):
    old=rr(UC_X86_REG_ECX);wr(UC_X86_REG_EFLAGS,(rr(UC_X86_REG_EFLAGS)&~bit)|(old&bit))
  if ip in (0x5e8c,0x5e97):
   assert has_id and n==2 and code[ip:ip+2]==b'\x0f\xa2'
   leaf=rr(UC_X86_REG_EAX);assert leaf in [0,1]
   wr(UC_X86_REG_EAX,maxleaf if leaf==0 else fam<<8)
   for j,reg in enumerate(regs[1:4]):wr(reg,0x67676767+j)
   wr(UC_X86_REG_EIP,a+2)
 uc.hook_add(UC_HOOK_CODE,trace)
 rows=[]
 for name,has_id,has_ac,maxleaf,fam,want in [('386',False,False,0,3,slow),('486_no_ID',False,True,0,4,native),('ID_0_AC0',True,False,0,3,slow),('ID_0_AC1',True,True,0,4,native),('ID_family3',True,True,1,3,slow),('ID_family4',True,True,1,4,native),('ID_family5',True,True,1,5,native),('ID_family6',True,True,1,6,native)]:
  stats=collections.Counter()
  for align,fl in itertools.product(range(4),[2,0x203,0xcd7,0xed7]):
   before=[0x12345678+j for j in range(7)]+[sp+align]
   for reg,val in zip(regs,before):wr(reg,val)
   wr(UC_X86_REG_EFLAGS,fl)
   uc.mem_write(before[-1],u32(ret)+b''.join(map(u32,data)))
   path=[];uc.emu_start(off+0x1d70,off+0x6000,count=90)
   assert path[-1]==want and 0x5ed1 not in path and 0x1d75 not in path
   expected=before.copy()
   if want==native:expected[:3]=[data[2],data[0],data[1]]
   assert [rr(reg) for reg in regs]==expected
   mask=0xcd5|0x200
   assert (rr(UC_X86_REG_EFLAGS)^fl)&mask==0
   cp=sum(i in (0x5e8c,0x5e97) for i in path);assert cp==(0 if not has_id else 1 if maxleaf==0 else 2)
   stats[(len(path)-1,cp)]+=1
  rows.append({'mode':name,'target':hex(want),'distinct_paths':[dict(executed=n,CPUID_modelled=c,cases=v) for (n,c),v in stats.items()],'path_sample':[hex(k) for k in path]})
 first=[]
 for i in md[32].disasm(code[slow:0x5e70],slow):
  first.append([hex(i.address),render(i)])
  if i.mnemonic.startswith('ret'):break
 retmap=[hex(pos) for pos in range(len(code)-4) if code[pos] in (0xe8,0xe9) and (18,pos+1) not in le.fixups and 0x1d70<=pos+5+struct.unpack_from('<i',code,pos+1)[0]<0x1d82]
 return dict(system='me',sha256=r['sha256'],observed_layout='18:1D70 -> 5E70, 5ECA -> 5E30, 5EC6 -> 5EF0 -> 1D78 -> 1D7C',fallback_preview=first,selector_sha256=sha(code[0x5e70:0x5efd]),direct_rel32_call_jmp_or_raw=retmap,controls=rows,tests=16*len(rows),scope='Synthetic ID, AC and CPUID results by instruction hook, no native processor or 86Box. Only dispatch tested, not CLI, CAS semantics, NMI, memory or faults. Control reaches PCs only, never executes CAS or slow helper.')
if __name__=='__main__':
 z=test();save('me-selector.json',z);print(z['tests'],z['fallback_preview'])

