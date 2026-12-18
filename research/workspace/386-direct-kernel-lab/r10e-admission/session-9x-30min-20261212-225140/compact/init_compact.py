"""1394BUS.SYS R6e initialization experiments kept in RAM."""
from pairs import *
def inside(span,q,n=1):return span[0]<=q and q+n<=sum(span)
def trace(pe,start,stop):
 a=start;seen=set();rows=[]
 while a!=stop:
  assert a not in seen;seen.add(a)
  i=one(pe,a);rows.append(i)
  a=dest(i) if i.mnemonic=='jmp' else a+i.size
 return rows
def byte_map(ins):
 return {i.address+k:b for i in ins for k,b in enumerate(i.bytes)}
def instr(i):
 return dict(rva=hex(i.address),hex=i.bytes.hex(),text=i.mnemonic+' '+i.op_str)
def derive(x,style):
 assert style in ('stable','dense')
 r,pe,_=analyze(x)
 raw=(Path(r['source'])).read_bytes()
 assert sha(raw)==r['sha256']
 old=trace(pe,x['init_rva'],x['original_init_rva'])
 assert len(byte_map(old))==x['padding_bytes_reused']==420
 assert sum(i.mnemonic=='jmp' for i in old)==14
 caves=x['caves'];assert all(n==34 for a,n in caves)
 rel={e.rva for b in pe.DIRECTORY_ENTRY_BASERELOC for e in b.entries if e.type}
 exports={s.address for s in pe.DIRECTORY_ENTRY_EXPORT.symbols}
 writes=[i for i in old if i.bytes[:2] in (b'\xc6\x83',b'\xc7\x83')]
 assert len(writes)==2*len(x['sites'])==36
 check=[]
 for s,first,high in zip(x['sites'],writes[::2],writes[1::2]):
  a=s['entry_rva'];oldval=pe.get_data(a,5);newval=bytes.fromhex(s['replacement_entry_hex'])
  assert oldval==bytes.fromhex(s['old_entry_hex']) and oldval[4]==newval[4]
  assert first.bytes==b'\xc7\x83'+mov(a)+newval[:4] and high.bytes==b'\xc6\x83'+mov(a+4)+newval[4:]
  assert (a>>12)==((a+4)>>12) and not any(a-3<=k<a+5 for k in rel)
  assert all(not max(a,b['entry_rva'])<min(a+5,b['entry_rva']+5) for b in x['sites'] if b!=s)
  check.append(dict(entry=hex(a),source=oldval.hex(),target=newval.hex(),first=instr(first),high=instr(high),same_page_if_aligned=True))
 patches={};new=bytearray(raw)
 def put(a,b):
  assert any(inside(c,a,len(b)) for c in caves[:14])
  assert not any(a-3<=v<a+len(b) for v in rel) and not any(a<=v<a+len(b) for v in exports)
  for j,bb in enumerate(b):
   assert a+j not in patches;patches[a+j]=bb
  f=pe.get_offset_from_rva(a);new[f:f+len(b)]=b
 if style=='stable':
  # Remove leading and trailing high stores in six caves. Avoid interior jumps.
  for q in range(2,13,2):
   a=caves[q][0]
   pred=next(i for i in old if i.mnemonic=='jmp' and dest(i)==a)
   assert pe.get_data(a,2)==pe.get_data(a+17,2)==b'\xc6\x83'
   assert pe.get_data(a+7,2)==b'\xc7\x83'
   assert dest(one(pe,a+24))==caves[q+1][0]
   put(pred.address,jmp(pred.address,a+7));put(a,b'\x90'*7)
   put(a+17,jmp(a+17,caves[q+1][0])+b'\x90'*7)
 else:
  # Eight two-store caves followed by one at the original epilogue minus 10.
  dwords=writes[2::2]
  for q in range(2,14):
   a=caves[q][0];old_length=max(k for k in byte_map(old) if inside(caves[q],k))-a+1
   if q<10:
    target=caves[q+1][0] if q<9 else caves[13][0]+7
    block=b''.join(i.bytes for i in dwords[2*(q-2):2*(q-2)+2])+jmp(a+20,target)
    assert len(block)==25
    put(a,block+b'\x90'*(old_length-25))
   elif q<13:put(a,b'\x90'*old_length)
   else:put(a,b'\x90'*7+dwords[-1].bytes)
 ck=r['checksum_offset'];struct.pack_into('<I',new,ck,pefile.PE(data=new).generate_checksum())
 p2=pefile.PE(data=new);assert p2.verify_checksum()
 post=trace(p2,x['init_rva'],x['original_init_rva'])
 oldmap=byte_map(old);postmap=byte_map(post)
 assert set(postmap)<=set(oldmap)
 assert all(i.mnemonic!='nop' for i in post)
 assert all(p2.get_data(a,1)==b'\x90' for a in set(oldmap)-set(postmap))
 assert [(i.address,i.bytes) for i in post if i.mnemonic=='jne']==[(i.address,i.bytes) for i in old if i.mnemonic=='jne']
 assert [i.bytes for i in post if i.bytes[:2]==b'\xc7\x83']==[i.bytes for i in writes[::2]]
 if style=='stable':
  assert [i.address for i in post if i.bytes[:2]==b'\xc7\x83']==[i.address for i in writes[::2]]
 rem=[i.address for i in writes[1::2] if i.address not in {j.address for j in post if j.bytes[:2]==b'\xc6\x83'}]
 assert len(rem)==(12 if style=='stable' else 18)
 for c in check:c['omitted']=int(c['high']['rva'],16) in rem
 stores=[(i.address,i.operands[0].mem.disp,i.operands[0].size,i.operands[1].imm) for i in post if i.bytes[:2] in [b'\xc6\x83',b'\xc7\x83']]
 for c in check:
  a=int(c['entry'],16)
  init=Z.BitVec('preimage',40);pre=Z.BitVecVal(int.from_bytes(bytes.fromhex(c['source']),'little'),40)
  target=Z.BitVecVal(int.from_bytes(bytes.fromhex(c['target']),'little'),40)
  v=init;seen=[]
  for _,dest_,size,n in stores:
   if a<=dest_<a+5:
    i=8*(dest_-a);mask=((1<<(size*8))-1)<<i
    v=v&~mask|((n<<i)&mask);seen.append(size)
  assert seen==([4] if c['omitted'] else [4,1])
  s=Z.Solver();s.add(Z.Extract(39,32,init)==Z.Extract(39,32,pre),v!=target);assert s.check()==Z.unsat
  c['z3_given_high_byte']='unsat'
  s=Z.Solver();s.add(v!=target)
  if c['omitted']:
   assert s.check()==Z.sat;c['without_invariant']=hex(s.model().eval(init).as_long())
  else:assert s.check()==Z.unsat
 saved=sorted(set(oldmap)-set(postmap));spans=[]
 for k in saved:
  if spans and sum(spans[-1])==k:spans[-1][1]+=1
  else:spans.append([k,1])
 assert all(k in oldmap or ck<=k<ck+4 for k,(a,b) in enumerate(zip(raw,new)) if a!=b)
 result=dict(os=x['system'],style=style,sha256=r['sha256'],sha256_in_memory=sha(new),old_live=len(oldmap),new_live=len(postmap),conditional_bytes_saved=len(saved),
  removed_writes=len(rem),old_links=13,new_links=sum(i.mnemonic=='jmp' for i in post)-1,old_insns=len(old),new_insns=len(post),new_jump_edges_removed=sum(i.mnemonic=='jmp' for i in old)-sum(i.mnemonic=='jmp' for i in post),
  moved_write_pcs=sum(a.address!=b.address for a,b in zip(writes[::2],[i for i in post if i.bytes[:2]==b'\xc7\x83'])),
  certified_free=0,spans_rva_size=spans,checks=check,old=[instr(i) for i in old],new=[instr(i) for i in post],admit=False)
 return r,pe,p2,result
def cases():
 for x in json.loads((P/'r6/second-pass/bswap-caves/build.json').read_text()):
  for style in ('stable','dense'):yield derive(x,style)
if __name__=='__main__':
 allrows=[]
 for r,pe,p2,m in cases():
  print(m['os'],m['style'],m['conditional_bytes_saved'],m['removed_writes'],m['new_links'],m['moved_write_pcs'],flush=True)
  allrows.append(m)
 (O/'init-compact.json').write_text(json.dumps(allrows,indent=2),encoding='utf-8')
