from pathlib import Path
import json,random,struct
source=Path(__file__).with_name('win9x-user-cpl3-tests.py');ns={'__file__':str(source)};exec(source.read_text().split('controls=[]')[0],ns);globals().update(ns)
O=P/'fixed-cas-review';profile=('386',False,False,0);values=[0,1,0xf,0x400,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]+[random.Random(i+386).getrandbits(32)for i in range(64)];constants_to_test=[0,1,0xffffffff,0x400,0x80000000,0xabac929c];template=[]
for constant in constants_to_test:
 old=lab.asm('mov eax,[ecx];retry:mov edx,'+hex(constant)+';lock cmpxchg [ecx],edx;jne retry;ret',BASE)
 new=lab.asm('mov edx,'+hex(constant)+';mov eax,edx;xchg [ecx],eax;cmp eax,eax;ret',BASE)
 a=CPU(old);b=CPU(new);n=0
 for val in values:
  for flags in [0x202,0xcd7]:
   for align in range(4):
    for inject in [False,True]:
     x=a.run(BASE,END,val,0,flags,profile,False,align=align,inject=inject);y=b.run(BASE,END,val,0,flags,profile,False,align=align,inject=inject)
     assert x==y,(constant,val,flags,align,inject,x,y);n+=1
 template.append({'constant':hex(constant),'comparisons':n,'scope':'Synthetic pure retry with stable address/value and no algorithmic guard. Not a new Windows patch site.'})

reads=[]
for desired,expected,old in [(0,0,0),(0,0,1),(0,0,0x400),(1,0,2),(0x400,0,1),(0xffffffff,0,2)]:
 src=lab.asm('mov eax,'+hex(expected)+';mov edx,'+hex(desired)+';lock cmpxchg [ecx],edx;ret',BASE)
 dst=lab.asm('mov edx,'+hex(desired)+';mov eax,edx;xchg [ecx],eax;ret',BASE);out=[]
 for code in [src,dst]:
  c=CPU(code);u=c.u;u.reg_write(UC_X86_REG_ECX,0x200000);u.reg_write(UC_X86_REG_ESP,SP);u.mem_write(0x200000,struct.pack('<I',old));u.mem_write(SP,struct.pack('<I',END));u.emu_start(BASE,END,count=20);out.append({'memory':int.from_bytes(u.mem_read(0x200000,4),'little'),'return_old':u.reg_read(UC_X86_REG_EAX)})
 assert out[0]['memory']==(desired if old==expected else old)and out[1]['memory']==desired
 reads.append({'desired':desired,'comparand':expected,'old':old,'original':out[0],'XCHG_candidate':out[1],'equivalent_memory':out[0]['memory']==out[1]['memory']})

rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());row=next(r for r in rows if r['system']=='me'and r['name']=='rt.sys');p=lab.pefile.PE(row['path']);base=p.OPTIONAL_HEADER.ImageBase;head=0x13754;rt=[]
for interfere in [None,0x200200,0]:
 outcomes=[]
 for label in ['original','whole-loop XCHG candidate']:
  c=CPU(p.get_memory_mapped_image(),base=base);u=c.u;u.reg_write(UC_X86_REG_ESP,SP);u.reg_write(UC_X86_REG_ESI,0xdeadbeef);u.reg_write(UC_X86_REG_EBP,0x12345678);u.reg_write(UC_X86_REG_EFLAGS,0x202);u.mem_write(SP,struct.pack('<I',END));u.mem_write(head,struct.pack('<I',0x200100));attempts=[];exit=[]
  if label!='original':u.mem_write(base+0x1e8b,lab.asm('mov edx,'+hex(head)+';xor eax,eax;xchg [edx],eax;mov esi,eax;mov [ebp-4],eax;xor ecx,ecx;xor eax,eax;test eax,eax;jmp '+hex(base+0x1eb4),base+0x1e8b))
  def hook(uc,address,size,user):
   if address in [base+0x1eb4,base+0x1eaf,base+0x1ec8]:exit.append(hex(address-base));uc.emu_stop();return
   i=next(lab.MD.disasm(bytes(uc.mem_read(address,size)),address))
   if 'cmpxchg'in i.mnemonic or i.mnemonic=='xchg':
    if not attempts and interfere is not None:uc.mem_write(head,struct.pack('<I',interfere))
    attempts.append(hex(address-base))
  u.hook_add(UC_HOOK_CODE,hook);u.emu_start(base+0x1e70,END,count=100);assert not c.events and exit
  ebp=u.reg_read(UC_X86_REG_EBP);outcomes.append({'variant':label,'head_after':int.from_bytes(u.mem_read(head,4),'little'),'ESI_list_selected_for_processing':u.reg_read(UC_X86_REG_ESI),'saved_expected':int.from_bytes(u.mem_read(ebp-4,4),'little'),'atomic_attempts':len(attempts),'exit':exit[0]})
 if interfere!=0:assert outcomes[0]['ESI_list_selected_for_processing']==outcomes[1]['ESI_list_selected_for_processing']and outcomes[0]['head_after']==outcomes[1]['head_after']==0
 else:assert outcomes[0]['ESI_list_selected_for_processing']!=outcomes[1]['ESI_list_selected_for_processing']
 rt.append({'interference_before_first_atomic':interfere,'outcomes':outcomes})
result={'CPL3_synthetic_pure_retry_comparisons':sum(t['comparisons']for t in template),'templates':template,'conditional_counterexamples':reads,
 'RT_SYS':{'system':'me','source_sha256':row['sha256'],'CAS_rva':'0x1e96','cases':rt,'decision':'Whole-loop XCHG is promising for a serialized/single-consumer drain, but not proven equivalent for arbitrary concurrent clears. Retained original algorithm until caller invariants are established; no candidate applied.',
 'scope':'Actual original drain and an experimental XCHG slice, stopping before node processing. Interference is a RAM update in an isolated instruction fixture; it is not a full kernel scheduler simulation.'},'new_Windows_sites_patched':0}
(O/'fixed-exchange-tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({'pure_retry_comparisons':result['CPL3_synthetic_pure_retry_comparisons'],'conditional_examples':len(reads),'RT_interleavings':len(rt),'new_Windows_sites_patched':0},indent=2))
