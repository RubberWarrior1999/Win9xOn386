"""Ground LE fixup-page indexing in the actual three VXDLDR binaries.

Execute only their small pure metadata-selection fragments in isolated Unicorn;
no native Windows code, driver or file is loaded into the host or guest OS.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime,importlib.util,random
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(N/'source'),str(P/'r10-performance-integration/tools/python'),str(D/'xp486-cpuid/tools/python')]
import z3
from unicorn import *
from unicorn.x86_const import *
from le_readonly import LE
comparison=json.loads((N/'LE-page-model-comparison.json').read_text())
oldsource=(N/'source/le_readonly.py').read_text()
assert hashlib.sha256((N/'source/le_readonly.py').read_bytes()).hexdigest()==comparison['reader_source_sha256']
newsource=oldsource.replace(comparison['source_replacement_original'],comparison['source_replacement_hypothesis'])
assert newsource!=oldsource
ns={'__name__':'native_physical_page_reader'};exec(compile(newsource,'physical-source-page-reader','exec'),ns);LEPhysical=ns['LE']
spec=importlib.util.spec_from_file_location('bounded_core_audit',N/'source/audit_core_le.py');audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
def capture_graph(le):
 captured={}
 def profile(frame,event,arg):
  if frame.f_code is audit.audit.__code__ and event=='return':captured.update(frame.f_locals)
 sys.setprofile(profile)
 try:audit.audit(le)
 finally:sys.setprofile(None)
 return captured['seen']
p0,p1,p2=z3.BitVecs('page_byte0 page_byte1 page_byte2',8)
stage=z3.ZeroExt(24,p0)<<16
stage=(stage&0xffff0000)|z3.ZeroExt(16,z3.Concat(p2,p1))
actual=z3.Concat(z3.Extract(31,16,stage),z3.Extract(7,0,stage),z3.Extract(15,8,stage))
expected=z3.Concat(z3.BitVecVal(0,8),p0,p1,p2)
s=z3.Solver();s.add(actual!=expected);assert str(s.check())=='unsat'
q=s.to_smt2();(N/'LE-native-BE24.smt2').write_text(q)
logical,physical=z3.BitVecs('logical_page physical_page',32)
s=z3.Solver();s.add(z3.UGE(logical,1),z3.ULE(logical,11),z3.UGE(physical,1),z3.ULE(physical,11),logical!=physical,
  4*(logical-1)!=4*(physical-1));assert str(s.check())=='sat'
negative=s.to_smt2();(N/'LE-logical-physical-index-negative.smt2').write_text(negative)
helper=bytes.fromhex('0fb603c1e010668b430186e0394523c3')
selection=bytes.fromhex('8b75020375778d34868b56048b3603557b03757b')
rows=[];rng=random.Random(0x1e386)
for system in ['98fe','98se','me']:
 path=next((P/'full-audit/stock'/system).glob('*/vxdldr.vxd'));raw=path.read_bytes();le=LEPhysical(raw);graph=capture_graph(le)
 hits=[(o,b.find(helper),b.find(selection)) for o,b in le.buffers.items() if b.find(helper)>=0 and b.find(selection)>=0]
 assert len(hits)==1;obj,h,a=hits[0];b=le.buffers[obj]
 assert b.find(helper,h+1)<0 and b.find(selection,a+1)<0
 assert b[a-8]==0xe8 and a-8+5+struct.unpack_from('<i',b,a-7)[0]==h
 assert b[a-3:a]==bytes([0x48,0x78,b[a-1]])
 assert (obj,h) in graph and (obj,a) in graph
 assert b[a-12:a-10]==b'\x53\x56'
 worker=a+len(selection)+5+struct.unpack_from('<i',b,a+len(selection)+1)[0]
 assert b[a+len(selection)]==0xe8 and worker==h+len(helper)
 assert b[worker:worker+8]==bytes.fromhex('5351037502035502'),(system,hex(worker),b[worker:worker+16].hex())
 # The same helper feeds physical file offset (p-1)*page_size + data_pages.
 file_path=[]
 for (o,pc),r in graph.items():
  if o==obj and r['asm']=='mul dword ptr [ebp + 0x37]':
   near=b[max(0,pc-8):pc+12]
   if bytes.fromhex('03858f000000') in near:file_path.append({'offset':hex(pc),'bytes_context':near.hex()})
 assert file_path
 u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0x100000,0x20000);u.mem_map(0x200000,0x100000)
 u.mem_write(0x100000,b);u.mem_write(0x200000+0x23,struct.pack('<I',0xffffff))
 values=[0,1,2,0xff,0x100,0xffff,0x10000,0xffffff]+[rng.randrange(1<<24) for _ in range(256)]
 for value in values:
  u.mem_write(0x201000,value.to_bytes(3,'big')+b'\0');u.reg_write(UC_X86_REG_EBX,0x201000)
  u.reg_write(UC_X86_REG_EBP,0x200000);u.reg_write(UC_X86_REG_EAX,0xa5a5a5a5)
  u.reg_write(UC_X86_REG_ESP,0x2ff000);u.mem_write(0x2ff000,struct.pack('<I',0x11f000))
  u.ctl_remove_cache(0x100000,0x120000)
  u.emu_start(0x100000+h,0x11f000,count=32);assert u.reg_read(UC_X86_REG_EAX)==value
 fixtures=[]
 for pn in [1,2,6,7,8,11,31,64]:
  header=0x200000;image=0x210000;fpt=image+0x1000;records=image+0x2000
  u.mem_write(header+2,struct.pack('<I',image));u.mem_write(header+0x23,struct.pack('<I',64))
  u.mem_write(header+0x77,struct.pack('<I',0x1000));u.mem_write(header+0x7b,struct.pack('<I',0x2000))
  for j in range(65):u.mem_write(fpt+4*j,struct.pack('<I',0x40*j+3))
  u.mem_write(0x201000,pn.to_bytes(3,'big')+b'\0')
  for reg,value in [(UC_X86_REG_EBP,header),(UC_X86_REG_EBX,0x201000),(UC_X86_REG_ECX,1),
                    (UC_X86_REG_EDI,0x240000),(UC_X86_REG_ESP,0x2ff000)]:u.reg_write(reg,value)
  u.mem_write(0x2ff000,struct.pack('<I',0x11f000))
  u.ctl_remove_cache(0x100000,0x120000)
  u.emu_start(0x100000+a-12,0x100000+a+len(selection),count=64)
  start=u.reg_read(UC_X86_REG_ESI);end=u.reg_read(UC_X86_REG_EDX)
  assert start==0x2000+0x40*(pn-1)+3 and end==0x2000+0x40*pn+3,(system,pn,hex(start),hex(end),hex(u.reg_read(UC_X86_REG_EIP)))
  relative_start,relative_end=start,end
  for reg,value in [(UC_X86_REG_EBP,header),(UC_X86_REG_EBX,0x201000),(UC_X86_REG_ECX,1),
                    (UC_X86_REG_EDI,0x240000),(UC_X86_REG_ESP,0x2ff000)]:u.reg_write(reg,value)
  u.mem_write(0x2ff000,struct.pack('<I',0x11f000))
  u.ctl_remove_cache(0x100000,0x120000)
  u.emu_start(0x100000+a-12,0x100000+worker+8,count=64)
  start=u.reg_read(UC_X86_REG_ESI);end=u.reg_read(UC_X86_REG_EDX)
  assert start==records+0x40*(pn-1)+3 and end==records+0x40*pn+3
  fixtures.append({'physical_page':pn,'relative_record_start':hex(relative_start),'relative_record_end':hex(relative_end),
    'selected_absolute_record_start':hex(start),'selected_absolute_record_end':hex(end)})
 # No source record lookup for a map entry with physical page0.
 u.mem_write(0x201000,bytes(4));reads=[]
 def hook(uc,kind,address,size,value,user):
  if 0x211000<=address<0x211104:reads.append([hex(address),size])
 handle=u.hook_add(UC_HOOK_MEM_READ,hook)
 for reg,value in [(UC_X86_REG_EBP,0x200000),(UC_X86_REG_EBX,0x201000),(UC_X86_REG_ECX,1),
                   (UC_X86_REG_EDI,0x240000),(UC_X86_REG_ESP,0x2ff000)]:u.reg_write(reg,value)
 u.mem_write(0x2ff000,struct.pack('<I',0x11f000));u.ctl_remove_cache(0x100000,0x120000);u.emu_start(0x100000+a-12,0x11f000,count=64)
 u.hook_del(handle);assert not reads
 rows.append({'system':system,'source':str(path),'sha256':hashlib.sha256(raw).hexdigest(),
  'object':obj,'header_signature_LE_at_private_context_plus':'0x0f',
  'helper_offset':hex(h),'helper_hex':helper.hex(),'FPT_selection_offset':hex(a),
  'record_worker_offset':hex(worker),'record_worker_rebase_prefix':b[worker:worker+8].hex(),
  'FPT_selection_hex':selection.hex(),'rooted_boundaries_confirmed':True,
  'native_file_offset_path':file_path,'BE24_machine_cases':len(values),
  'FPT_machine_fixtures':fixtures,'zero_physical_page_FPT_reads':reads})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'native_loader_modules':rows,
 'BE24_all_values_SMT':'unsat','BE24_query_sha256':hashlib.sha256(q.encode()).hexdigest(),
 'logical_vs_physical_negative_SMT':'sat','negative_query_sha256':hashlib.sha256(negative.encode()).hexdigest(),
 'conclusion':'These actual FE/SE/Me VXDLDR paths decode the physical24-bit page number, subtract1, and use that index for the FPT. The same decoded number selects bytes in the file. A source record applies at the current logical destination page; reverse-map physical number to object/logical page when auditing.',
 'scope':'Windows VxD LE in the independently hashed loader binaries, not a claim about LX or every loader implementation.',
 'new_binary_admission':False,'Windows_or_ISO_writes':False}
(N/'LE-native-page-order-proof.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
dest=N/'source/le_readonly_v2.py'
banner='"""Revision2: physical-FPT indexing grounded in LE-native-page-order-proof.json; original reader retained."""\n'
newsource=banner+newsource
if dest.exists():assert dest.read_text()==newsource
else:dest.write_text(newsource,encoding='utf-8')
print('Native page-order proof passed for3 VXDLDR binaries;',sum(x['BE24_machine_cases'] for x in rows),'BE24 cases;24 FPT fixtures; all zero-page skips passed.')
