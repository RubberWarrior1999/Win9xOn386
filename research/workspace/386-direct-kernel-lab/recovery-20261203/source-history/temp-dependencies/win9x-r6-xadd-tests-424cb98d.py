from pathlib import Path
import json,struct
T=Path(r'C:\Users\user\AppData\Local\Temp');source=(T/'win9x-encoding-tests.py').read_text();source=source[:source.index('rng=random.Random')];exec(compile(source,'encoding-harness-functions','exec'),globals())
edges=[0,1,2,15,16,127,128,255,256,0x7fffffff,0x80000000,0xfffffffe,0xffffffff];count=0;failures=[]
for old in edges:
 for delta in edges:
  for flags in [0x2,0x3,0x202,0xcd7]:
   for alignment in range(4):
    states=[]
    for raw in [bytes.fromhex('f00fc10133c0'),bytes.fromhex('f001410033c0')]:
     u=engine(32,raw);pointer=0x300+alignment;u.reg_write(UC_X86_REG_ECX,pointer);u.reg_write(UC_X86_REG_EAX,delta);u.reg_write(UC_X86_REG_ESP,0x4000);u.reg_write(UC_X86_REG_EFLAGS,flags);u.mem_write(0x100000+pointer,struct.pack('<I',old));trace=[]
     def access(uc,kind,address,size,value,_):trace.append((kind,address,size,value if kind==unicorn.UC_MEM_WRITE else None))
     u.hook_add(unicorn.UC_HOOK_MEM_READ|unicorn.UC_HOOK_MEM_WRITE,access);u.emu_start(0x1000,0x1000+len(raw),count=2)
     states.append(([u.reg_read(rr)for rr in REGS],u.reg_read(UC_X86_REG_EFLAGS),bytes(u.mem_read(0x100000+pointer,4)),trace))
    assert states[0]==states[1],(old,delta,flags,alignment,states)
    assert int.from_bytes(states[1][2],'little')==(old+delta)&0xffffffff and states[1][0][0]==0
    count+=1
report={'full_state_and_memory_comparisons':count,'all_arithmetic_flags_equal':True,'complete_partial_register_parents_compared':True,'DS_base_nonzero_SS_different':True,'alignments':[0,1,2,3],'atomicity':'One documented memory LOCK ADD; returned XADD source value is overwritten by the existing XOR. No CLI in user mode.','source':'f00fc10133c0','replacement':'f001410033c0','original_bytes':6,'new_bytes':6,'executed_NOPs':0,'failures':[],'scope':'Architectural XADD+XOR reference in Unicorn versus the exact inlined ADD+XOR bytes. Real 386 measurements use the valid ADD fallback, not unsupported XADD.'}
out=R/'386-direct-kernel-lab/r6/second-pass/xadd/block-tests.json';out.write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
