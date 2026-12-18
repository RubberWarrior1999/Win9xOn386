from pathlib import Path
import json,sys
TMP=Path(r'C:\Users\user\AppData\Local\Temp')
R=Path(r'C:\Users\user\Downloads')
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')]
import keystone
KS=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
source=(TMP/'win9x-bit-cas-audit.py').read_text()
source=source.replace("O=P/'bit-cas-review'","O=P/'toggle-cas-review'")
source=source.replace('def symbolic(ins):','def base_symbolic(ins):')
extension=r'''
def synthetic(text,address):
 b,_=KS.asm(text,addr=address)
 return list(MD.disasm(bytes(b),address))

def symbolic(ins):
 # Normalize only proven register value identities. Flags are NOT normalized;
 # the result is candidate generation, never an authorization to patch code.
 normalized=[];extra=[];j=0
 def reg(i):
  return i.reg_name(i.operands[0].reg)if i.operands and i.operands[0].type==capstone.x86.X86_OP_REG else None
 while j<len(ins):
  i=ins[j];dest=reg(i);pair=ins[j+1]if j+1<len(ins)else None
  contiguous=pair is not None and i.address+i.size==pair.address
  width=i.operands[0].size*8 if dest else 0
  def one(x,mn,n):
   return x.mnemonic==mn and len(x.operands)==2 and x.operands[1].type==capstone.x86.X86_OP_IMM and x.operands[1].imm==n
  identity=False
  if contiguous and dest and reg(pair)==dest and width==32:
   identity=(i.mnemonic=='neg'and(pair.mnemonic=='dec'or one(pair,'sub',1)))or(pair.mnemonic=='neg'and(i.mnemonic=='inc'or one(i,'add',1)))
  if identity:
   normalized+=synthetic('not '+dest,i.address)
   extra.append({'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str+'; '+pair.mnemonic+' '+pair.op_str,'normalization':'NOT value identity; flags need separate proof'})
   j+=2;continue
  if contiguous and dest and width==32 and i.mnemonic=='mov'and len(i.operands)==2 and i.operands[1].type==capstone.x86.X86_OP_IMM and i.operands[1].imm&MASK==MASK and pair.mnemonic=='sub'and reg(pair)==dest and pair.operands[1].type==capstone.x86.X86_OP_REG and pair.operands[1].reg!=pair.operands[0].reg:
   src=pair.reg_name(pair.operands[1].reg)
   normalized+=synthetic('mov '+dest+','+src+';not '+dest,i.address)
   extra.append({'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str+'; '+pair.mnemonic+' '+pair.op_str,'normalization':'-1 minus old is NOT old; flags need separate proof'})
   j+=2;continue
  if dest and width==32 and i.mnemonic in ['add','sub']and len(i.operands)==2 and i.operands[1].type==capstone.x86.X86_OP_IMM and i.operands[1].imm&MASK==0x80000000:
   normalized+=synthetic('xor '+dest+',0x80000000',i.address)
   extra.append({'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str,'normalization':'modulo-32-bit top-bit toggle only; flags need separate proof'})
  else:normalized.append(i)
  if i.mnemonic=='not':extra.append({'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str,'kind':'explicit unary complement'})
  if i.mnemonic=='btc'and len(i.operands)==2 and i.operands[1].type==capstone.x86.X86_OP_REG:
   extra.append({'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str,'kind':'register bit index; range/address proof required before memory BTC'})
  j+=1
 regs,locs,stack,ops=base_symbolic(normalized)
 return regs,locs,stack,ops+extra

base_relation=relation
def relation(expected,desired):
 if expected and desired and expected[0]==desired[0]and expected[0]!='constant'and expected[1:]==(MASK,0)and desired[1]==MASK:
  f=desired[2]
  if f in [0xff,0xffff,MASK]:
   return {'operation':'LOCK NOT','operand_bits':f.bit_length(),'expected_root':expected[0],'note':'Value relation only. CAS operand width, pure retry, target identity, live values and flags must be checked.'}
 return base_relation(expected,desired)

'''
source=source.replace('inline=[];examined=0;data_skipped=0',extension+'inline=[];examined=0;data_skipped=0')
# Persist all reviewed positions too, including those with no transform match.
source=source.replace('inline=[];examined=0;data_skipped=0','inline=[];coverage=[];examined=0;data_skipped=0')
source=source.replace("if rel or ops and lp:inline.append", "coverage.append({'system':row['system'],'file':row['file'],'site':site['rva'],'relation':rel,'loop':lp,'operations':ops,'evidence':evidence})\n  if rel or ops and lp:inline.append")
source=source.replace("(O/'user-inline.json').write_text", "(O/'user-site-coverage.json').write_text(json.dumps(coverage,indent=2));(O/'user-inline.json').write_text")
source=source.replace("'single_bit_relations':sum(bool(x['relation']and x['relation']['operation'].startswith('LOCK '))for x in inline+callout+segmented)","'NOT_value_relations':sum(bool(x['relation']and x['relation']['operation']=='LOCK NOT')for x in inline+callout+segmented),'BTC_value_relations':sum(bool(x['relation']and x['relation']['operation']=='LOCK BTC')for x in inline+callout+segmented)")
exec(compile(source,str(TMP/'win9x-bit-cas-audit.py'),'exec'),globals())

# Analyzer positive and negative controls, separate from Windows sites.
controls=[]
for text,want in [
 ('mov edx,eax;not edx','LOCK NOT'),
 ('mov edx,eax;xor edx,-1','LOCK NOT'),
 ('push -1;pop ebx;mov edx,eax;xor edx,ebx','LOCK NOT'),
 ('mov edx,eax;neg edx;dec edx','LOCK NOT'),
 ('mov edx,eax;neg edx;sub edx,1','LOCK NOT'),
 ('mov edx,eax;inc edx;neg edx','LOCK NOT'),
 ('mov edx,eax;add edx,1;neg edx','LOCK NOT'),
 ('mov edx,-1;sub edx,eax','LOCK NOT'),
 ('mov edx,eax;xor edx,0x20','LOCK BTC'),
 ('mov edx,eax;btc edx,31','LOCK BTC'),
 ('mov ebx,5;mov edx,eax;btc edx,ebx','LOCK BTC'),
 ('mov edx,eax;add edx,0x80000000','LOCK BTC'),
 ('mov edx,eax;sub edx,0x80000000','LOCK BTC'),
 ('mov edx,eax;add edx,0x20',None),
 ('mov edx,eax;neg edx',None),
 ('mov edx,eax;btc edx,ebx',None),
 ('mov edx,-1;not edx',None),
]:
 ins=synthetic(text,0x1000);regs,_,_,_=symbolic(ins);r=relation(regs.get('eax'),regs.get('edx'));got=r['operation']if r else None
 assert got==want,(text,want,r)
 controls.append({'code':text,'expected':want,'observed':r,'pass':True})
(O/'analyzer-controls.json').write_text(json.dumps(controls,indent=2))
print('Analyzer controls passed:',len(controls),flush=True)
