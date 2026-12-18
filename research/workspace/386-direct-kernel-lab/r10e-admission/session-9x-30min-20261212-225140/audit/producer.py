"""DOS USE16 loader ID-bit probe and bridge to VMM USE32. Conditional proofs, not native execution.
Use loader prefix hashes bound in retained ISO certificates. Do not access or rebuild media."""
from core import *
import re
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3 as z
def solve(item):
 s=item['system'];me=s=='me';g=item['VMM32']
 cert=g['CPU_loader']
 p=Path(g['reference']) if not me else D/'386-cpu-identification-audit/me/ac-detection-patch/VMM32-ac-detection.VXD'
 b=p.read_bytes()[:cert['DOS_prefix_bytes']];assert sha(b)==cert['DOS_prefix_SHA256']
 read16=lambda off:struct.unpack_from('<H',b,off)[0]
 hdr=read16(8)*16;ip=hdr+read16(0x14)+read16(0x16)*16;assert hdr==512 and read16(0x16)==0
 reloc=[hdr+a+16*q for a,q in struct.iter_unpack('<HH',b[read16(24):read16(24)+4*read16(6)])]
 ds_load=0xfd0 if me else 0x17dd
 assert b[ds_load]==0xb8 and b[ds_load+3:ds_load+7]==bytes.fromhex('8ed88ed0') and ds_load+1 in reloc
 ds=read16(ds_load+1)
 probe=0x1081 if me else 0x1903
 assert b[probe:probe+27]==bytes.fromhex('669c6658668bc86635000020006650669d669c66586633c1740583')
 assert b[probe+27]==14 and b[probe+30]==16
 field=read16(probe+28)
 at=hdr+16*ds+field;assert read16(at)==0 and not any(at-1<=i<=at+1 for i in reloc)
 assert at+2<=((read16(4)-1)*512+(read16(2) or 512))
 store=0xd24 if me else 0x14c2
 assert b[store-2:store+10]==bytes.fromhex('8cd8660fb7c066c1e00466a3')
 ds_slot=read16(store+10)
 use=0x171d if me else 0x20d0
 assert b[use:use+2]==b'\x66\xa1' and read16(use+2)==ds_slot
 assert b[use+4:use+7]==bytes.fromhex('660106') and b[use+9:use+11]==bytes.fromhex('66be') and b[use+15:use+18]==bytes.fromhex('6603f0')
 delta=struct.unpack_from('<I',b,use+11)[0]
 pm=json.loads((A/(s+'-also.json')).read_bytes())['startup']
 pb=bytes.fromhex(pm['hex']);h=pb.index(bytes.fromhex('f686'),19)
 assert pb[h+6]==16
 disp=struct.unpack_from('<I',pb,h+2)[0];assert field==disp+delta
 work=collections.deque([(ip,None)]);parent={};amb=[];mapped={};direct=[];cp=[];code={}
 while work:
  a,u=work.popleft()
  if not hdr<=a<len(b) or a in parent:continue
  i=next(md[16].disasm(b[a:a+15],a),None)
  if not i:continue
  parent[a]=u;code[a]=render(i)
  for v in range(a,a+i.size):
   if v in mapped:amb.append([v,mapped[v],a])
   mapped[v]=a
  for op in i.operands:
   if op.type==x.X86_OP_MEM and not op.mem.index and not op.mem.base and (op.mem.disp<=field<op.mem.disp+op.size or op.mem.disp<=ds_slot<op.mem.disp+op.size):
    direct.append([hex(a),render(i),bool(op.access&c.CS_AC_WRITE)])
  if i.mnemonic=='cpuid':cp.append(hex(a))
  if i.group(c.CS_GRP_RET) or i.mnemonic in ('iret','hlt','int3','ud2'):continue
  if i.group(c.CS_GRP_JUMP) or i.group(c.CS_GRP_CALL):
   if i.mnemonic not in ('lcall','ljmp') and i.operands[0].type==x.X86_OP_IMM:
    dest=hdr+((i.operands[0].imm-hdr)&65535)
    work.append((dest,a))
   if i.mnemonic in ('jmp','ljmp'):continue
  work.append((a+i.size,a))
 def path(target):
  seq=[]
  if target not in parent:return None
  while target is not None:seq.append(target);target=parent[target]
  seq.reverse();return [len(seq),sha(json.dumps(seq).encode()),[hex(a) for a in seq[-6:]]]
 raw=[(hex(hit.start()),hex(mapped[hit.start()]) if hit.start() in mapped else None,code.get(mapped.get(hit.start()))) for hit in re.finditer(bytes.fromhex('0fa2'),b)]
 # Composed arithmetic. The probe tests the entire observed XOR, not ID alone.
 init,second=z.BitVecs('pushfd_first pushfd_second',32);seg=z.BitVec('DS',16);initial=z.BitVec('word_before',16)
 after=z.If(second==init,initial,initial|16)
 B=lambda n:z.BitVecVal(n,32)
 dsbase=z.ZeroExt(16,seg)<<4
 # Verify service RCL after RCR's no-CPUID branch, AL<-AH, CF independent of input.
 cf=z.BitVec('input_CF',1);sig=z.BitVec('stored_tag',32)
 rot=z.Concat(z.Extract(30,0,sig),cf);result=z.Concat(z.Extract(31,8,rot),z.Extract(15,8,rot))
 bypass=z.Or(z.Extract(31,31,sig)==1,result!=0)
 cases=[]
 def check(label,expr,want):
  solver=z.Solver();solver.add(expr);res=str(solver.check());assert res==want
  cases.append({'query':label,'expected':want,'result':res,'model':str(solver.model()) if res=='sat' else None,'smt2':solver.to_smt2()})
 check('DS_linear_field_equals_ESI_plus_disp',dsbase+field!=(dsbase+delta)+disp,'unsat')
 check('clean_386_no_ID_change_never_sets_bit4',z.And(initial&16==0,second==init,after&16!=0),'unsat')
 check('ID_change_sets_bit4',z.And(second==init^B(0x200000),after&16==0),'unsat')
 check('stale_capability_is_not_cleared',z.And(initial==16,second==init,after&16!=0),'sat')
 check('other_bit_delta_can_fool_probe',z.And(initial==0,second==init^B(1),after&16!=0),'sat')
 check('service_bypass_independent_of_incoming_CF',z.And(sig==B(0x80000000),z.Not(bypass)),'unsat')
 check('mov_al_ah_masks_bits_0_to_6',z.Not(bypass==(sig&B(0xffffff80)!=0)),'unsat')
 check('nonzero_low_tag_not_sufficient',z.And(sig==1,z.Not(bypass)),'sat')
 return {'system':s,'prefix_source':str(p),'prefix_sha256':sha(b),'DOS_header':hdr,'entry_file':hex(ip),'DS_relocated_immediate_at':hex(ds_load+1),'DS_relative':hex(ds),'field_initial_offset':hex(at),'field_initial_word':read16(at),'field_DS':hex(field),'probe':hex(probe),'probe_hex':b[probe:probe+31].hex(),'DS_base_store':hex(store-2),'DS_base_slot':hex(ds_slot),'ESI_source':hex(use),'ESI_delta':hex(delta),'protected_consumer_disp':hex(disp),'static_MZ_nodes':len(parent),'direct_accesses':direct,'overlap_byte_count':len(amb),'raw_cpuid':raw,'decoded_cpuid':cp,'paths':{hex(a):path(a) for a in [ds_load,probe,store-2,use]},'tests':cases,'limitations':'assume DS preserved and A20 address/mapping coherent; direct references only, no indirect alias or callback exclusion; ID writability modeled, not observed. Call fallthrough is a hypothesis.'}
if __name__=='__main__':
 for m in json.loads((N/'Active-ISO-VWIN32-and-CPU-loader-identity.json').read_bytes())['modules']:
  a=solve(m);save(a['system']+'-producer.json',a)
  print(a['system'],a['paths'],a['direct_accesses'],a['raw_cpuid'],a['overlap_byte_count'],flush=True)

