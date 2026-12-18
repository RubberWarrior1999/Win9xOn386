from pathlib import Path
import json,struct,random
TMP=Path(r'C:\Users\user\AppData\Local\Temp')
s=(TMP/'win9x-completion-tests.py').read_text().split('inventory=json.loads')[0]
s=s.replace("['lock add','lock sub','lock and','lock or']","['lock add','lock sub','lock and','lock or','lock inc','xchg']")
old="u.mem_write(ptr,struct.pack('<I',(old+7)&0xffffffff))"
assert old in s;s=s.replace(old,"u.mem_write(ptr,struct.pack('<I',cfg.get('force_value',(old+7)&0xffffffff)))")
s=s.replace('self.injected=True',"self.injected=True\n    if cfg.get('force_node_global') is not None:u.mem_write(0x13750+self.delta,struct.pack('<I',cfg['force_node_global']))")
s=s.replace("cfg=self.config;assert u.reg_read(UC_X86_REG_CS)&3==0", "cfg=self.config;assert u.reg_read(UC_X86_REG_CS)&3==0\n   if a in cfg.get('extra_stops',[]):u.emu_stop();return")
s=s.replace("atomic='cmpxchg'in i.mnemonic", "if cfg.get('clear_before_retry_load')and not self.second_injected and i.mnemonic=='mov'and i.op_str=='esi, dword ptr ['+hex(0x13754+self.delta)+']':u.mem_write(cfg['ptr'],bytes(4));self.second_injected=True\n   atomic='cmpxchg'in i.mnemonic")
ns={'__file__':str(TMP/'win9x-completion-tests.py')};exec(compile(s,str(TMP/'win9x-completion-tests.py'),'exec'),ns);globals().update(ns)
O=P/'r5';record=json.loads((O/'build.json').read_text())[0];NODE=DATA+0x1000;NODE2=DATA+0x1100;FRAME=DATA+0x2000
rng=random.Random(38605);values=edges+[rng.getrandbits(32)for _ in range(24)]
def run(cpu,site,old,operand,flags,profile,force=None,align=0,out_alias=False,expected=None,force_node=False,clear_retry=False,initial_head=None,counter_fragment=False):
 u=cpu.u;cpu.events=[];cpu.routes=[];cpu.injected=False;cpu.atomics=0;cpu.second_injected=False
 ptr=site['target']+cpu.delta if site['target']else DATA+0x180+align
 cfg=cpu.config={'profile':profile,'ptr':ptr,'inject':force is not None,'fallback':cpu.base+site['fallback_rva'],'native':cpu.base+site['native_rva']}
 if force is not None:cfg['force_value']=force&0xffffffff
 if force_node:cfg['force_node_global']=NODE2
 if clear_retry:cfg.update(clear_before_retry_load=True,extra_stops=[cpu.base+0x1eaf])
 u.mem_write(DATA,b'\xa5'*0x2100);u.mem_write(SP-64,b'\xa5'*128);u.mem_write(ptr,struct.pack('<I',old));u.mem_write(NODE,struct.pack('<I',old));u.mem_write(NODE2,struct.pack('<I',old^0xffffffff))
 if initial_head is not None:u.mem_write(ptr,struct.pack('<I',initial_head&0xffffffff))
 u.mem_write(0x13750+cpu.delta,struct.pack('<I',NODE))
 initial=[0x11223344,0x76543210,0x98765432,0x12345678,old,0x87654321,FRAME,SP]
 kind=site['kind'];start=site['head'];stop=cpu.base+site['resume']
 u.mem_write(SP,struct.pack('<6I',END,DATA+0x800,ptr,operand,expected or 0,0x13579bdf))
 if kind=='drain':
  u.mem_write(FRAME-8,struct.pack('<2I',0,old))
 elif kind=='coalescing-increment':
  if counter_fragment:initial[5]=old
  else:start=0x1210;stop=END
 elif kind=='conditional-API':
  start=0x2790;stop=END
  outptr=ptr+1 if out_alias else DATA+0x800
  u.mem_write(SP,struct.pack('<6I',END,outptr,ptr,operand,expected,0x13579bdf))
 for r,v in zip(lab.REG,initial):u.reg_write(r,v)
 u.reg_write(UC_X86_REG_EFLAGS,flags);u.emu_start(cpu.base+start,stop,count=700)
 assert not cpu.events,(kind,cpu.events,hex(u.reg_read(UC_X86_REG_EIP)))
 assert u.reg_read(UC_X86_REG_EIP)in [stop]+cfg.get('extra_stops',[])
 if cpu.gated:assert cpu.routes and all(v==('fallback'if profile[0]=='386'else'native')for v in cpu.routes),cpu.routes
 live_local=bytes(u.mem_read(SP-12,8))if kind=='coalescing-increment'and not counter_fragment else bytes(u.mem_read(SP-8,4))if kind=='conditional-API'else bytes(u.mem_read(FRAME-8,8))
 result=([u.reg_read(r)for r in lab.REG],u.reg_read(UC_X86_REG_EFLAGS),bytes(u.mem_read(ptr,16)),bytes(u.mem_read(NODE,8)),bytes(u.mem_read(DATA+0x800,8)),bytes(u.mem_read(SP,32)),bytes(u.mem_read(NODE2,8)),u.reg_read(UC_X86_REG_EIP),live_local)
 return result
results=[];examples=[];engines=[(base,TestCPU(record['source'],base,False),TestCPU(record['output'],base,True))for base in [0x10000,0x1000000]]
for site in record['sites']:
 count=0;injected=0
 if site['kind']=='conditional-API':
  for base,a,b in engines:
   for old in edges:
    for expected in edges:
     for desired in edges:
      for flags in [0x202,0xcd7]:
       for profile in profiles:
        for align in [0,3]:
         for alias in [False,True]:
          for force in ([None,0,(old+7)&0xffffffff]if flags&0x200 else[None]):
           x=run(a,site,old,desired,flags,profile,force,align,alias,expected);y=run(b,site,old,desired,flags,profile,force,align,alias,expected)
           assert x==y,(site['kind'],base,old,expected,desired,flags,profile,align,alias,force,x,y)
           count+=1;injected+=int(a.injected)
 else:
  for base,a,b in engines:
   for old in values:
    proposed=NODE if site['kind']=='publication'else(old+1)&0xffffffff
    for flags in [0x202,0xcd7]:
     for profile in profiles:
      for force in ([None,0,proposed,(old+7)&0xffffffff,(old-1)&0xffffffff]if flags&0x200 else[None]):
       x=run(a,site,old,0,flags,profile,force);y=run(b,site,old,0,flags,profile,force)
       assert x==y,(site['kind'],base,old,flags,profile,force,x,y)
       count+=1;injected+=int(a.injected)
       if base==0x10000 and profile[0]=='386'and flags==0x202 and old==1 and force in [0,proposed]:
        examples.append({'kind':site['kind'],'old':old,'interference':force,'original_and_R5_equal':True,'registers':x[0],'EFLAGS':hex(x[1]),'head_after':int.from_bytes(x[2][:4],'little'),'node_next_after':int.from_bytes(x[3][:4],'little'),'live_local_hex':x[-1].hex()})
 if site['kind']=='publication':
  for base,a,b in engines:
   for old in edges:
    for profile in profiles:
     for force in [old,0,NODE]:
      x=run(a,site,old,0,0x202,profile,force,force_node=True);y=run(b,site,old,0,0x202,profile,force,force_node=True)
      assert x==y,('changed desired node',base,old,profile,force,x,y)
      count+=1;injected+=1
 if site['kind']=='drain':
  for base,a,b in engines:
   for old in edges:
    for profile in profiles:
     x=run(a,site,old,0,0x202,profile,(old+7)&0xffffffff,clear_retry=True);y=run(b,site,old,0,0x202,profile,(old+7)&0xffffffff,clear_retry=True)
     assert a.second_injected and b.second_injected and x==y,('clear after failed CAS',base,old,profile,x,y)
     assert x[-2]==base+0x1eaf
     count+=1;injected+=1
 results.append({'kind':site['kind'],'CAS_rva':hex(site['CAS']),'operation':site['operation'],'comparisons':count,'forced_interference_inputs':injected,'CPL':0,'scope':'Whole function through RET for counter and public API; original continuation or early exit before node processing for publication/drain. All GPRs, EFLAGS, head, both node links, output, live stack, saved locals and exit address compared.'})
 print(site['kind'],count,'passed',flush=True)
record_out={'actual_binary_comparisons':sum(x['comparisons']for x in results),'sites':results,'regression_examples':examples,'profiles':[x[0]for x in profiles],'source_sha256':record['source_sha256'],'output_sha256':record['output_sha256'],'failures':[],'IF_policy':'Whole-loop folding only with incoming IF=0; IF=1 retains original loops and per-atomic protected compare/store.','additional_interference_cases':{'changed_desired_node_during_publication':192,'head_cleared_after_failed_drain_CAS':64},'limits':'UP ordinary non-faulting RAM, no operand alias into transient stack scratch. Context-preserving head changes, desired-node changes and a second clear at retry reload are modeled. No complete scheduler, SMP/NMI/MMIO/DMA or guest boot proof.'}
(O/'tests.json').write_text(json.dumps(record_out,indent=2));print('TOTAL',record_out['actual_binary_comparisons'],flush=True)

