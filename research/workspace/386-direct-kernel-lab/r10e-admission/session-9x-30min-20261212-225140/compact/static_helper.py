"""No added runtime writes: compact only the hot 386 clone, not the native dispatch."""
from inplace import *
from collections import defaultdict,deque
def direct(i):
 return i.operands and i.operands[0].type==C.x86.X86_OP_IMM
def cfg(p,win):
 base=p.OPTIONAL_HEADER.ImageBase;size=p.OPTIONAL_HEADER.SizeOfImage
 roots={p.OPTIONAL_HEADER.AddressOfEntryPoint};reloc=set();span=range(*win)
 roots.update(s.address for s in p.DIRECTORY_ENTRY_EXPORT.symbols if not s.forwarder)
 for b in p.DIRECTORY_ENTRY_BASERELOC:
  for e in b.entries:
   if e.type:
    r=int.from_bytes(p.get_data(e.rva,4),'little')-base
    if 0<=r<size:reloc.add(r)
 def executable(a):
  section=p.get_section_by_rva(a)
  return 0<=a<size and section and section.Characteristics&0x20000000
 def collect(seed):
  q=deque(seed);seen=set();incoming=set();indirect=set();reads=set();bad=set()
  while q:
   a=q.popleft()
   if a in seen or not executable(a):continue
   seen.add(a)
   try:i=one(p,a)
   except StopIteration:bad.add(a);continue
   if any(a+k in span for k in range(i.size)) and a not in span:bad.add(a)
   for op in i.operands:
    if op.type==C.x86.X86_OP_MEM and op.mem.base==0 and op.mem.index==0 and op.mem.disp-base in span:reads.add((a,op.mem.disp-base))
   if i.group(C.CS_GRP_JUMP) or i.group(C.CS_GRP_CALL):
    if direct(i):
     t=i.operands[0].imm
     if t in span:incoming.add((a,t))
     q.append(t)
    else:indirect.add(a)
   if i.group(C.CS_GRP_RET) or i.group(C.CS_GRP_IRET) or i.mnemonic in ('jmp','ljmp','int3','hlt','ud2','iret','retf'):continue
   t=a+i.size
   if t in span and a not in span:incoming.add((a,t))
   q.append(t)
  return dict(limit='conservative candidate graph; calls assumed return; unresolved indirect and data-root false positives possible',decoded=len(seen),
   seen_win=[hex(a) for a in span if a in seen],incoming=[(hex(a),hex(t)) for a,t in sorted(incoming)],
   indirect_count=len(indirect),absolute_reads=list(reads),decode_or_overlap_anomaly=[hex(z) for z in sorted(bad)][:20])
 raw=p.get_memory_mapped_image()
 ptr_hits=[]
 for t in span:
  for b,form in [(mov(t),'rva'),(mov(t+base),'va')]:
   pos=raw.find(b)
   while pos>=0:
    ptr_hits.append((hex(pos),hex(t),form));pos=raw.find(b,pos+1)
 return dict(entry_export=collect(roots),plus_relocated=collect(roots|reloc),relocated_targets=[hex(a) for a in sorted(reloc) if a in span],raw_32bit_pointers=ptr_hits)
def static_test(r,p,a,h):
 f=h['fallback_rva'];res=h['resume_rva']
 was=p.get_data(f,19)
 assert was==bytes.fromhex('9c86e0c1c01086e09d25ffff0000')+jmp(f+14,res)
 changed=candidate+jmp(f+7,res)
 assert len(changed)==12
 # Only modify the original body in a transient model; keep dead bytes,
 # never label them reusable until external references are fully closed.
 alt=bytearray(p.__data__);k=p.get_offset_from_rva(f)
 assert not [e.rva for b in p.DIRECTORY_ENTRY_BASERELOC for e in b.entries if e.type and f-3<=e.rva<f+19]
 assert not [s.address for s in p.DIRECTORY_ENTRY_EXPORT.symbols if f<=s.address<f+19]
 alt[k:k+12]=changed
 struct.pack_into('<I',alt,r['checksum_offset'],pefile.PE(data=alt).generate_checksum())
 p2=pefile.PE(data=alt);assert p2.verify_checksum()
 assert p2.get_data(a,7)==p.get_data(a,7)
 result=dict(os=r['os'],entry=hex(a),fallback=hex(f),offset=hex(k),old=was.hex(),new=changed.hex(),sha256_ram_only=sha(alt),candidate_tail_only=[hex(f+12),hex(f+19)],profiles={},admit=False)
 for base in (0x1000000,0x11230000):
  for prof in cpu:
   x,y=[Run(r,model,base,prof) for model in [p,p2]]
   assert x.init_access==y.init_access and x.init_log==y.init_log
   q=result['profiles'].setdefault(prof,dict(pairs=0,ro_pairs=0))
   for src in (0,1,0x10000,0x01000000,0xffff0000,0xffffffff,0x13579bdf,0x76543210):
    end=one(p,res+2).operands[0].imm if src>>16==0 else res+4
    for flags in (2,0x202,0x602,0xed7):
     left=execute(x,a,end,src,flags);right=execute(y,a,end,src,flags)
     assert left[0][:8]==right[0][:8] and not ((left[0][8]^right[0][8])&~16) and left[0][9]==right[0][9]
     assert not left[3] and not right[3]
     assert bytes(x.u.mem_read(SP-128,128))==bytes(y.u.mem_read(SP-128,128))
     if prof!='386':assert left==right
     else:
      assert [z for z in left[2] if not f<=z[0]<f+19]==right[2]
      q['executed_before_continuation']=[len(left[1])-2,len(right[1])-2];q['events']=[len(left[2]),len(right[2])]
     q['pairs']+=1
   l,h2=[execute(t,a,res,0,0x602,True) for t in [x,y]]
   assert l==h2 and l[3];q['ro_pairs']+=1
 result['entry_graph']=cfg(p,(a,a+7));result['helper_graph']=cfg(p,(f,f+19))
 return result
if __name__=='__main__':
 old=rows('r2/PE/build.json');out=[]
 for r,p,_ in models():
  records=[s for s in old[r['os']]['sites'] if s['original_span']==pattern.hex()]
  if not records:continue
  h=records[0];v=static_test(r,p,h['entry_rva'],h)
  out.append(v)
  print(v['os'],v['profiles'],v['entry_graph']['entry_export'],v['helper_graph']['entry_export'],flush=True)
  (O/'static-helper.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
