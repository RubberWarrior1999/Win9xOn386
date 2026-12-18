from boolean_checkpoint_proofs import *
def debug_trace(raw,initial,flags):
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x1000,4096);u.mem_write(0x1000,raw);u.reg_write_batch(list(zip(GPRS,[initial[r]for r in REGS])));u.reg_write(UC_X86_REG_EFLAGS,flags|0x100);events=[]
 def intr(uc,n,data):data.append({'vector':n,'eip':uc.reg_read(UC_X86_REG_EIP),'regs':list(uc.reg_read_batch(GPRS)),'eflags':uc.reg_read(UC_X86_REG_EFLAGS)})
 u.hook_add(unicorn.UC_HOOK_INTR,intr,events);u.emu_start(0x1000,0x1000+len(raw),count=8);assert len(events)==2 and all(e['vector']==1 for e in events);return events
def fetch_trace(raw,mov_start):
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x1000,8192);start=mov_start-2;u.mem_write(start,raw);initial={r:((0x12345678^(n*0x11223344))&0xffffffff)for n,r in enumerate(REGS)};u.reg_write_batch(list(zip(GPRS,[initial[r]for r in REGS])));u.reg_write(UC_X86_REG_EFLAGS,0xad7);u.emu_start(start,mov_start,count=1);u.mem_unmap(0x2000,4096);u.ctl_remove_cache(0x1000,0x3000);events=[]
 def invalid(uc,kind,address,size,value,data):data.append({'kind':kind,'address':address,'eip':uc.reg_read(UC_X86_REG_EIP),'regs':list(uc.reg_read_batch(GPRS)),'eflags':uc.reg_read(UC_X86_REG_EFLAGS)});return False
 u.hook_add(unicorn.UC_HOOK_MEM_INVALID,invalid,events)
 try:u.emu_start(mov_start,mov_start+3,count=1)
 except unicorn.UcError:pass
 assert len(events)==1 and events[0]['address']==0x2000 and events[0]['eip']==mov_start;return events
def main():
 shapes={};strong=[]
 for path in(OUT/'movzx-boundaries').glob('*.json'):
  r=json.loads(path.read_text())
  for s in r['sites']:
   shapes[(s['original_bytes'],s['replacement_bytes'])]=s
   if s['strong_boundary']:strong.append((r,s))
 counts=collections.Counter();results=[]
 for(oldhex,newhex),s in shapes.items():
  old,new=bytes.fromhex(oldhex),bytes.fromhex(newhex)
  for value in[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]:
   initial={r:((value^(n*0x11223344))&0xffffffff)for n,r in enumerate(REGS)}
   for flags in[0x202,0xad7,0x602]:
    a,b=debug_trace(old,initial,flags),debug_trace(new,initial,flags);assert a==b,(s,a,b);counts['equal_full_TF_trace_comparisons']+=1
    a,b=execute(32,old,new,b'',initial,flags,bytes.fromhex('8b1d00000020'));assert a==b and len(a)==1;counts['equal_post_window_fault_comparisons']+=1
  for position in[0x2000,0x1ffe]:
   a,b=fetch_trace(old,position),fetch_trace(new,position);assert a==b;counts['equal_fetch_fault_comparisons']+=1
  results.append({'original_bytes':oldhex,'new_bytes':newhex,'TF_trace_equal':True,'fetch_faults_equal':True,'post_window_fault_equal':True})
 # The real unchanged next instruction is also exercised for the seven sites
 # with strong boundaries (some contain SS memory or a segment load).
 cases=[]
 for r,s in strong:
  old,new=bytes.fromhex(s['original_bytes']),bytes.fromhex(s['replacement_bytes']);tail=bytes.fromhex(s['unchanged_next_instruction']['bytes']);n=0
  for value in[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]:
   initial={r:((value^(j*0x11223344))&0xffffffff)for j,r in enumerate(REGS)}
   for flags in[0x202,0xad7,0x602]:
    a,b=execute(32,old,new,tail,initial,flags,bytes.fromhex('8b1d00000020'));assert a==b and len(a)==1,(s,a,b);n+=1
  cases.append({'sha256':r['sha256'],'names':sorted({a['name']for a in r['aliases']}),'systems':sorted({a['system']for a in r['aliases']}),'block':s['block'],'address':s['address'],'original_bytes':old.hex(),'replacement_bytes':new.hex(),'unchanged_next_instruction':s['unchanged_next_instruction'],'same_fault_context_comparisons':n});counts['equal_real_next_instruction_fault_comparisons']+=n
 report={'encoding_shapes':len(shapes),'counts':dict(counts),'shapes':results,'strong_boundary_cases':cases,'failures':[],'scope':'Same physical start/end EIPs and instruction boundaries; complete GPR/EFLAGS TF traces, injected fetch faults both at MOV start and at its final byte, and actual/injected operand faults. TF interrupt hook and invalid-memory hook capture pre-handler state, not real IDT/CR2/error code delivery. Fetch faults are injected after the unchanged zeroing instruction retires in isolation, avoiding translator lookahead. Transparent resume only: arbitrary debugger/handler register edits that invalidate upper-zero are outside the proof. These are source proposals, not installed Windows patches.'};(OUT/'machine/movzx-boundary-tests.json').write_text(json.dumps(report,indent=2));print(json.dumps({'shapes':len(shapes),'counts':dict(counts),'failures':[]}),flush=True)
if __name__=='__main__':main()
