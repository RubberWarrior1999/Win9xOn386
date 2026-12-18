"""LEA -> register/immediate MOV family, canonical encodings only."""
import lea67_audit as A
from pathlib import Path
import json,sys,collections,types,hashlib,time,functools
z3=A.z3;C=A.C;O=A.O.parent/'lea-mov';O.mkdir(exist_ok=True)

def unconditional_shape(raw,mode):
 pre,n=A.prefixes(raw)
 if len(raw)<n+2 or raw[n]!=0x8d:return False
 m=raw[n+1];mod=m>>6;rm=m&7;addr=(48-mode)if 0x67 in pre else mode
 if mod==3:return False
 if addr==16:
  if mod==0:return rm in [4,5,6,7]
  return rm in [4,5,6,7]and not any(raw[n+2:])
 if rm!=4:
  if mod==0:return True
  return not any(raw[n+2:])
 sib=raw[n+2];index=(sib>>3)&7;base=sib&7
 if index!=4 and not(mod==0 and base==5 and sib>>6==0):return False
 if mod==0 and base==5 and index==4:return True
 return not any(raw[n+3:])

@functools.lru_cache(maxsize=60000)
def alternative_templates(raw,mode,constant=None):
 if constant is None and not unconditional_shape(raw,mode):return []
 i=next(A.MDS[mode].disasm(raw,0),None)
 if not i or i.mnemonic!='lea'or i.size!=len(raw):return []
 pre,_=A.prefixes(raw)
 if any(pre.count(p)>1 for p in pre)or any(p in pre for p in [0xf0,0xf2,0xf3]):return []
 width=i.operands[0].size*8;rn=i.reg_name(i.operands[0].reg);dst=A.REG.index('e'+rn if len(rn)==2 else rn);p=b'\x66'if width!=mode else b'';sig=A.signature(i)
 if sig is None:return []
 terms,d=sig;out=[]
 def add(code,family):
  j=next(A.MDS[mode].disasm(code,0),None)
  if j and j.size==len(code):out.append({'bytes':code.hex(),'instruction':j.mnemonic+' '+j.op_str,'size':len(code),'same_size':len(code)==len(raw),'family':family,'added_NOPs':0,'added_redundant_prefixes':0,'memory_reads':0,'old_displacement_field':[i.disp_offset,i.disp_size],'new_immediate_field':[j.imm_offset,j.imm_size]})
 if not terms or constant is not None:
  k=(d&((1<<(i.addr_size*8))-1))if constant is None else constant;k&=(1<<width)-1;imm=k.to_bytes(width//8,'little');family='absolute'if not terms else'context-constant'
  add(p+bytes([0xb8+dst])+imm,family+'-compact-immediate');add(p+bytes([0xc7,0xc0|dst])+imm,family+'-ModR/M-immediate')
 if len(terms)==1 and d==0:
  src=terms[0]
  if width==32 and i.addr_size==2:add(p+bytes([0x0f,0xb7,0xc0|(dst<<3)|src]),'zero-extended-16bit-offset-MOVZX')
  else:
   add(p+bytes([0x8b,0xc0|(dst<<3)|src]),'single-register-MOV-load-direction');add(p+bytes([0x89,0xc0|(src<<3)|dst]),'single-register-MOV-store-direction')
 return out

def alternatives(raw,mode,constant=None):
 # Per-site relocation/proof fields must not mutate a cached encoding template.
 return [dict(v)for v in alternative_templates(raw,mode,constant)]

@functools.lru_cache(maxsize=100000)
def prove(raw,new,mode,assumptions=None):
 a=next(A.MDS[mode].disasm(raw,0));b=next(A.MDS[mode].disasm(new,0));state=[z3.BitVec(r,32)for r in A.REG];width=a.operands[0].size*8;dest=a.reg_name(a.operands[0].reg);idx=A.REG.index('e'+dest if len(dest)==2 else dest)
 x=A.expr(a,state);x=z3.Extract(15,0,x)if width==16 else z3.ZeroExt(16,x)if x.size()==16 else x
 op=b.operands[1]
 if op.type==C.X86_OP_IMM:y=z3.BitVecVal(op.imm,width)
 else:
  name=b.reg_name(op.reg);parent='e'+name if len(name)==2 else name;y=state[A.REG.index(parent)]
  if op.size==2:y=z3.Extract(15,0,y)
  if b.mnemonic=='movzx':y=z3.ZeroExt(width-y.size(),y)
  elif width==16 and y.size()==32:y=z3.Extract(15,0,y)
 if width==16:x=z3.Concat(z3.Extract(31,16,state[idx]),x);y=z3.Concat(z3.Extract(31,16,state[idx]),y)
 s=z3.Solver();s.add(*(assumptions or[]),x!=y);status=str(s.check());r={'status':status,'all_full_GPRs':'destination equivalence; other registers unchanged','EFLAGS':'unchanged','operand_memory_accesses':0,'same_instruction_length':len(raw)==len(new)}
 if status=='sat':r['counterexample']={n:hex(s.model().eval(v,model_completion=True).as_long())for n,v in zip(A.REG,state)}
 return r

def catalogue():
 rows=[]
 for mode in [16,32]:
  for width in [16,32]:
   p=b'\x66'if width!=mode else b''
   for addr in [16,32]:
    ap=b'\x67'if addr!=mode else b''
    for dst in range(8):
     for d in [0,1,0x7fff,0x8000,0xffff,0x12345678,0xffffffff]:
      raw=p+ap+bytes([0x8d,(dst<<3)|(6 if addr==16 else 5)])+(d&((1<<addr)-1)).to_bytes(addr//8,'little')
      for alt in alternatives(raw,mode):
       pr=prove(raw,bytes.fromhex(alt['bytes']),mode);assert pr['status']=='unsat';rows.append({'mode':mode,'old':raw.hex(),**alt,'proof':pr})
     for src in range(8):
      # All addressable 16bit single registers, plus native32 SIB/no-index/disp0.
      terms=[src]
      for body,basis in (A.encode16(dst,terms,0)if addr==16 else A.encode32(dst,terms,0)):
       raw=p+ap+body
       for alt in alternatives(raw,mode):
        pr=prove(raw,bytes.fromhex(alt['bytes']),mode);assert pr['status']=='unsat';rows.append({'mode':mode,'old':raw.hex(),**alt,'proof':pr})
 (O/'formal-catalogue.json').write_text(json.dumps({'z3_version':z3.get_version_string(),'proof_instances':len(rows),'same_size_instances':sum(r['same_size']for r in rows),'rows':rows,'scope':'Unconditional absolute/single-register/no-index/explicit-zero forms in USE16 and USE32. No memory MOV, no NOP or redundant prefix. Context-dependent constants require independent all-entry proof.'},indent=2));print('LEA-MOV universal encoding proofs',len(rows),flush=True)

def scan():
 reader=types.ModuleType('reader');exec((A.P/'r6/source/win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],reader.__dict__);dest=O/'modules';dest.mkdir(exist_ok=True);counts=collections.Counter();start=time.monotonic()
 for num,(sha,aliases) in enumerate(reader.groups.items(),1):
  output=dest/(sha+'.json')
  if output.exists():
   try:counts.update(json.loads(output.read_text())['counts']);continue
   except json.JSONDecodeError:output.rename(output.with_suffix('.interrupted-json'))
  row=aliases[0];data=Path(row['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==sha;sites=[];local=collections.Counter()
  try:
   for block in reader.blocks(row,data):
    buf=block['buffer'];base=block['base'];mode=block['mode'];cursor=0
    # Decode only declared executable blocks; inline VxD services are consumed.
    while cursor<len(buf):
     restart=False
     for a,n,m,op in reader.mds[mode].disasm_lite(buf[cursor:],base+cursor):
      offset=a-base;cursor=offset+n
      if row['format']in['LE','W3']and buf[offset:offset+2]==b'\xcd\x20':cursor=offset+6;restart=True;break
      if m!='lea':continue
      local['decoded_LEA']+=1;raw=buf[offset:offset+n];alts=alternatives(raw,mode)
      if not alts:local['nontrivial-context-required']+=1;continue
      overlap=any(x in block['covered']for x in range(a,a+n));strong=block['strong']is not None and a in block['strong']
      for alt in alts:
       alt['proof']=prove(raw,bytes.fromhex(alt['bytes']),mode);assert alt['proof']['status']=='unsat'
       samefield=alt['old_displacement_field']==alt['new_immediate_field']
       alt['relocation_gate']='same field width and offset; actual relocation type/target still needs review'if overlap and samefield else'relocation remapping required; not approved'if overlap else'no known relocation overlaps'
      local['candidate_sites']+=1;local['strong_candidate_sites']+=int(strong);local['same_size_sites']+=int(any(x['same_size']for x in alts));local['relocation_overlap_sites']+=int(overlap)
      sites.append({'block':block['label'],'object':block.get('object'),'address':a,'mode':mode,'original':raw.hex(),'instruction':m+' '+op,'strong_boundary':strong,'relocation_overlap':overlap,'alternatives':alts,'integration_approved':False,'gate':'Boundary/indirect entry/relocation/strict exceptions and per-CPU profitability remain separate.'})
     if not restart:break
   result={'sha256':sha,'aliases':aliases,'counts':dict(local),'sites':sites}
  except Exception as e:result={'sha256':sha,'aliases':aliases,'counts':dict(local),'sites':sites,'error':repr(e)};local['errors']+=1;result['counts']=dict(local)
  temporary=output.with_suffix('.pending-json');temporary.write_text(json.dumps(result,indent=2));temporary.replace(output);counts.update(local)
  if num%100==0:print('LEA-MOV modules',num,'/',len(reader.groups),'candidates',counts['candidate_sites'],'seconds',round(time.monotonic()-start),flush=True)
 summary={'modules':len(reader.groups),'counts':dict(counts),'applied':0,'active_ISO_changes':0,'scope':'Uncompressed executable PE/NE/LE/W3 blocks and unconditional families. Context-only/correlated expressions counted separately, never inferred safe from linear adjacency.'};(O/'inventory-summary.json').write_text(json.dumps(summary,indent=2));print(summary,flush=True)

if __name__=='__main__':
 if len(sys.argv)==1:catalogue()
 else:scan()
