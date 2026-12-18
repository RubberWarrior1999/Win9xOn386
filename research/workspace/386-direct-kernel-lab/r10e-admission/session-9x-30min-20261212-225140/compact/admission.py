"""Adversarial synthetic tests on RAM-only initialization and code-reference adjudication."""
from static_helper import *
def resolve(p,target):
 base=p.OPTIONAL_HEADER.ImageBase;size=p.OPTIONAL_HEADER.SizeOfImage
 roots={p.OPTIONAL_HEADER.AddressOfEntryPoint}
 roots.update(s.address for s in p.DIRECTORY_ENTRY_EXPORT.symbols if not s.forwarder)
 rel=set()
 for b in p.DIRECTORY_ENTRY_BASERELOC:
  for e in b.entries:
   if e.type:
    r=int.from_bytes(p.get_data(e.rva,4),'little')-base
    if 0<=r<size:rel.add(r)
 def executable(a):
  section=p.get_section_by_rva(a)
  return 0<=a<size and section and section.Characteristics&0x20000000
 q=deque(sorted(roots|rel));prev={k:None for k in q};found={};seen=set()
 while q:
  a=q.popleft()
  if a in seen or not executable(a):continue
  seen.add(a)
  try:i=one(p,a)
  except StopIteration:continue
  for z in target:
   if a<=z<a+i.size:found.setdefault(z,[]).append(instr(i))
  successors=[]
  if (i.group(C.CS_GRP_JUMP) or i.group(C.CS_GRP_CALL)) and direct(i):successors.append(i.operands[0].imm)
  if not(i.group(C.CS_GRP_RET) or i.group(C.CS_GRP_IRET) or i.mnemonic in ('jmp','ljmp','int3','hlt','ud2','iret','retf')):successors.append(a+i.size)
  for t in successors:
   if t not in prev:prev[t]=a;q.append(t)
 traces=[]
 for z in target:
  if z not in seen:continue
  path=[z]
  while prev[path[-1]] is not None:path.append(prev[path[-1]])
  traces.append(dict(site=hex(z),root=hex(path[-1]),root_relocated=path[-1] in rel,depth=len(path),nearby=[instr(one(p,k)) for k in reversed(path[:8])]))
 return {'candidate_decode_cover':{hex(k):v for k,v in found.items()},'candidate_paths':traces}
def write_controls(r,p,p3,a,patch):
 q=[]
 for base in (0x1000000,0x11230000):
  for style,model in [('old',p),('new',p3)]:
   t=Run(r,model,base,'386',False);u=t.u
   pages={s['entry']&~4095 for s in r['sites']};assert a&~4095 not in pages
   for pg in pages:u.mem_protect(base+pg,4096,U.UC_PROT_ALL)
   try:u.emu_start(base+r['init'],base+r['old_init'],count=250)
   except U.UcError:
    if style!='new' or not t.fault:raise
   assert bool(t.fault)==(style=='new')
   if style=='new':
    assert t.fault[0][:4]==(patch,U.UC_MEM_WRITE_PROT,base+a,4)
    q.append(dict(base=hex(base),existing_18_pages_writable='old completed',new_fault_pc=hex(patch),new_write=hex(a)))
  # Observe RAM after the first store and before the second.
  t=Run(r,p3,base,'386',False);u=t.u
  for pg in pages|{a&~4095}:u.mem_protect(base+pg,4096,U.UC_PROT_ALL)
  u.emu_start(base+r['init'],base+patch+10,count=250)
  assert u.reg_read(UC_X86_REG_EIP)==base+patch+10
  torn=bytes(u.mem_read(base+a,7))
  assert torn==candidate[:4]+p.get_data(a+4,3)
  q[-1].update(observed_intermediate=torn.hex(),register_only=False)
 return q
def split(m,align):
 arr=[]
 for q in m['checks']:
  if not q['omitted']:continue
  a=int(q['entry'],16);low=(4092-a)&4095
  if low%align:continue
  # Two-store local model. First dword is writable, high byte on separate RO page.
  t=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32)
  t.mem_map(0x10000,0x1000);t.mem_map(0x20000,0x20000)
  b=0x20000+low
  assert ((a+b)&4095)==4092
  t.reg_write(UC_X86_REG_EBX,b)
  t.mem_write(a+b,bytes.fromhex(q['source']))
  t.mem_protect(a+b+4,4096,U.UC_PROT_READ)
  x=bytes.fromhex(q['first']['hex']);y=bytes.fromhex(q['high']['hex'])
  t.mem_write(0x10000,x+y)
  t.emu_start(0x10000,0x10000+len(x))
  assert bytes(t.mem_read(a+b,5)).hex()==q['target']
  try:t.emu_start(0x10000+len(x),0x10000+len(x+y));raise AssertionError
  except U.UcError as e:assert e.errno==U.UC_ERR_WRITE_PROT
  arr.append(dict(site=hex(a),base_low=hex(low),section_alignment=align,whole_page_alignment=False,original_high_write_fault=True,compact_omits=True))
 return arr
if __name__=='__main__':
 out={'unaligned_base_controls':[],'extra_page_controls':{},'references':{},'calibration':{}}
 records=rows('r6/second-pass/bswap-caves/build.json')
 for m in json.loads((O/'init-compact.json').read_text()):
  out['unaligned_base_controls'].append(dict(os=m['os'],style=m['style'],cases=split(m,32 if m['os']=='me' else 16)))
 for m in json.loads((O/'inplace.json').read_text())['modules']:
  if not m['manifest_sites']:continue
  os=m['os'];x=records[os];r,p,p2,meta=derive(x,'dense');a=int(m['site_rva'],16)
  p3,s=extra(x,r,p2,a)
  out['extra_page_controls'][os]=write_controls(r,p,p3,a,int(s['reused_rva'],16))
  probes=[a,0x8060 if os=='98fe' else 0x9330]
  if os=='98fe':probes+=[0x4ad5,0x159b,0x4543,0x45ca,0x482b]
  out['references'][os]=resolve(p,probes)
  print(os,out['references'][os]['candidate_decode_cover'],flush=True)
 for name in ('386','dx2','dx4','am5x86','am5x86_160'):
  f=P/'r9-maximum-performance/cost-catalog'/name/'results.json';raw=f.read_bytes();d=json.loads(raw)
  out['calibration'][name]=dict(source=str(f),sha=sha(raw),cycles_over_empty_RET={q['name']:-q['approx_interpreter_cycles_saved_per_call'] for q in d['tests'] if q['name'] in ('AND-r32-mask16','SHR-r32-3','ROL-r32-8')})
 (O/'admission.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
