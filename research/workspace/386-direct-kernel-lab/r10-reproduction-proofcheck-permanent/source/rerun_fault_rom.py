from vm_support import O,vm_module,memory
import shutil,json,struct
src=O/'block2194-fault-ROM-r3/386';case=O/'block2194-fault-ROM-r4/386';assert not case.exists();case.mkdir(parents=True)
for n in ['86box.cfg','micro.img','cases.json','assembly.txt']:shutil.copy2(src/n,case/n)
shutil.copytree(src/'nvr',case/'nvr');tests=json.loads((case/'cases.json').read_text());v=vm_module(False);v.launch(case,False);c=v.Client(case)
try:
 for n in range(100):
  c.command('step 500');head=memory(c,0x60000,64,'bus')
  if head[:4]==b'WPF0'and int.from_bytes(head[4:8],'little')==1:break
 else:raise AssertionError('ROM did not finish')
 for t in tests:t['raw_dwords']=list(struct.unpack('<32I',memory(c,t['record'],128,'bus')))
 pairs=[]
 for a,b in zip(tests[::2],tests[1::2]):
  av=a['raw_dwords'];bv=b['raw_dwords'];pairs.append({'fault':a['fault'],'input_eax':hex(a['input_eax']),'old_fault_count':av[0],'new_fault_count':bv[0],'old_CR2':hex(av[1]),'new_CR2':hex(bv[1]),'old_error':hex(av[10]),'new_error':hex(bv[10]),'old_EIP':hex(av[11]),'new_EIP':hex(bv[11]),'saved_GPRs_equal':av[2:10]==bv[2:10],'saved_EFLAGS_equal':av[13]==bv[13],'operand_before_retry_equal':av[14]==bv[14]==0x11223344,'final_operand_equal':av[16]==bv[16]==a['input_eax'],'final_GPRs_flags_equal':av[17:26]==bv[17:26]})
 (case/'results.json').write_text(json.dumps({'tests':tests,'pair_observations':pairs,'not_a_Windows_handler_certification':True,'promotion_approved':False},indent=2));print(pairs,flush=True)
finally:
 try:c.command('screenshot '+str(case/'last.png'));c.command('quit')
 except Exception:pass
 c.close()
