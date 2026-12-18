from lab import *
import struct,random
import pefile,capstone
from unicorn import *
from unicorn.x86_const import *
MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
DATA=0x200000;STACK=0x300800;STUB=0x400000;ALT=0x410000
queue=json.loads((BASE/'helper-reintegration-queue.json').read_text())['pending_CMPXCHG'];records=json.loads((P/'r4/build.json').read_text());results=[]
def run(record,site,raw,old,operand,flags,interrupt=None):
 p=pefile.PE(record['source']);base=p.OPTIONAL_HEADER.ImageBase;image=p.get_memory_mapped_image();u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(base,(len(image)+4095)&~4095);u.mem_write(base,image);u.mem_map(DATA,0x80000);u.mem_map(0x300000,0x20000);u.mem_map(STUB,0x20000)
 u.mem_write(STUB,bytes.fromhex('8b4424040fb111c20400'));u.mem_write(site['iat_original'],struct.pack('<I',STUB))
 init=[0xabcdef01,DATA+0x10000,0x23456789,DATA+0x2000,STACK,DATA+0x30000,DATA+0x20000,DATA+0x40000]
 if record['file']=='nic1394.sys'and site['operation']=='LOCK AND':init[3]=operand
 for r,v in zip(REG,init):u.reg_write(r,v)
 u.reg_write(UC_X86_REG_EFLAGS,flags);u.mem_write(STACK,bytes(range(96)))
 target=init[3]if record['file']=='ks.sys'else init[7]
 for address in [init[1]+80,init[1]+96,init[7]+0x30,init[5]+16,init[5]+20,STACK+0x10]:u.mem_write(address,struct.pack('<I',operand))
 u.mem_write(target,struct.pack('<I',old));events=[];fired=False
 if record['file']=='ks.sys'and site['head']in[0x35f6,0x361a]:u.mem_write(STACK+0x14,struct.pack('<I',init[1]))
 start=base+site['head'];end=base+site['resume']
 if raw is not None:u.mem_write(ALT,raw);start=ALT;end=ALT+len(raw)
 def hook(uc,at,size,user):
  nonlocal fired
  op=next(MD.disasm(bytes(uc.mem_read(at,size)),at))
  boundary=(at==STUB+4)if raw is None else op.mnemonic.startswith('lock ')
  if interrupt and boundary and not fired:
   fired=True;maskable=interrupt=='IRQ';enabled=bool(uc.reg_read(UC_X86_REG_EFLAGS)&0x200)
   if not maskable or enabled:
    current=struct.unpack('<I',uc.mem_read(target,4))[0];uc.mem_write(target,struct.pack('<I',(current+5)&0xffffffff));events.append({'kind':interrupt,'before':current,'after':(current+5)&0xffffffff,'IF':enabled})
    if interrupt=='NMI+operand'and record['file']=='ks.sys':
     operand_address=init[1]+(80 if site['head']==0x35f6 else 96)if site['head']in[0x35f6,0x361a]else init[7]+0x30
     uc.mem_write(operand_address,struct.pack('<I',7));events[-1]['operand_memory_changed_to']=7
 u.hook_add(UC_HOOK_CODE,hook)
 if record['file']=='ks.sys'and site['head']in[0x3640,0x3667]:u.mem_write(init[6]+0x20,struct.pack('<I',DATA+0x50000));u.mem_write(DATA+0x50000+(36 if site['head']==0x3640 else 32),struct.pack('<I',operand))
 def invalid(uc,access,address,size,value,user):
  save('kernel-harness-invalid.json',{'module':record['file'],'site':site['head'],'base':base,'iat_RVA':site['iat_original'],'access':access,'address':address,'EIP':uc.reg_read(UC_X86_REG_EIP),'registers':[uc.reg_read(r)for r in REG],'variant':'original'if raw is None else'alternative'});return False
 u.hook_add(UC_HOOK_MEM_INVALID,invalid);u.emu_start(start,end,count=1000)
 return {'registers':[u.reg_read(r)&0xffffffff for r in REG],'flags':u.reg_read(UC_X86_REG_EFLAGS)&0x8d5,'IF':bool(u.reg_read(UC_X86_REG_EFLAGS)&0x200),'target':struct.unpack('<I',u.mem_read(target,4))[0],'live_stack':bytes(u.mem_read(STACK,64)).hex(),'injections':events}
for q in queue:
 if not q['same_size_candidate']:continue
 r=next(r for r in records if r['system']==q['system']and r['file']==q['module']);s=next(s for s in r['sites']if s['head']==q['source_start']);body=bytes.fromhex(q['fallback_body_hex']);inline=bytes.fromhex(q['inline_payload_hex']);assert sha(r['output'])==r['output_sha256'];normal=0;counterexamples=[]
 for old in [0,1,0x7fffffff,0x80000000,0xffffffff,10]:
  for operand in [0,1,3,0x80000000,0xffffffff]:
   for flags in [2,0x202,0x8d7,0xad7]:
    a=run(r,s,None,old,operand,flags);b=run(r,s,inline,old,operand,flags);c=run(r,s,body,old,operand,flags)
    if a!=b or b!=c:
     save('kernel-normal-counterexample.json',{'site':q,'original':a,'inline':b,'fallback':c,'input':[old,operand,flags]});raise AssertionError(q['id'])
    normal+=1
 for old in [10,0x7fffffff]:
  a=run(r,s,None,old,3,0x202,'NMI');b=run(r,s,inline,old,3,0x202,'NMI')
  if a!=b:counterexamples.append({'input_old':old,'operand':3,'original_CAS':a,'proposed_inline':b,'reason':'CLI excludes maskable IRQ only. An NMI writer between old-value load and LOCK operation can make returned GPR values stale even if target memory agrees.'})
 if r['file']=='ks.sys':
  a=run(r,s,None,10,3,0x202,'NMI+operand');b=run(r,s,inline,10,3,0x202,'NMI+operand');assert a['target']!=b['target']
  counterexamples.append({'original_CAS':a,'proposed_inline':b,'reason':'Counterexample with a writer to both target and operand fields. Original retry rereads the operand; one-shot LOCK operation uses the stale operand and final target memory differs. This requires excluding such writers, not merely disregarding dead return registers.'})
 p=pefile.PE(r['output']);relocs=[{'rva':e.rva,'type':e.type}for b in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in b.entries if e.type and s['head']<=e.rva<s['resume']];section=next(sec for sec in p.sections if sec.VirtualAddress<=s['head']<sec.VirtualAddress+sec.Misc_VirtualSize);helpersec=next(sec for sec in p.sections if sec.VirtualAddress<=s['fallback_rva']<sec.VirtualAddress+sec.Misc_VirtualSize)
 results.append({'site':q['id'],'source_module':r['source'],'source_sha256':r['source_sha256'],'original_loop_hex':s['original_loop'],'inline_hex':inline.hex(),'normal_all_GPR_flags_live_stack_memory_pairs':normal,'baseline_R4_helper_also_equal':True,'NMI_counterexamples':counterexamples,'native_IAT_relocations_inside_window':relocs,'caller_section':section.Name.rstrip(b'\0').decode(),'caller_NOT_PAGED':bool(section.Characteristics&0x08000000),'helper_section':helpersec.Name.rstrip(b'\0').decode(),'helper_NOT_PAGED':bool(helpersec.Characteristics&0x08000000),'requires':['UP and no NMI/DMA/other writer during load/update interval, or different retry-correct atomic algorithm','Proven resident ordinary RAM for all referenced structures; no MMIO/read side effects','Target disjoint from stack scratch and code/initializer writes','Transparent fault recovery including CLI/IF, registers, stack and relocated instruction context','Loader-time copy only after relocations; do not leave obsolete IAT fixups over replacement bytes','Certified initializer caves, executable writable permissions transition, no initializer races; retain native/failure routes'],'production_approved':False})
 print('Audited',q['id'],normal,'normal states; NMI counterexamples',len(counterexamples),flush=True)
save('kernel-contracts.json',{'sites':results,'all_six_reviewed':len(results)==6,'total_normal_pairs':sum(r['normal_all_GPR_flags_live_stack_memory_pairs']for r in results),'no_driver_binary_written':True,'unconditional_atomicity_contract_certified':False})
