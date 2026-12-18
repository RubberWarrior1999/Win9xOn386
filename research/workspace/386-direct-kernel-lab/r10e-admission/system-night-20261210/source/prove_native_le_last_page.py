"""Ground last physical page reads and tail zeroing in stock VXDLDR code.
No Windows VM or file mutation. Deliberate trailer bytes are not image data.
"""
from pathlib import Path
import sys,json,struct,hashlib,datetime,itertools
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(N/'source'),str(P/'r10-performance-integration/tools/python'),str(D/'xp486-cpuid/tools/python')]
from le_readonly_v2 import LE
from unicorn import *
from unicorn.x86_const import *
import z3
SELECT=bytes.fromhex('3975238b453775038b453b')
ZERO=bytes.fromhex('8b8d0f030000e30532c0fcf3aaf8')
CAP=bytes.fromhex('3b8d0f03000076068b8d0f030000')
def hits(le,pat,after=None):
 out=[]
 for o,b in le.buffers.items():
  a=b.find(pat)
  while a>=0:out.append((o,a));a=b.find(pat,a+1)
 if after is not None:out=[v for v in out if v[0]==after[0] and after[1]<v[1]<after[1]+128]
 assert len(out)==1,(pat.hex(),out)
 return out[0]
def provenance(raw,le,o,a,n):
 meta=le.objects[o-1];logical=a//le.page_size;assert (a+n-1)//le.page_size==logical
 p=le.h+le.u(0x48)+4*(meta['page']-1+logical);pn=int.from_bytes(raw[p:p+3],'big');kind=raw[p+3]
 last=le.u(0x2c);count=le.u(0x14);declared=last if pn==count else le.page_size
 assert kind==0 and pn and a%le.page_size+n<=declared
 file=le.u(0x80)+(pn-1)*le.page_size+a%le.page_size
 assert raw[file:file+n]==le.at(o,a,n)
 return {'physical_page':pn,'declared_bytes_in_page':declared,'file_offset':file,'bytes':n,'fully_file_backed':True}
rows=[]
for system in ['98fe','98se','me']:
 path=next((P/'full-audit/stock'/system).glob('*/vxdldr.vxd'));raw=path.read_bytes();le=LE(raw)
 sel=hits(le,SELECT);zero=hits(le,ZERO);cap=hits(le,CAP,after=sel)
 origins={k:provenance(raw,le,*v,len(code)) for k,v,code in [('select',sel,SELECT),('zero',zero,ZERO),('cap',cap,CAP)]}
 u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0x100000,0x1000);u.mem_map(0x200000,0x1000);u.mem_map(0x300000,0x3000)
 ctx=0x200000;cases=0
 def execute(code):
  u.mem_write(0x100000,code);u.ctl_remove_cache(0x100000,0x101000)
  u.emu_start(0x100000,0x100000+len(code),count=10000)
 for count,last,pn in itertools.product([1,2,9,13,0x10000],[0,1,708,1144,4096],[1,2,9,13,0x10000]):
  if pn>count:continue
  u.mem_write(ctx+0x23,struct.pack('<I',count));u.mem_write(ctx+0x37,struct.pack('<II',4096,last))
  u.reg_write(UC_X86_REG_EBP,ctx);u.reg_write(UC_X86_REG_ESI,pn);u.reg_write(UC_X86_REG_EFLAGS,2)
  execute(SELECT);assert u.reg_read(UC_X86_REG_EAX)==(last if pn==count else 4096);cases+=1
 caps=0
 for selected,remaining in itertools.product([0,1,708,1144,4096],[0,1,39,708,1144,1304,5000]):
  u.mem_write(ctx+0x30f,struct.pack('<I',remaining));u.reg_write(UC_X86_REG_EBP,ctx);u.reg_write(UC_X86_REG_ECX,selected)
  execute(CAP);assert u.reg_read(UC_X86_REG_ECX)==min(selected,remaining);caps+=1
 zeros=0
 for remaining in [0,1,39,708,1144,1304,4096]:
  initial=b'\xa5'*8192;u.mem_write(0x300000,initial);u.mem_write(ctx+0x30f,struct.pack('<I',remaining))
  u.reg_write(UC_X86_REG_EBP,ctx);u.reg_write(UC_X86_REG_EDI,0x300100);u.reg_write(UC_X86_REG_EAX,0x12345678);u.reg_write(UC_X86_REG_EFLAGS,0x403)
  execute(ZERO);expected=initial[:256]+bytes(remaining)+initial[256+remaining:]
  assert bytes(u.mem_read(0x300000,8192))==expected and u.reg_read(UC_X86_REG_EDI)==0x300100+remaining
  assert not u.reg_read(UC_X86_REG_EFLAGS)&1;zeros+=1
 rows.append({'system':system,'source':str(path),'source_SHA256':hashlib.sha256(raw).hexdigest(),
  'selected_bytes_fragment':sel,'cap_by_remaining_fragment':cap,'zero_tail_fragment':zero,
  'fully_file_backed_provenance':origins,'selection_cases':cases,'cap_cases':caps,'zero_tail_cases':zeros,
  'context_layout':'LE signature at EBP+0F; LE14h at EBP23h,LE28h at EBP37h,LE2Ch at EBP3Bh. Remaining object bytes at EBP30Fh.',
  'native_selects_literal_header_last_page_size_even_zero':True})
pn,count,ps,last,remaining=z3.BitVecs('physical_page total_physical_pages page_size last_page_bytes object_remaining',32)
zero_flag=(count-pn)==0;actual=z3.If(zero_flag,last,ps);expected=z3.If(pn==count,last,ps)
s=z3.Solver();s.add(actual!=expected);assert str(s.check())=='unsat'
q=s.to_smt2();qp=N/'LE-native-last-page-selection.smt2';qp.write_text(q,encoding='utf-8',newline='\n')
valid=z3.And(z3.UGE(ps,1),z3.ULE(last,ps),z3.UGE(pn,1),z3.ULE(pn,count))
take=z3.If(z3.ULE(actual,remaining),actual,remaining)
s=z3.Solver();s.add(valid,z3.Or(z3.UGT(take,ps),z3.UGT(take,remaining),z3.UGT(remaining-take,remaining)))
assert str(s.check())=='unsat';qp2=N/'LE-native-last-page-read-cap.smt2';qp2.write_text(s.to_smt2(),encoding='utf-8',newline='\n')
examples=[]
for name in ['declicl.vxd','mrci2.vxd']:
 p=next((P/'full-audit/stock/98fe').glob('*/'+name));raw=p.read_bytes();h=struct.unpack_from('<I',raw,60)[0]
 u32=lambda a:struct.unpack_from('<I',raw,h+a)[0]
 end=u32(0x80)+(u32(0x14)-1)*u32(0x28)+u32(0x2c)
 examples.append({'module':name,'source_SHA256':hashlib.sha256(raw).hexdigest(),'declared_last_page_bytes':u32(0x2c),
  'declared_data_end':end,'file_bytes':len(raw),'trailing_non_image_bytes':len(raw)-end,
  'tail_must_not_be_copied_into_virtual_BSS':True})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'systems':rows,'file_examples':examples,
 'SMT':[{'query':p.name,'query_file_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'result':'unsat'} for p in [qp,qp2]],
 'closed':'Physical last-page byte count is LE2Ch; native code caps reads by remaining virtual bytes and zero-fills the remainder. File trailers are not BSS initializers.',
 'scope':'Isolated stock instruction fragments plus file provenance; no complete loader/runtime page residency or fault-handling claim.',
 'VM_or_image_created':False,'Windows_or_ISO_modified':False}
(N/'LE-native-last-page-proof.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'systems':3,'selection_cases':sum(r['selection_cases'] for r in rows),
 'cap_cases':sum(r['cap_cases'] for r in rows),'zero_cases':sum(r['zero_tail_cases'] for r in rows),'SMT_UNSAT':2}))
