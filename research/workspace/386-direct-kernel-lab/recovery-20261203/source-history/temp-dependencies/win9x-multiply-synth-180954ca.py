"""Pure register-only 386 multiply synthesis; no executable padding or scratch registers."""
import functools,math
PARENTS={'ax':'eax','cx':'ecx','dx':'edx','bx':'ebx','sp':'esp','bp':'ebp','si':'esi','di':'edi'}
def signed(n,width):
 n&=(1<<width)-1;return n-(1<<width)if n&(1<<(width-1))else n
def abstract_chains(k,source_survives,max_steps=4):
 """Reverse addition chains plus signed binary decomposition, without a bound on k."""
 @functools.lru_cache(None)
 def solve(n,depth):
  out=[]
  if n==1:return [()]
  if depth<=0:return out
  if n==0:return [(('zero',),)]
  if n<0:
   out.extend(c+(('neg',),)for c in solve(-n,depth-1))
  else:
   for factor in [2,3,5,9]:
    if n%factor==0:
     out.extend(c+(('factor',factor),)for c in solve(n//factor,depth-1))
   # Any power-of-two factor can be one shift; x86 masks a count to 5 bits.
   for shift in range(2,32):
    if n%(1<<shift)==0:out.extend(c+(('shift',shift),)for c in solve(n>>shift,depth-1))
   if source_survives:
    # x + a*{1,2,4,8}, or a + x*{1,2,4,8}, in one LEA.
    for scale in [1,2,4,8]:
     if n>1 and(n-1)%scale==0:
      previous=(n-1)//scale
      if 0<previous<n:out.extend(c+(('lea_scale_add_one',scale),)for c in solve(previous,depth-1))
     if n>scale:out.extend(c+(('lea_add_original_scaled',scale),)for c in solve(n-scale,depth-1))
    # Signed digits cover 2**p-1 and nearby constants cheaply.
    for direction in [-1,1]:
     previous=n-direction
     if previous>0 and(previous&(previous-1)==0):
      out.extend(c+((('add_original',)if direction==1 else('sub_original',)),)for c in solve(previous,depth-1))
  # Limit equivalent syntactic variants before encoding; this is not an optimality proof.
  unique=list(dict.fromkeys(out));return sorted(unique,key=lambda c:(len(c),str(c)))[:96]
 return solve(k,max_steps)
def synthesize(k,dst,src,width,mode,ks,md,max_steps=4):
 """Return a Pareto set in actual bytes and nominal Intel execution clocks.
 The original source register is preserved when it differs from destination.
 All other registers and memory are untouched. EFLAGS require a separate proof.
 """
 k=signed(k,width);survives=dst!=src;dp=PARENTS.get(dst,dst);sp=PARENTS.get(src,src)
 def lea(base,index=None,scale=1,disp=None):
  if index=='esp':return None
  terms=[]
  if base:terms.append(base)
  if index:terms.append(index+('*'+str(scale)if scale!=1 else''))
  if disp is not None:terms.append(str(disp))
  if not terms:terms=['0']
  return 'lea '+dst+',['+'+'.join(terms)+']'
 def encode(lines):
  if not lines or any(v is None for v in lines):return None
  try:
   rawparts=[]
   for line in lines:
    if mode==16 and line.startswith('lea ')and any(name in line.split('[',1)[1]for name in ['eax','ecx','edx','ebx','esp','ebp','esi','edi']):
     import keystone
     assembler32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
     core=bytes(assembler32.asm(line)[0])
     if core.startswith(b'\x66'):core=core[1:]
     rawparts.append((b'\x66'if width==32 else b'')+b'\x67'+core)
    else:rawparts.append(bytes(ks.asm(line)[0]))
   raw=b''.join(rawparts);ii=list(md.disasm(raw,0))
  except Exception:return None
  if not ii or sum(i.size for i in ii)!=len(raw):return None
  if any(i.mnemonic in ['nop','jmp','push','pop','call']for i in ii):return None
  # Intel nominal execution counts: LEA/ADD/SUB/MOV/NEG/AND 2, SHL 3.
  cycles=sum(3 if i.mnemonic in ['shl','sal']else 2 for i in ii)
  if any(i.mnemonic not in ['lea','add','sub','mov','neg','and','shl','sal']for i in ii):return None
  for i in ii:
   if i.mnemonic=='lea':
    m=i.operands[1].mem
    if i.reg_name(m.index)=='esp':return None
   elif any(op.type==3 for op in i.operands):return None
  # Independently interpret the decoded low-width linear expression. Never
  # trust the assembler's textual addressing choice, especially in USE16.
  modulus=1<<width;values={name:None for name in ['eax','ecx','edx','ebx','esp','ebp','esi','edi']};values[sp]=(1,0)
  def getreg(i,reg):return values.get(PARENTS.get(i.reg_name(reg),i.reg_name(reg)))
  for i in ii:
   ops=i.operands
   if not ops or ops[0].type!=1 or PARENTS.get(i.reg_name(ops[0].reg),i.reg_name(ops[0].reg))!=dp or ops[0].size*8!=width:return None
   old=values[dp];result=None
   if i.mnemonic=='lea':
    mem=ops[1].mem;a=getreg(i,mem.base)if mem.base else(0,0);b=getreg(i,mem.index)if mem.index else(0,0)
    if a is not None and b is not None:result=(a[0]+b[0]*mem.scale,a[1]+b[1]*mem.scale+mem.disp)
   elif i.mnemonic=='mov':result=getreg(i,ops[1].reg)if ops[1].type==1 else(0,ops[1].imm)
   elif i.mnemonic in ['add','sub']:
    other=getreg(i,ops[1].reg)if ops[1].type==1 else(0,ops[1].imm)
    if old is not None and other is not None:
     sign=1 if i.mnemonic=='add'else-1;result=(old[0]+sign*other[0],old[1]+sign*other[1])
    elif i.mnemonic=='sub'and ops[1].type==1 and ops[1].reg==ops[0].reg:result=(0,0)
   elif i.mnemonic=='and'and ops[1].type==2 and ops[1].imm==0:result=(0,0)
   elif i.mnemonic=='neg'and old is not None:result=(-old[0],-old[1])
   elif i.mnemonic in ['shl','sal']and old is not None:
    shift=ops[1].imm&31;result=(old[0]<<shift,old[1]<<shift)
   if result is None:return None
   values[dp]=(result[0]%modulus,result[1]%modulus)
  if values[dp]!=(k%modulus,0):return None
  return {'assembly':'; '.join(i.mnemonic+' '+i.op_str for i in ii),'bytes':raw.hex(),'length':len(raw),'instructions':len(ii),'nominal_386_clocks':cycles,'prefix_bytes':sum(sum(x!=0 for x in i.prefix)for i in ii),'scratch_registers':[],'requires_status_flags_dead':True}
 paths=[]
 # Highest priority: one real instruction, with no padding.
 if k==0:
  paths += [[f'sub {dst},{dst}'],[f'and {dst},0'],[lea(None,None,1,0)]]
 if k==1:paths += [[f'mov {dst},{src}'],[lea(sp,None,1,0)]]
 if k==-1 and dst==src:paths.append([f'neg {dst}'])
 if k in [2,3,5,9]:
  paths.append([lea(sp,sp,{2:1,3:2,5:4,9:8}[k])])
  if k==2 and dst==src:paths.append([f'add {dst},{dst}'])
 if k in [2,4,8]:paths.append([lea(None,sp,k)])
 unsigned=k&((1<<width)-1)
 if unsigned and unsigned&(unsigned-1)==0 and dst==src:
  shift=unsigned.bit_length()-1
  if 0<shift<32:paths.append([f'shl {dst},{shift}'])
 for chain in abstract_chains(k,survives,max_steps):
  lines=[];coefficient=1;initialized=dst==src
  for op in chain:
   name=op[0]
   if name=='zero':lines=[f'sub {dst},{dst}'];initialized=True;coefficient=0;continue
   if not initialized:
    if name=='factor'and op[1]in [2,3,5,9]:
     factor=op[1];direct=lea(sp,sp,{2:1,3:2,5:4,9:8}[factor])
     if direct is not None:lines.append(direct);initialized=True;coefficient=factor;continue
    lines.append(f'mov {dst},{src}');initialized=True
   if name=='factor':
    factor=op[1]
    if factor==2:lines.append(f'add {dst},{dst}')
    else:lines.append(lea(dp,dp,{3:2,5:4,9:8}[factor]))
    coefficient*=factor
   elif name=='shift':lines.append(f'shl {dst},{op[1]}');coefficient<<=op[1]
   elif name=='neg':lines.append(f'neg {dst}');coefficient=-coefficient
   elif name=='lea_scale_add_one':lines.append(lea(sp,dp,op[1]));coefficient=coefficient*op[1]+1
   elif name=='lea_add_original_scaled':lines.append(lea(dp,sp,op[1]));coefficient+=op[1]
   elif name=='add_original':lines.append(f'add {dst},{src}');coefficient+=1
   elif name=='sub_original':lines.append(f'sub {dst},{src}');coefficient-=1
  if signed(coefficient,width)!=k:continue
  if not lines and k==1:lines=[f'mov {dst},{src}']
  paths.append(lines)
 out={}
 if k==1 and dst==src:
  out['']={'assembly':'<remove identity multiply>','bytes':'','length':0,'instructions':0,'nominal_386_clocks':0,'prefix_bytes':0,'scratch_registers':[],'requires_status_flags_dead':True,'requires_block_compaction':True}
 regnames=['eax','ecx','edx','ebx','esp','ebp','esi','edi'];dr=regnames.index(dp);sr=regnames.index(sp)
 special=[];operand_prefix=b'\x66'if width!=mode else b''
 if k==0:special.append(operand_prefix+bytes([0xc7,0xc0|dr])+bytes(width//8))
 if k==1:
  address_prefix=b'\x67'if mode==16 else b''
  special.append(operand_prefix+address_prefix+bytes([0x8d,0x80|(dr<<3)|sr])+(b'\x24'if sr==4 else b'')+bytes(4))
 for raw in special:
  ii=list(md.disasm(raw,0))
  if len(ii)==1 and ii[0].size==len(raw):
   i=ii[0];out[raw.hex()]={'assembly':i.mnemonic+' '+i.op_str,'bytes':raw.hex(),'length':len(raw),'instructions':1,'nominal_386_clocks':2,'prefix_bytes':sum(x!=0 for x in i.prefix),'scratch_registers':[],'requires_status_flags_dead':True}
 for path in paths:
  result=encode(path)
  if result:out[result['bytes']]=result
  if result and result['instructions']==1:
   ins=next(md.disasm(bytes.fromhex(result['bytes']),0));raw=bytes(ins.bytes)
   if ins.mnemonic in ['shl','sal']and len(ins.operands)==2 and ins.operands[1].imm==1:
    off=ins.modrm_offset
    if raw[off-1]==0xd1:
     expanded=raw[:off-1]+b'\xc1'+raw[off:]+b'\x01'
     v=dict(result,bytes=expanded.hex(),length=len(expanded));out[v['bytes']]=v
 # Keep the fastest sequence of each real byte length, plus all one-instruction forms.
 best={}
 for r in out.values():
  key=(r['length'],r['instructions']==1)
  if key not in best or(r['nominal_386_clocks'],r['instructions'],r['bytes'])<(best[key]['nominal_386_clocks'],best[key]['instructions'],best[key]['bytes']):best[key]=r
 return sorted(best.values(),key=lambda r:(r['instructions']!=1,r['nominal_386_clocks'],r['length']))
