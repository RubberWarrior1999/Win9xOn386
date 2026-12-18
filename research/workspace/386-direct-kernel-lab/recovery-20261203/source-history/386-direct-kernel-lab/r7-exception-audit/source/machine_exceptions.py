from bswap_checkpoints import *
import unicorn
from unicorn.x86_const import *
DEST=OUT/'machine';DEST.mkdir(exist_ok=True)
GPRS=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
REALFLAGS={'cf':1,'pf':4,'af':16,'zf':64,'sf':128,'of':2048}
def fault_run(raw,offset,initial,flags,skip=0):
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);base=0x40000000;u.mem_map(base,0x10000);u.mem_write(base,raw)
 u.reg_write_batch(list(zip(GPRS,[initial[r]for r in REGS])));u.reg_write(UC_X86_REG_EFLAGS,flags);events=[]
 def hook(uc,access,address,size,value,data):
  events.append({'access':access,'linear_address':address,'size':size,'eip_offset':uc.reg_read(UC_X86_REG_EIP)-base,'registers':dict(zip(REGS,uc.reg_read_batch(GPRS))),'eflags':uc.reg_read(UC_X86_REG_EFLAGS)});return False
 u.hook_add(unicorn.UC_HOOK_MEM_INVALID,hook)
 try:u.emu_start(base+skip,base+len(raw),count=256)
 except unicorn.UcError:pass
 return events
def bswap_replays():
 results=[];counts=collections.Counter()
 for path in(OUT/'bswap').glob('*.json'):
  r=json.loads(path.read_text())
  for s in r['pairs']:
   if s['status']!='counterexample_at_intermediate_exception':continue
   if not('memory'in s['checkpoint']['reason']or'stack'in s['checkpoint']['reason']):counts['non_memory_checkpoint_not_replayed']+=1;continue
   q=s['symbolic_comparison'];raw=bytes.fromhex(s['original_bytes']);first=next(reader.details[s['mode']].disasm(raw,0))
   if s['mode']!=32:counts['mode16_not_replayed_in_this_fixture']+=1;continue
   flags=0x202|sum(v for f,v in REALFLAGS.items()if q['input_flags'][f]);expected=s['checkpoint']['address']-s['address'];a=fault_run(raw,expected,q['input_registers'],flags);b=fault_run(raw,expected,q['input_registers'],flags,first.size)
   item={'sha256':r['sha256'],'source':r['source'],'address':s['address'],'boundary_confirmed':s['boundary_confirmed'],'original_bytes':raw.hex(),'expected_checkpoint_offset':expected,'original':a,'skip_first_BSWAP':b,'SMT_differing_components':q['differing_components']}
   if len(a)==len(b)==1 and a[0]['eip_offset']==b[0]['eip_offset']==expected:
    diff=[name for name in REGS if a[0]['registers'][name]!=b[0]['registers'][name]]
    diff.extend(f for f,bit in REALFLAGS.items()if f in q['differing_components']and(a[0]['eflags']^b[0]['eflags'])&bit)
    item['machine_differing_components']=diff;item['status']='counterexample_reproduced'if diff else'SMT_counterexample_not_reproduced';assert diff,item;counts['counterexample_reproduced']+=1
   else:item['status']='fixture_did_not_reach_expected_unmapped_operand';counts[item['status']]+=1
   results.append(item)
 (DEST/'bswap-fault-replays.json').write_text(json.dumps({'counts':dict(counts),'cases':results,'scope':'Actual x86 bytes in Unicorn flat 32-bit reference semantics. Invalid operand memory hook captures pre-handler state, not IDT/CR2/error-code delivery. Source offsets and identical checkpoint EIPs are checked; original BSWAP is a 486 semantic reference. The alternate starts immediately after the first BSWAP (explicit cancellation proposal), not an integrated 386 patch.'},indent=2));print('BSWAP fault replays',dict(counts),flush=True)
def debug_replays():
 # All real binary shapes from the prior inventory, excluding synthetic pairs.
 shapes={};modules=0
 for folder in ['boolean-v2','boolean-crossregister']:
  for path in(OLD/folder).glob('*.json'):
   if len(path.stem)!=64:continue
   r=json.loads(path.read_text());modules+=1
   for s in r.get('sites',[]):
    variants=[v['bytes']for v in s['alternatives']]if folder=='boolean-v2'else[s['replacement_bytes']]
    for v in variants:shapes[(s['mode'],s['original_bytes'],v)]=None
 engines={};eventlists={}
 for mode in[16,32]:
  u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_16 if mode==16 else unicorn.UC_MODE_32);u.mem_map(0x1000,4096);events=[]
  def intr(uc,n,data):data.append({'vector':n,'eip':uc.reg_read(UC_X86_REG_EIP),'registers':list(uc.reg_read_batch(GPRS)),'eflags':uc.reg_read(UC_X86_REG_EFLAGS)});uc.emu_stop()
  u.hook_add(unicorn.UC_HOOK_INTR,intr,events);engines[mode]=u;eventlists[mode]=events
 counts=collections.Counter();examples=[];records=[];start=time.monotonic()
 for number,(mode,old,new)in enumerate(shapes,1):
  u=engines[mode];events=eventlists[mode];outputs=[]
  for rawhex in[old,new]:
   raw=bytes.fromhex(rawhex);events.clear();u.mem_write(0x1000,raw or b'\x90');u.ctl_remove_cache(0x1000,0x2000);u.reg_write_batch(list(zip(GPRS,[0x12345678,0x55aa33cc,0xffffffff,0x80000001,0x00008800,0x00008820,0x01020304,0x11223344])));u.reg_write(UC_X86_REG_EFLAGS,0x302)
   if raw:
    try:u.emu_start(0x1000,0x1000+len(raw),count=32)
    except unicorn.UcError:pass
   outputs.append(list(events))
  a,b=outputs
  if not new:status='identity_removal_eliminates_debug_boundaries'
  elif len(a)==len(b)==1 and a[0]['vector']==b[0]['vector']==1:
   status='first_debug_trap_state_differs'if a[0]!=b[0]else'first_trap_same_later_boundaries_still_unproved'
  else:status='debug_fixture_unsupported_or_other_exception'
  counts[status]+=1;key=hashlib.sha256(repr((mode,old,new)).encode()).hexdigest();records.append({'id':key,'mode':mode,'old':old,'new':new,'status':status})
  if len(examples)<24 and status=='first_debug_trap_state_differs':examples.append({**records[-1],'original_first_event':a,'replacement_first_event':b})
  if number%5000==0:print('Debug shapes',number,'/',len(shapes),'seconds',round(time.monotonic()-start),flush=True)
 (DEST/'boolean-debug-replays.json').write_text(json.dumps({'binary_encoding_shapes':len(shapes),'counts':dict(counts),'examples':examples,'shapes':records,'scope':'Actual TF=1 execution: Unicorn emits vector 1 after the first completed instruction. Captures architectural pre-handler EIP/GPR/EFLAGS without modeling IDT entry. One fixed input per shape; matching first events are explicitly not a proof of complete debug equivalence. Native BSWAP may be a 486 reference and not executable on 386.'},indent=2));print('Boolean debug events',dict(counts),flush=True)
if __name__=='__main__':bswap_replays();debug_replays()
