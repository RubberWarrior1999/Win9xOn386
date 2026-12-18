"""Documented 386 encodings only. No redundant prefixes are emitted here."""
def default_segment(i):
 if i.prefix[1]:return i.prefix[1]
 for o in i.operands:
  if o.type==3:
   return 'ss'if i.reg_name(o.mem.base)in ['bp','ebp','esp']else'ds'
 return None
def encodings(raw,md):
 old=next(md.disasm(raw,0),None)
 if old is None or old.size!=len(raw):return []
 out={raw:'original'}
 def operand_signature(i):
  result=[]
  width=i.operands[0].size*8 if i.operands else 32
  for o in i.operands:
   if o.type==1:result.append(('reg',o.reg,o.size))
   elif o.type==2:result.append(('imm',o.imm&((1<<width)-1)))
   elif o.type==3:result.append(('mem',o.mem.segment,o.mem.base,o.mem.index,o.mem.scale if o.mem.index else 1,o.mem.disp&((1<<(i.addr_size*8))-1),o.size))
   else:return None
  return result
 def add(new,why):
  i=next(md.disasm(new,0),None)
  if not i or i.size!=len(new)or i.mnemonic!=old.mnemonic or default_segment(i)!=default_segment(old):return
  a,b=operand_signature(i),operand_signature(old)
  if a==b or i.mnemonic=='xchg'and a==list(reversed(b)):out[new]=why
 off=old.modrm_offset
 if off:
  m=raw[off];mod=m>>6;rm=m&7;addr=16 if old.addr_size==2 else 32;has_sib=addr==32 and rm==4 and mod!=3
  sib=raw[off+1]if has_sib else None
  no_base=mod==0 and((addr==32 and rm==5)or(addr==16 and rm==6)or(has_sib and sib&7==5))
  if mod!=3 and not no_base:
   start=off+1+(1 if has_sib else 0);oldsz=old.disp_size;value=old.disp
   for newmod,newsz in [(0,0),(1,1),(2,2 if addr==16 else 4)]:
    base=(sib&7)if has_sib else rm
    if newmod==0 and((addr==32 and base==5)or(addr==16 and rm==6)):continue
    if newmod==0 and value:continue
    if newsz==1 and not-128<=value<=127:continue
    disp=(value&((1<<(8*newsz))-1)).to_bytes(newsz,'little')if newsz else b''
    new=raw[:off]+bytes([(m&63)|(newmod<<6)])+raw[off+1:start]+disp+raw[start+oldsz:]
    add(new,'same based address with explicit/short/full displacement')
  if addr==32 and mod!=3:
   if not has_sib:
    # An ordinary base can be encoded as SIB with index=none; keep the same base/default segment.
    if not(mod==0 and rm==5):add(raw[:off]+bytes([(m&0xf8)|4,0x20|rm])+raw[off+1:],'SIB with unchanged base and no index')
   elif(sib>>3)&7==4:
    for scale in [0,1,2,3]:add(raw[:off+1]+bytes([(sib&63)|(scale<<6)])+raw[off+2:],'SIB index=none; ignored scale field')
    base=sib&7
    if base!=4:add(raw[:off]+bytes([(m&0xf8)|base])+raw[off+2:],'remove unnecessary index-none SIB')
  # Direction bit alternatives have the same operands only for register/register forms.
  pairs={0x01:0x03,0x03:0x01,0x09:0x0b,0x0b:0x09,0x21:0x23,0x23:0x21,0x29:0x2b,0x2b:0x29,0x31:0x33,0x33:0x31,0x39:0x3b,0x3b:0x39,0x89:0x8b,0x8b:0x89,0x00:0x02,0x02:0x00,0x08:0x0a,0x0a:0x08,0x20:0x22,0x22:0x20,0x28:0x2a,0x2a:0x28,0x30:0x32,0x32:0x30,0x88:0x8a,0x8a:0x88}
  if mod==3 and raw[off-1]in pairs:
   new=raw[:off-1]+bytes([pairs[raw[off-1]],0xc0|((m&7)<<3)|((m>>3)&7)])+raw[off+1:];add(new,'register/register direction opcode')
  # 83 sign-extends imm8. Expand only to exactly the same full-width immediate.
  if raw[off-1]in [0x81,0x83]and old.imm_size:
   value=old.operands[-1].imm;bits=old.operands[0].size*8;nbytes=bits//8;pos=old.imm_offset
   full=value&((1<<bits)-1);signed=full-(1<<bits)if full&(1<<(bits-1))else full
   if -128<=signed<=127:add(raw[:off-1]+b'\x83'+raw[off:pos]+bytes([signed&255]),'sign-extended immediate byte')
   add(raw[:off-1]+b'\x81'+raw[off:pos]+full.to_bytes(nbytes,'little'),'full-width immediate')
   if mod==3 and rm==0:
    selector=(m>>3)&7;opcode={0:0x05,1:0x0d,2:0x15,3:0x1d,4:0x25,5:0x2d,6:0x35,7:0x3d}[selector]
    add(raw[:off-1]+bytes([opcode])+full.to_bytes(nbytes,'little'),'accumulator immediate opcode')
  if mod==3 and raw[off-1]==0xff and(m>>3)&7 in [0,1]:
   opcode=(0x40 if(m>>3)&7==0 else 0x48)+rm;add(raw[:off-1]+bytes([opcode]),'compact INC/DEC register opcode')
 # Compact INC/DEC and XCHG EAX forms can also expand into ModR/M encodings.
 opcode_at=sum(x!=0 for x in old.prefix);opcode=raw[opcode_at]
 if opcode in range(0x40,0x50):
  reg=opcode&7;sub=0 if opcode<0x48 else 1;add(raw[:opcode_at]+bytes([0xff,0xc0|(sub<<3)|reg]),'INC/DEC ModR/M register opcode')
 if opcode in range(0x91,0x98):
  reg=opcode&7;add(raw[:opcode_at]+bytes([0x87,0xc0|reg]),'XCHG accumulator ModR/M opcode')
 return [{'bytes':b.hex(),'length':len(b),'instruction':next(md.disasm(b,0)).mnemonic+' '+next(md.disasm(b,0)).op_str,'basis':why,'default_segment':default_segment(old),'redundant_prefixes_added':0,'timing':'Nominal instruction execution timing unchanged for the same operation; fetch/decode cost must be measured. Relocation fields must be remapped if moved.'}for b,why in out.items()]
