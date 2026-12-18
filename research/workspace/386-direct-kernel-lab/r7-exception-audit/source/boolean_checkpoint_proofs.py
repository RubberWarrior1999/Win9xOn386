"""Bounded independent SMT and machine fault cross-checks of the new gate."""
from bswap_checkpoints import *
import unicorn
from unicorn.x86_const import *
from machine_exceptions import GPRS,REALFLAGS
DEST=OUT/'machine';DEST.mkdir(exist_ok=True)
def execute(mode,old,new,tail,initial,flags,suffix):
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_16 if mode==16 else unicorn.UC_MODE_32);base=0x1000 if mode==16 else 0x40000000;u.mem_map(base,0x1000);allbytes=old+tail+suffix;u.mem_write(base,allbytes);events=[]
 def fault(uc,kind,address,size,value,data):data.append({'kind':kind,'linear_address':address,'size':size,'eip_offset':uc.reg_read(UC_X86_REG_EIP)-base,'regs':list(uc.reg_read_batch(GPRS)),'eflags':uc.reg_read(UC_X86_REG_EFLAGS)});return False
 u.hook_add(unicorn.UC_HOOK_MEM_INVALID,fault,events)
 outputs=[]
 for variant in[None,new]:
  u.mem_write(base,allbytes)
  if variant is not None:u.mem_write(base,variant)
  u.ctl_remove_cache(base,base+0x1000);u.reg_write_batch(list(zip(GPRS,[initial[r]for r in REGS])));u.reg_write(UC_X86_REG_EFLAGS,flags);events.clear()
  try:
   if variant is None or len(variant)==len(old):u.emu_start(base,base+len(allbytes),count=128)
   else:
    if variant:u.emu_start(base,base+len(variant),count=32)
    u.emu_start(base+len(old),base+len(allbytes),count=128)
  except unicorn.UcError:pass
  outputs.append(list(events))
 return outputs
def main():
 selected=[];seen=set();counts=collections.Counter();reports=[]
 paths=list((OUT/'boolean').glob('*.json'))
 def priority(path):
  r=json.loads(path.read_text());return not any(a['name'].lower()in['vga.drv','dibeng.dll','gdi32.dll','gdi.exe','ddraw.dll','glu32.dll','opengl32.dll','tcpip.sys']for a in r['aliases'])
 paths.sort(key=priority)
 for path in paths:
  r=json.loads(path.read_text())
  for s in r['alternatives']:
   if not s['strong_boundary']or s['fixup_overlap']or s['known_interior_entries']:continue
   status=s['synchronous_status'];good=status=='conditional_synchronous_state_gate_passed';bad=status=='fault_before_flag_join'
   if not(good or bad):continue
   category='positive_gate'if good else'fault_before_join';key=(s['mode'],s['original_bytes'],s['replacement_bytes'],tuple(t['bytes']for t in s['gate']['trace']),s['gate'].get('checkpoint',{}).get('bytes'))
   if key in seen or counts['selected_'+category]>=180:continue
   seen.add(key);counts['selected_'+category]+=1;selected.append((r,s,good))
  if counts['selected_positive_gate']>=180 and counts['selected_fault_before_join']>=180:break
 for r,s,good in selected:
  mode=s['mode'];oldraw=bytes.fromhex(s['original_bytes']);newraw=bytes.fromhex(s['replacement_bytes']);tail=b''.join(bytes.fromhex(t['bytes'])for t in s['gate']['trace']);old=State();new=State();item={'sha256':r['sha256'],'names':sorted({a['name']for a in r['aliases']}),'systems':sorted({a['system']for a in r['aliases']}),'block':s['block'],'address':s['address'],'mode':mode,'strong_boundary':True,'known_interior_entries':s['known_interior_entries'],'fixup_overlap':s['fixup_overlap'],'original_bytes':oldraw.hex(),'replacement_bytes':newraw.hex(),'tail_bytes':tail.hex(),'gate_status':s['synchronous_status']}
  try:
   for i in reader.details[mode].disasm(oldraw,s['address']):old.step(i)
   for i in reader.details[mode].disasm(newraw,s['address']):new.step(i)
   for i in reader.details[mode].disasm(tail,s['end']):old.step(i);new.step(i)
   q=compare(old,new);item['SMT']=q
  except Exception as e:item['status']='unsupported_independent_SMT_model';item['reason']=str(e);counts[item['status']]+=1;reports.append(item);continue
  if good:
   assert q['defined_state_query']=='unsat',item
   if q['undefined_flags_not_certified']:item['status']='defined_state_equal_undefined_bits_still_pending';counts[item['status']]+=1;reports.append(item);continue
   suffix=bytes.fromhex('678b1d00000020'if mode==16 else'8b1d00000020');vectors=[]
   for value in[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]:
    initial={r:((value^(n*0x11223344))&0xffffffff)for n,r in enumerate(REGS)}
    for flags in[0x202,0xad7,0x602]:vectors.append((initial,flags))
   comparisons=0
   for initial,flags in vectors:
    a,b=execute(mode,oldraw,newraw,tail,initial,flags,suffix);expected=len(oldraw)+len(tail)
    assert len(a)==len(b)==1 and a[0]['eip_offset']==b[0]['eip_offset']==expected,(item,a,b)
    assert a==b,(item,a,b);comparisons+=1
   item['status']='SMT_full_join_and_machine_injected_fault_passed';item['injected_fault_comparisons']=comparisons;counts['positive_machine_comparisons']+=comparisons
  elif q['defined_state_query']=='sat':
   initial=q['input_registers'];flags=0x202|sum(bit for f,bit in REALFLAGS.items()if q['input_flags'][f]);suffix=bytes.fromhex(s['gate']['checkpoint']['bytes']);a,b=execute(mode,oldraw,newraw,tail,initial,flags,suffix);expected=len(oldraw)+len(tail);item['original_fault']=a;item['replacement_fault']=b
   if len(a)==len(b)==1 and a[0]['eip_offset']==b[0]['eip_offset']==expected:
    diffs=[name for n,name in enumerate(REGS)if a[0]['regs'][n]!=b[0]['regs'][n]];diffs.extend(f for f,bit in REALFLAGS.items()if f in q['differing_components']and(a[0]['eflags']^b[0]['eflags'])&bit);assert diffs,(item,a,b);item['differing_components']=diffs;item['status']='real_next_fault_counterexample_reproduced'
   else:item['status']='SMT_counterexample_fixture_did_not_fault_at_next_source_instruction'
  else:item['status']='no_defined_counterexample_undefined_flags_or_conservative_mask_pending'
  counts[item['status']]+=1;reports.append(item)
 report={'counts':dict(counts),'cases':reports,'scope':'Up to 180 unique positive and 180 negative forms with strong boundary tags, no known interior direct targets and no fixup overlap; graphics/network prioritized. Independent Z3 partial/full-GPR and flag execution. Positive fixtures use a deliberately injected unmapped read at the unchanged join EIP; negative fixtures use the real following source instruction. The harness executes the shorter replacement then resumes at original tail EIP, so it does NOT certify any physical compaction/exact-size layout, instruction fetch or debug mapping. Undefined flags are not treated as equal. No binaries changed.'};(DEST/'boolean-checkpoint-proofs.json').write_text(json.dumps(report,indent=2));print(json.dumps(dict(counts)),flush=True)
if __name__=='__main__':main()
