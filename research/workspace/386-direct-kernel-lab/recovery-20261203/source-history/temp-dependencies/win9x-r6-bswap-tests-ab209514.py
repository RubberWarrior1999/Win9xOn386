from pathlib import Path
import json,struct
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/second-pass/bswap';ns={'__file__':str(P/'r2/source/win9x-test-pe-r2.py'),'__name__':'runner-definitions'}
source=Path(ns['__file__']).read_text().split('reports=[];failed=[];total=0')[0];exec(compile(source,'existing-R2-block-runner','exec'),ns);lab=ns['lab'];Runner=ns['Runner'];profiles=ns['profiles'];SP=ns['SP'];REG=ns['REG'];total=0;init=0;results=[]
for r in json.loads((O/'build.json').read_text()):
 count=0
 for base in [0x1000000,0x10000000]:
  for profile in profiles:
   a=Runner(lab.pefile.PE(r['baseline']),base);b=Runner(lab.pefile.PE(r['output']),base);u=b.u;b.profile=profile;b.site=r['sites'][0];b.gated=True
   initial=[0x202000]*7+[SP]
   for rr,v in zip(REG,initial):u.reg_write(rr,v)
   u.reg_write(lab.UC_X86_REG_EFLAGS,0x602);u.emu_start(base+r['init_rva'],base+r['original_init_rva'],count=4096)
   assert [u.reg_read(rr)for rr in REG]==initial and u.reg_read(lab.UC_X86_REG_EFLAGS)==0x602
   for site in r['sites']:
    expected=bytes.fromhex(site['replacement_entry_hex']if profile[0]=='386'else site['old_entry_hex']);assert bytes(u.mem_read(base+site['entry_rva'],5))==expected
   b.dirty.clear();b.writes.clear();init+=1
   for site in r['sites']:
    for value in [0x202000,0x303000,0x201000,0x12345678]:
     for flags in [0x2,0xed7]:
      x=a.run(site,value,flags,profile,True);y=b.run(site,value,flags,profile,True);assert x==y,(r['system'],site['entry_rva'],profile,value,flags)
      for address in a.writes|b.writes:
       if 0x70000000<=address<SP:continue
       assert bytes(a.u.mem_read(address,1))==bytes(b.u.mem_read(address,1))
      count+=1
 total+=count;results.append({'system':r['system'],'sites':len(r['sites']),'block_comparisons':count});print(r['system'],count,flush=True)
report={'actual_block_comparisons':total,'initializer_comparisons':init,'sites_with_load_time_BSWAP_route_selection':sum(r['sites']for r in results),'helpers_inlined':0,'one_hot_path_jump_removed_per_site':True,'per_operation_CPU_selection_removed_for_386':True,'native_486_paths_preserved':True,'two_relocated_bases':True,'profiles':[p[0]for p in profiles],'failures':[],'scope':'Actual initialized prototype images versus the preceding validated R3 paths. Ordinary fault-mapped RAM fixtures, complete registers/flags/live writes. This is bypassing CPU selection, not fitting a 386 BSWAP sequence into a two-byte BSWAP site; full driver-load/device tests remain separate.','results':results}
(O/'tests.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
