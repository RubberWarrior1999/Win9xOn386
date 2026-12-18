from boolean_checkpoint_proofs import *
def first_debug(raw):
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x1000,4096);u.mem_write(0x1000,raw);u.reg_write(UC_X86_REG_EAX,0x12345678);u.reg_write(UC_X86_REG_EDX,0x55aa33cc);u.reg_write(UC_X86_REG_EDI,0x80000001);u.reg_write(UC_X86_REG_EFLAGS,0x302);events=[]
 def intr(uc,n,data):data.append({'vector':n,'eip':uc.reg_read(UC_X86_REG_EIP),'registers':list(uc.reg_read_batch(GPRS)),'eflags':uc.reg_read(UC_X86_REG_EFLAGS)});uc.emu_stop()
 u.hook_add(unicorn.UC_HOOK_INTR,intr,events);u.emu_start(0x1000,0x1000+len(raw),count=16);assert len(events)==1 and events[0]['vector']==1;return events[0]
reports=[]
for path in(OUT/'boolean').glob('*.json'):
 r=json.loads(path.read_text())
 for s in r['alternatives']:
  if s['synchronous_status']!='conditional_synchronous_state_gate_passed'or not s['exact_size_encoding_count']:continue
  original=json.loads((OLD/s['inventory']/(path.stem+'.json')).read_text());v=original['sites'][s['site_index']]['alternatives'][s['alternative_index']]
  for enc in v['exact_size_encodings']:
   oldraw=bytes.fromhex(s['original_bytes']);newraw=bytes.fromhex(enc['bytes']);assert len(oldraw)==len(newraw);tail=b''.join(bytes.fromhex(t['bytes'])for t in s['gate']['trace']);old=State();new=State()
   for i in reader.details[s['mode']].disasm(oldraw+tail,s['address']):old.step(i)
   for i in reader.details[s['mode']].disasm(newraw+tail,s['address']):new.step(i)
   q=compare(old,new);assert q['defined_state_query']=='unsat'and not q['undefined_flags_not_certified'];comparisons=0
   for value in[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]:
    initial={r:((value^(n*0x11223344))&0xffffffff)for n,r in enumerate(REGS)}
    for flags in[0x202,0xad7,0x602]:
     a,b=execute(s['mode'],oldraw,newraw,tail,initial,flags,bytes.fromhex('8b1d00000020'));assert a==b and len(a)==1 and a[0]['eip_offset']==len(oldraw+tail);comparisons+=1
   a,b=first_debug(oldraw),first_debug(newraw);assert a['eip']!=b['eip']
   reports.append({'sha256':r['sha256'],'source':r['source'],'names':sorted({a['name']for a in r['aliases']}),'systems':sorted({a['system']for a in r['aliases']}),'block':s['block'],'address':s['address'],'end':s['end'],'mode':s['mode'],'original_bytes':oldraw.hex(),'exact_size_bytes':newraw.hex(),'original_instructions':s['original_instructions'],'replacement_instruction':enc['instruction'],'tail':s['gate']['trace'],'strong_boundary':s['strong_boundary'],'known_interior_entries':s['known_interior_entries'],'fixup_overlap':s['fixup_overlap'],'SMT_at_join':q,'physical_equal_length_fault_comparisons':comparisons,'first_debug_original':a,'first_debug_exact_size':b,'binary_change_applied':False,'status':'local_operand_fault_equivalence_conditioned_on_resident_fetch; strict_debug_equivalence_rejected','layout_note':'Same byte length and same common tail EIP, no executed NOP or trampoline. Source-loaded CS base/page permissions and complete indirect entries still need validation. VDD known interior entry is an independent integration blocker.','nominal_386_execution_clocks_saved':2,'measured_Windows_speedup':None})
(OUT/'exact-size-sites.json').write_text(json.dumps({'sites':reports,'site_count':len(reports),'machine_fault_comparisons':sum(r['physical_equal_length_fault_comparisons']for r in reports),'scope':'All six exact-size alternatives passing the new synchronous gate. These are proposals, not patched binaries or approvals. Full instruction-fetch residency, shared entries and debug context mapping are unresolved. No per-operation selector added.'},indent=2));print('Exact-size physical layouts checked:',len(reports),'fault comparisons:',sum(r['physical_equal_length_fault_comparisons']for r in reports),flush=True)
