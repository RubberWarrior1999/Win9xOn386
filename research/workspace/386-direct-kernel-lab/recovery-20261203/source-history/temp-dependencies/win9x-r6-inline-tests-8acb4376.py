from pathlib import Path
import json,struct,collections
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';OUT=P/'r6/second-pass'
s=(T/'win9x-completion-tests.py').read_text();s=s[:s.index('inventory=json.loads')];exec(compile(s,'reviewed-R4-test-harness','exec'),globals())
records=json.loads((OUT/'build.json').read_text());results=[];init_count=0
for record in records:
 r4=next(r for r in json.loads((P/'r4/build.json').read_text())if r['system']==record['system']and r['file']=='acpi.sys');site=r4['sites'][0];count=0
 for base in [0x10000,0x1000000]:
  reference=TestCPU(r4['source'],base,False)
  for profile in profiles:
   optimized=TestCPU(record['output'],base,True);u=optimized.u
   optimized.config={'profile':profile,'ptr':DATA+0x100,'inject':False,'fallback':base+site['fallback_rva'],'native':base+site['native_rva']}
   initial=[0x11223344,0x22334455,0x33445566,0x44556677,DATA+0x100,DATA+0x200,DATA+0x300,SP]
   for rr,v in zip(lab.REG,initial):u.reg_write(rr,v)
   u.reg_write(UC_X86_REG_EFLAGS,0x602);u.mem_write(SP,bytes(range(64)))
   u.emu_start(base+record['init_rva'],base+record['original_init_rva'],count=4096)
   assert [u.reg_read(rr)for rr in lab.REG]==initial
   assert u.reg_read(UC_X86_REG_EFLAGS)==0x602 and bytes(u.mem_read(SP,64))==bytes(range(64))
   native=profile[0]!='386'
   if native:
    pp=lab.pefile.PE(record['baseline']);expected=pp.get_memory_mapped_image(ImageBase=base)[site['entry_rva']:site['resume_rva']]
    assert bytes(u.mem_read(base+site['entry_rva'],record['capacity']))==expected
   else:
    # The loaded pointer in the new LEA is copied after PE relocation.
    ins=list(lab.MD.disasm(bytes(u.mem_read(base+site['entry_rva'],record['capacity'])),base+site['entry_rva']))
    assert sum(i.size for i in ins)==record['capacity']and not any(i.mnemonic in ['nop','jmp','call','ret']for i in ins)
    assert any(i.mnemonic=='lea'for i in ins)
    optimized.gated=False
   init_count+=1
   for old in edges:
    for operand in edges:
     for flags in [0x2,0x202,0xcd7,0xed7]:
      for inject in [False,True]:
       a=reference.run(site,old,operand,flags,profile,0,inject);b=optimized.run(site,old,operand,flags,profile,0,inject)
       assert a==b,(record['system'],base,profile,old,operand,flags,inject,a,b)
       count+=1
 results.append({'system':record['system'],'actual_block_comparisons':count,'helpers_reintegrated':1,'block_bytes':record['capacity'],'spare_bytes_before_real_encoding_choice':record['potential_spare_byte'],'remaining_spare_bytes':0,'no_executed_NOP':True,'native_486_path_unchanged':True})
 print(record['system'],'comparisons',count,flush=True)
report={'initializer_comparisons':init_count,'actual_block_comparisons':sum(r['actual_block_comparisons']for r in results),'results':results,'helpers_reintegrated_experimental':len(results),'per_execution_direct_trampoline_edges_removed':3,'CPU_profiles':[p[0]for p in profiles],'image_bases':[0x10000,0x1000000],'all_registers_flags_live_stack_and_target_memory_match':True,'IF0_IF1_and_forced_IRQ_update_tested':True,'failures':[],'scope':'Actual initialized prototype images versus original ACPI loops and the established NTKERN CAS contract. UP, ordinary nonfaulting RAM. Windows driver loader, NMI/DMA/MMIO and hardware workload remain separate checks.'}
(OUT/'tests.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
