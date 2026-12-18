"""Address-size LEA audit. Inventory/proofs only; never modifies an OS image."""
from pathlib import Path
import sys,json,types,hashlib,struct,collections,time,itertools
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx/lea67';O.mkdir(exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),r'C:\Users\user\AppData\Local\Temp\win9x-z3']
import capstone,z3
C=capstone.x86
MDS={m:capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32 if m==32 else capstone.CS_MODE_16) for m in (16,32)}
for md in MDS.values():md.detail=True
REG=['eax','ecx','edx','ebx','esp','ebp','esi','edi'];A16=[(3,6),(3,7),(5,6),(5,7),(6,),(7,),(5,),(3,)]
PREFIX={0x26,0x2e,0x36,0x3e,0x64,0x65,0x66,0x67,0xf0,0xf2,0xf3}

def prefixes(raw):
 n=0
 while n<len(raw) and raw[n] in PREFIX:n+=1
 return raw[:n],n

def disp_bytes(d,n):return (d&((1<<(n*8))-1)).to_bytes(n,'little') if n else b''

def encode32(dst,terms,d):
 """Documented ModR/M+SIB only; no padding prefixes. LEA ignores DS/SS."""
 if not terms:
  yield bytes([0x8d,(dst<<3)|5])+disp_bytes(d,4),'absolute-disp32'
  yield bytes([0x8d,(dst<<3)|4,0x25])+disp_bytes(d,4),'SIB-no-index-no-base'
  return
 choices=[(terms[0],None)] if len(terms)==1 else list(dict.fromkeys(itertools.permutations(terms)))
 for base,index in choices:
  if index==4:continue
  for mod,n in [(0,0),(1,1),(2,4)]:
   if mod==0 and (d!=0 or base==5):continue
   if n==1 and not -128<=d<=127:continue
   sibs=[False,True] if index is None and base!=4 else [True]
   for sib in sibs:
    tail=bytes([((index if index is not None else 4)<<3)|base]) if sib else b''
    yield bytes([0x8d,(mod<<6)|(dst<<3)|(4 if sib else base)])+tail+disp_bytes(d,n),'SIB' if sib else 'ModR/M'

def encode16(dst,terms,d):
 for rm,t in enumerate(A16):
  if collections.Counter(t)!=collections.Counter(terms):continue
  for mod,n in [(0,0),(1,1),(2,2)]:
   if mod==0 and (d!=0 or rm==6):continue
   if n==1 and not -128<=d<=127:continue
   yield bytes([0x8d,(mod<<6)|(dst<<3)|rm])+disp_bytes(d,n),'native-16-ModR/M'
 if not terms:yield bytes([0x8d,(dst<<3)|6])+disp_bytes(d,2),'absolute-disp16'

def signature(i):
 o=i.operands[1].mem;terms=[]
 for reg,scale in [(o.base,1),(o.index,o.scale)]:
  if reg:
   name=i.reg_name(reg);parent='e'+name if len(name)==2 else name
   if parent not in REG:return None
   terms += [REG.index(parent)]*scale
 return terms,o.disp

def alternatives(raw,mode):
 i=next(MDS[mode].disasm(raw,0),None);pre,n=prefixes(raw)
 if not i or i.size!=len(raw) or i.mnemonic!='lea' or 0x67 not in pre:return []
 if any(pre.count(p)>1 for p in pre) or any(p in pre for p in [0xf0,0xf2,0xf3]):return []
 sig=signature(i)
 if sig is None:return []
 terms,d=sig;dest=i.operands[0];width=dest.size*8;name=i.reg_name(dest.reg);parent='e'+name if len(name)==2 else name;dst=REG.index(parent)
 prefix=bytes(p for p in pre if p!=0x67);native=32 if mode==32 else 16;out={}
 # Result modulo 2^16 makes signed/unsigned representatives interchangeable.
 disps=sorted(set([d,((d+32768)&65535)-32768,d&65535])) if width==16 else [d]
 for delta in disps:
  for body,basis in (encode32(dst,terms,delta) if native==32 else encode16(dst,terms,delta)):
   new=prefix+body;j=next(MDS[mode].disasm(new,0),None)
   if not j or j.size!=len(new) or j.mnemonic!='lea' or j.operands[0].size*8!=width:continue
   out[new]={'bytes':new.hex(),'size':len(new),'same_size':len(new)==len(raw),'instruction':j.mnemonic+' '+j.op_str,'basis':basis,'proof_kind':'unconditional-low16' if width==16 else 'requires-zero-extended-EA-equality','prefixes_removed':['67'],'architectural_approval':False}
 return sorted(out.values(),key=lambda a:(not a['same_size'],a['size'],a['bytes']))

def expr(i,regs):
 width=i.addr_size*8;o=i.operands[1].mem;e=z3.BitVecVal(o.disp,width)
 for r,scale in [(o.base,1),(o.index,o.scale)]:
  if r:
   name=i.reg_name(r);p='e'+name if len(name)==2 else name
   v=regs[REG.index(p)];v=z3.Extract(width-1,0,v) if width<32 else v
   e=e+v*scale
 return e

def proof(raw,new,mode):
 a=next(MDS[mode].disasm(raw,0));b=next(MDS[mode].disasm(new,0));regs=z3.BitVecs(' '.join(REG),32);flags=z3.BitVec('EFLAGS',32)
 dstname=a.reg_name(a.operands[0].reg);p='e'+dstname if len(dstname)==2 else dstname;idx=REG.index(p);width=a.operands[0].size*8
 def after(i):
  e=expr(i,regs)
  if width==16:return z3.Concat(z3.Extract(31,16,regs[idx]),z3.Extract(15,0,e))
  return z3.ZeroExt(16,e) if i.addr_size==2 else e
 x,y=after(a),after(b);s=z3.Solver();s.add(x!=y);status=s.check();report={'status':str(status),'full_destination_bits':32,'other_GPRs_and_EFLAGS':'unchanged by both LEAs','memory_accesses':0,'instruction_count':1,'same_instruction_length':len(raw)==len(new)}
 if status==z3.sat:report['counterexample']={r:hex(s.model().eval(v,model_completion=True).as_long()) for r,v in zip(REG,regs)}
 if width==32:
  t=z3.Solver();terms,d=signature(a)
  for reg in set(terms):t.add(z3.Extract(31,16,regs[reg])==0)
  # A native 32-bit result within 0..65535 cannot carry a nonzero high half.
  # Keep this as bit-vector arithmetic: BV2Int needlessly obscures this lemma.
  native=expr(b,regs) if b.addr_size==4 else expr(a,regs)
  t.add(z3.ULE(native,z3.BitVecVal(65535,32)),x!=y);report['upper_zero_and_bounded_EA_status']=str(t.check())
 return report

def catalogue():
 rows=[]
 for mode in [32,16]:
  # Native 16 address, widened to 32 in USE32; inverse synthesized from these.
  for mod in [0,1,2]:
   for rm in range(8):
    values=([0,1,0x7fff,0x8000,0xffff] if mod==0 and rm==6 else [0] if mod==0 else [-128,-1,0,1,127] if mod==1 else [-32768,-129,-128,-1,0,127,128,32767])
    for d in values:
     for dst in range(8):
      raw=b'\x66\x67\x8d'+bytes([(mod<<6)|(dst<<3)|rm])+disp_bytes(d,2 if mod==2 or(mod==0 and rm==6)else 1 if mod==1 else 0)
      if mode==16:
       # Start from valid native32 alternatives but put their address override back.
       alts=alternatives(raw,32)
       originals=[b'\x67'+bytes.fromhex(a['bytes'])[1:] for a in alts if a['same_size']]
      else:originals=[raw]
      for old in originals:
       alts=alternatives(old,mode)
       for alt in alts:
        if not alt['same_size']:continue
        pr=proof(old,bytes.fromhex(alt['bytes']),mode);assert pr['status']=='unsat',(old.hex(),alt)
        rows.append({'mode':mode,'old':old.hex(),'new':alt['bytes'],'proof':pr})
 # Parametric proofs cover ALL signed disp8/disp16 values, not only sample encodings.
 families=[]
 for rm,terms in enumerate(A16):
  for bits in [0,8,16]:
   regs=z3.BitVecs(' '.join(REG),32);d=z3.BitVec('disp',bits) if bits else None
   da=z3.SignExt(16-bits,d) if bits and bits<16 else d if bits else z3.BitVecVal(0,16)
   db=z3.SignExt(32-bits,d) if bits else z3.BitVecVal(0,32)
   a=da;b=db
   for t in terms:a=a+z3.Extract(15,0,regs[t]);b=b+regs[t]
   s=z3.Solver();s.add(a!=z3.Extract(15,0,b));status=str(s.check());assert status=='unsat'
   families.append({'rm':rm,'terms':[REG[t]for t in terms],'displacement_bits':bits,'all_32bit_source_values_and_all_displacement_values':status})
 # LEA ignores segments; no generalization to actual reads, strings or LOOP.
 bx,si=z3.BitVecs('EBX ESI',32);s=z3.Solver();s.add(z3.ZeroExt(16,z3.Extract(15,0,bx)+z3.Extract(15,0,si))!=bx+si);assert s.check()==z3.sat
 result={'z3_version':z3.get_version_string(),'encoding_instances_proved':len(rows),'parametric_families':families,'encodings':rows,'memory_generalization_counterexample':{str(v):hex(s.model().eval(v,model_completion=True).as_long())for v in [bx,si]},'scope':'All GPR sources unrestricted; destination low16 replaced, high16 unchanged, no flags or operand memory access. Same-length removes boundary motion, but concrete site entry/fixup/execute-fault checks and timing remain mandatory.'}
 (O/'formal-catalogue.json').write_text(json.dumps(result,indent=2));print('LEA catalogue',len(rows),'encoding proofs;',len(families),'parametric proofs',flush=True)

def scan():
 reader=types.ModuleType('reader');exec((P/'r6/source/win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],reader.__dict__)
 # No expensive detailed decode unless a block contains a raw prefixed LEA.
 counts=collections.Counter();reports=[];started=time.monotonic()
 for num,(sha,aliases) in enumerate(reader.groups.items(),1):
  row=aliases[0];data=Path(row['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==sha;sites=[]
  try:
   for block in reader.blocks(row,data):
    counts['executable_blocks']+=1;buf=block['buffer'];rawstarts=set();at=0
    while True:
     at=buf.find(b'\x8d',at)
     if at<0:break
     start=at
     while start>0 and at-start<13 and buf[start-1]in PREFIX:start-=1
     for off in range(start,at):
      if 0x67 in buf[off:at]:rawstarts.add(off)
     at+=1
    if not rawstarts:continue
    counts['raw_candidate_blocks']+=1;mode=block['mode'];base=block['base'];cursor=0
    # Sequential decode also consumes VxD INT20's inline service DWORD.
    while cursor<len(buf):
     restart=False
     for a,n,m,op in reader.mds[mode].disasm_lite(buf[cursor:],base+cursor):
      offset=a-base;cursor=offset+n
      if row['format']in ['LE','W3']and buf[offset:offset+2]==b'\xcd\x20':cursor=offset+6;restart=True;break
      if m!='lea':continue
      raw=buf[offset:offset+n];pre,_=prefixes(raw)
      if 0x67 not in pre:continue
      i=next(MDS[mode].disasm(raw,a),None)
      if not i:continue
      alts=alternatives(raw,mode)
      for alt in alts:
       alt['proof']=proof(raw,bytes.fromhex(alt['bytes']),mode)
      site={'block':block['label'],'object':block.get('object'),'address':a,'mode':mode,'operand_bits':i.operands[0].size*8,'original':raw.hex(),'instruction':m+' '+op,'strong_boundary':block['strong']is not None and a in block['strong'],'relocation_overlap':any(x in block['covered']for x in range(a,a+n)),'alternatives':alts,'integration':'Not approved: all-entry and timing gates pending'}
      sites.append(site);counts['lea67_sites']+=1;counts['result_'+str(site['operand_bits'])]+=1
      if any(x['same_size']and x['proof']['status']=='unsat'for x in alts):counts['same_size_unconditional_sites']+=1
     if not restart:break
   reports.append({'sha256':sha,'aliases':aliases,'format':row['format'],'sites':sites})
  except Exception as e:reports.append({'sha256':sha,'aliases':aliases,'error':repr(e),'sites':sites});counts['errors']+=1
  if num%100==0:print('LEA modules',num,'/',len(reader.groups),'sites',counts['lea67_sites'],'seconds',round(time.monotonic()-started),flush=True)
 (O/'inventory.json').write_text(json.dumps(reports,indent=2));summary={'unique_modules':len(reports),'counts':dict(counts),'changes_applied':0,'scope':'Declared uncompressed executable PE/NE/LE/W3 blocks, sequential decode; raw/data ambiguities, indirect targets, unsupported and generated code remain distinct. Not a claim that every decoded instruction executes.'};(O/'inventory-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)

if __name__=='__main__':
 if len(sys.argv)==1 or sys.argv[1]=='catalogue':catalogue()
 else:scan()
