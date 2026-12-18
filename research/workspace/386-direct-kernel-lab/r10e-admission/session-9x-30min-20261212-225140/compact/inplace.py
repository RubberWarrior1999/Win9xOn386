"""R6e 1394BUS: synthesize and check exact-length register-only slices in RAM.
Synthetic loader only. No boot media or files modified."""
from init_compact import *
pattern=bytes.fromhex('0fc825ffff0000')
candidate=bytes.fromhex('c1e81086e085c0')
def math():
 x=Z.BitVec('eax_in',32)
 rev=Z.Concat(*(Z.Extract(i+7,i,x) for i in (0,8,16,24)))
 before=rev&0xffff
 shifted=Z.LShR(x,16)
 after=Z.Concat(Z.Extract(31,16,shifted),Z.Extract(7,0,shifted),Z.Extract(15,8,shifted))
 def logical(v):
  parity=Z.BitVecVal(1,1)
  for k in range(8):parity=parity^Z.Extract(k,k,v)
  return [v,v==0,Z.Extract(31,31,v),parity,Z.BoolVal(False),Z.BoolVal(False)]
 f=Z.Solver();f.add(Z.Or(*[aa!=bb for aa,bb in zip(logical(before),logical(after))]))
 assert f.check()==Z.unsat
 af0,af1=Z.Bools('undetermined_AF_1 undetermined_AF_2')
 f=Z.Solver();f.add(before==after,af0!=af1);assert f.check()==Z.sat
 # Without final TEST, input 01000000h gives odd parity on SHR result
 # only if the low byte would differ in parity from the exchanged one.
 f=Z.Solver();f.add(x==0x01000000,logical(shifted)[3]!=logical(after)[3]);assert f.check()==Z.sat
 # Separate rejected SE candidate: XCHG+MOVZX vs BSWAP+SHR, CF differs.
 cf=Z.BitVec('cf_in',1);f=Z.Solver()
 f.add(x==0,cf==1,Z.Extract(15,15,rev)!=cf)
 assert f.check()==Z.sat
 return dict(EAX_EBX_JZ_SF_ZF_PF_CF_OF='unsat',AF_independent_undefined='sat; not guaranteed identical',omitted_TEST_PF='sat eax=01000000h',SE_B29_movzx_CF='sat eax=0 CF=1')
def rows(name):
 return {r['system']:r for r in json.loads((P/name).read_text()) if r['file'].lower()=='1394bus.sys'}
def extra(x,r,p2,a):
 caves=x['caves']
 # Reuse one 25-byte span inside a previously active cave. No other code borrowed.
 patch0=caves[9][0]+20;spot=caves[10][0];target=caves[13][0]+7
 assert p2.get_data(patch0,5)==jmp(patch0,target)
 assert p2.get_data(spot,25)==b'\x90'*25
 block=b'\xc7\x83'+mov(a)+candidate[:4]+b'\xc7\x83'+mov(a+3)+candidate[3:]+jmp(spot+20,target)
 assert len(block)==25
 alt=bytearray(p2.__data__)
 for at,payload in [(patch0,jmp(patch0,spot)),(spot,block)]:
  loc=p2.get_offset_from_rva(at);alt[loc:loc+len(payload)]=payload
 struct.pack_into('<I',alt,r['checksum_offset'],pefile.PE(data=alt).generate_checksum())
 p3=pefile.PE(data=alt);assert p3.verify_checksum()
 assert len(byte_map(trace(p3,r['init'],r['old_init'])))==304
 return p3,dict(reused_rva=hex(spot),reused_instruction_bytes=len(block),payload=block.hex(),previous_link=hex(patch0),updated_link=jmp(patch0,spot).hex(),sha256_ram_only=sha(alt),net_recovered_in_this_variant=116)
def execute(t,a,end,v,flags,rostack=False):
 u=t.u
 restore(u,(v,0x10293847,0xfedcba98,0xffffffff,0x12345678,0x21020000,BP,SP,flags))
 t.log=[];t.access=[];t.fault=[]
 if rostack:u.mem_protect(SP&~4095,4096,U.UC_PROT_READ)
 try:u.emu_start(t.base+a,t.base+end,count=125)
 except U.UcError:
  if not rostack or not t.fault:raise
 finally:
  if rostack:u.mem_protect(SP&~4095,4096,U.UC_PROT_ALL)
 return flatten(u),list(t.log),list(t.access),list(t.fault)
def check(r,p,p3,a,h):
 branch=one(p,a+9)
 assert p.get_data(a+7,2)==bytes.fromhex('8bd8') and branch.mnemonic=='je'
 ifzero=branch.operands[0].imm;ifnz=branch.address+branch.size
 vs=[0,1,0x100,0x10000,0x01000000,0x80000000,0x80010000,0xffff,0xffff0000,0xffffffff,0xfedcba98,0x12345678]
 out=dict(runs={},negative=[],old_trace=None,new_trace=None,addr=hex(a),target_je=hex(ifzero),fallthrough=hex(ifnz))
 for base in (0x1000000,0x11230000):
  for profile in cpu:
   t1,t2=[Run(r,pp,base,profile) for pp in (p,p3)]
   direct=profile=='386'
   assert bytes(t2.u.mem_read(base+a,7))==(candidate if direct else p.get_data(a,7))
   if not direct:assert (t1.init_log,t1.init_access)==(t2.init_log,t2.init_access)
   q=out['runs'].setdefault(profile,dict(pairs=0,identical_path=not direct))
   for v in vs:
    answer=((v>>24)&255)|((v>>8)&0xff00)
    end=ifnz if answer else ifzero
    for flags in (2,0x202,0x602,0xed7):
     l,lt,la,lf=execute(t1,a,end,v,flags);rr,rt,ra,rf=execute(t2,a,end,v,flags)
     assert lf==rf==[] and l[:8]==rr[:8] and l[0]==l[1]==answer and l[-1]==rr[-1]==base+end
     assert ((l[8]^rr[8])&~0x10)==0 and (l[8]&~0x8d5)==(flags&~0x8d5)
     if direct:
      assert not ra and a+7 in rt and rt[:3]==[a,a+3,a+5]
      if not out['old_trace']:
       out['old_trace']=[hex(pc) for pc in lt]
       out['new_trace']=[hex(pc) for pc in rt]
       out['prior_stack_events']=len(la)
       out['retired_before_continuation']=[len(lt)-2,len(rt)-2]
       out['prior_transfers_before_continuation']=[instr(one(p,pc)) for pc in lt[:-2] if one(p,pc).mnemonic.startswith('j')]
     else:assert (l,lt,la)==(rr,rt,ra)
     q['pairs']+=1
   if direct:
    neg1=execute(t1,a,ifzero,0,2,True);neg2=execute(t2,a,ifzero,0,2,True)
    assert neg1[-1] and not neg2[-1]
    out['negative'].append(dict(case='synthetic_RO_stack',base=hex(base),old_fault=hex(neg1[-1][0][0]),new_fault=False))
 return out
def run():
 old=rows('r2/PE/build.json');stock=rows('r3/PE/build.json');report=dict(math=math(),modules=[])
 for x in json.loads((P/'r6/second-pass/bswap-caves/build.json').read_text()):
  r,p,p2,meta=derive(x,'dense')
  os=x['system'];raw=Path(stock[os]['source']).read_bytes();assert sha(raw)==stock[os]['original_sha256']
  orig=pefile.PE(data=raw)
  matches=[s for s in old[os]['sites'] if s['original_span']==pattern.hex()]
  assert len(matches)==raw.count(pattern)==int(os!='me')
  result=dict(os=os,stock_sha256=sha(raw),R6e_sha256=r['sha256'],exact_stock_hits=raw.count(pattern),manifest_sites=len(matches),published=False)
  report['modules'].append(result)
  if not matches:continue
  site=matches[0];a=site['entry_rva']
  assert orig.get_data(a,7)==pattern and p.get_data(a,7)==jmp(a,site['guard_rva'])+b'\x90\x90'
  assert p.get_data(site['native_rva'],7)==pattern
  assert p.get_data(site['fallback_rva'],14).hex()=='9c86e0c1c01086e09d25ffff0000'
  assert p.get_data(site['guard_rva'],97).hex()==site['guard_hex']
  rel=[e.rva for b in p.DIRECTORY_ENTRY_BASERELOC for e in b.entries if e.type and a-3<=e.rva<a+7]
  assert not rel and not any(a<=s.address<a+7 for s in p.DIRECTORY_ENTRY_EXPORT.symbols)
  assert a>>12==(a+6)>>12
  p3,design=extra(x,r,p2,a)
  first=candidate[:4]+p.get_data(a+4,3)
  assert first!=candidate and first!=p.get_data(a,7)
  result.update(guarded=p.get_data(a,7).hex(),original=pattern.hex(),variant=candidate.hex(),site_rva=hex(a),site_file=hex(p.get_offset_from_rva(a)),
   sections_write_bit=bool(p.get_section_by_rva(a).Characteristics&0x80000000),new_write_page=(a>>12 not in {e['entry']>>12 for e in r['sites']}),
   partial_publication=first.hex(),partially_decoded=[instr(i) for i in D.disasm(first,a)],
   reloc_overlaps=rel,design=design,controls=check(r,p,p3,a,site))
  print(os,result['controls']['runs'],result['controls']['retired_before_continuation'],result['new_write_page'],flush=True)
 (O/'inplace.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
if __name__=='__main__':run()
