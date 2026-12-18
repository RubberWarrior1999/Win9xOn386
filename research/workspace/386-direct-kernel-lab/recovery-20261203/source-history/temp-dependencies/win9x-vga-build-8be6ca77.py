from pathlib import Path
import json,pickle,struct,sys,collections,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r5/vga-review'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone
C=capstone.x86
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());reports=[];build=[]
defined_AF={'add','adc','sub','sbb','cmp','inc','dec','neg','sahf','popf','popfd'}
AF_reads={'lahf','pushf','pushfd','aaa','aas','daa','das','int','int3','into'}
for row in rows:
 if row['name'].lower()!='vga.drv':continue
 f=Path(row['path']);b=f.read_bytes();h=int.from_bytes(b[60:64],'little');shift=int.from_bytes(b[h+0x32:h+0x34],'little');t=h+int.from_bytes(b[h+0x22:h+0x24],'little')
 cache=pickle.loads((O/(row['system']+'-'+row['sha256'][:16]+'.pickle')).read_bytes());seen,tiers,segments,fix=map(cache.get,['seen','tiers','segments','fix'])
 md={16:capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16),32:capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)}
 for v in md.values():v.detail=True
 widths={0:1,2:2,3:4,5:2,11:6,13:4}
 def ins(key):
  sg,a=key
  if key not in seen:return None
  return next(md[segments[sg]['mode']].disasm(segments[sg]['buffer'][a:a+15],a),None)
 def safe_AF(start):
  work=[start];visited=set();kills=[];edges=[];reasons=[]
  while work:
   key=work.pop()
   if key in visited:continue
   visited.add(key)
   if len(visited)>4096:return {'safe':False,'reason':'AF proof budget','visited':len(visited)}
   i=ins(key)
   if i is None or tiers.get(key)!='entry and internal transfer evidence':return {'safe':False,'reason':'unconfirmed successor boundary/entry','at':[key[0],hex(key[1])]}
   if i.mnemonic in AF_reads:return {'safe':False,'reason':'AF can be observed','at':[key[0],hex(key[1])],'instruction':i.mnemonic+' '+i.op_str}
   if i.mnemonic in defined_AF:
    kills.append({'segment':key[0],'offset':hex(key[1]),'instruction':i.mnemonic+' '+i.op_str});continue
   if i.group(capstone.CS_GRP_CALL)or i.group(capstone.CS_GRP_RET)or i.mnemonic in ['retf','iret','iretd','ud2','hlt']:
    return {'safe':False,'reason':'AF live into call/return or unknown transfer','at':[key[0],hex(key[1])],'instruction':i.mnemonic+' '+i.op_str}
   dest=[(key[0],i.address+i.size)]
   if i.group(capstone.CS_GRP_JUMP):
    if i.mnemonic in ['lcall','ljmp']:
     refs=[fix[key[0],a]for a in range(i.address+1,i.address+i.size)if(key[0],a)in fix and fix[key[0],a]['target']]
     jumps=[]
     for r in refs:
      if r['source_type']==2 and len(i.operands)>1 and i.operands[1].type==C.X86_OP_IMM:jumps.append((r['target'][0],i.operands[1].imm))
      elif r['source_type']in [3,11]:jumps.append(tuple(r['target']))
    elif i.operands and i.operands[0].type==C.X86_OP_IMM:jumps=[(key[0],i.operands[0].imm&((1<<segments[key[0]]['mode'])-1))]
    else:
     table=next((v for v in cache['tables']if v['segment']==key[0]and int(v['transfer_offset'],0)==key[1]),None)
     jumps=[tuple(v)for v in table['targets']]if table else[]
    if not jumps:return {'safe':False,'reason':'unresolved indirect jump','at':[key[0],hex(key[1])]}
    dest=jumps+([]if i.mnemonic in ['jmp','ljmp']else dest)
   for d in dest:edges.append([key,d]);work.append(d)
  return {'safe':True,'reason':'AF overwritten before any observation on every decoded successor; cycles without observation do not use AF','visited':len(visited),'kills':kills}
 candidates=[];patched=bytearray(b);is_main=f.parent.name.upper()!='MINI';patches=[]
 for key in sorted(seen):
  i=ins(key)
  if i is None or i.mnemonic not in ['shl','sal']or len(i.operands)!=2 or i.operands[0].type!=C.X86_OP_REG or i.operands[1].type!=C.X86_OP_IMM or i.operands[1].imm!=1:continue
  reg=i.reg_name(i.operands[0].reg);raw=bytes(i.bytes);pre=b'\x66'if raw.startswith(b'\x66')else b'';core=raw[len(pre):]
  r={'segment':key[0],'offset':hex(key[1]),'instruction':i.mnemonic+' '+i.op_str,'bytes':raw.hex(),'tier':tiers[key]}
  if len(core)!=2 or core[0]not in [0xd0,0xd1]or core[1]&0xf8!=0xe0 or reg in ['sp','esp']:
   r['decision']='Not the exact same-length register-doubling form';candidates.append(r);continue
  overlap=[a for(sg,a),fx in fix.items()if sg==key[0]and a<i.address+i.size and i.address<a+widths.get(fx['source_type'],1)]
  if overlap or(key[0],key[1]+1)in seen:r['decision']='Loader fixup/overlapping instruction entry; unchanged';candidates.append(r);continue
  if tiers[key]!='entry and internal transfer evidence':r['decision']='Runtime entry not established by strong flow; unchanged';candidates.append(r);continue
  proof=safe_AF((key[0],key[1]+i.size));r['AF_proof']=proof
  if not proof['safe']:r['decision']='AF not proved dead; unchanged';candidates.append(r);continue
  code=core[1]&7;new=pre+bytes([0 if core[0]==0xd0 else 1,0xc0|(code<<3)|code])
  ni=next(md[segments[key[0]]['mode']].disasm(new,key[1]));assert ni.mnemonic=='add'and ni.op_str==reg+', '+reg
  r['replacement']=new.hex();r['replacement_instruction']=ni.mnemonic+' '+ni.op_str
  r['decision']='Accepted same-length register-only doubling; defined CF/OF/SF/ZF/PF match and AF is overwritten before observation.'if is_main else'Equivalent candidate recorded, installer MINI left unchanged in this release.'
  candidates.append(r)
  if is_main:
   off,size,fl,alloc=struct.unpack_from('<4H',b,t+8*(key[0]-1));fo=(off<<shift)+key[1];assert b[fo:fo+len(raw)]==raw;patched[fo:fo+len(raw)]=new
   patches.append({**r,'file_offset':fo,'width':i.operands[0].size*8,'register':reg})
 rep={'system':row['system'],'file':row['name'],'variant':'runtime'if is_main else'installer-MINI','source':row['path'],'source_cab':row['source_cab'],'source_sha256':row['sha256'],'bytes':len(b),'NE_checksum':int.from_bytes(b[h+8:h+12],'little'),'strong_instruction_boundaries':sum(v=='entry and internal transfer evidence'for v in tiers.values()),'candidate_count':len(candidates),'strong_AF_safe_candidates':sum('replacement'in v for v in candidates),'sites':candidates,'changed_sites':len(patches)}
 if patches:
  # NE CRC is zero in these originals; no nonzero checksum is invalidated.
  assert rep['NE_checksum']==0
  allowed={x['file_offset']+j for x in patches for j in range(len(bytes.fromhex(x['bytes'])))}
  assert len(b)==len(patched)and all(b[k]==patched[k]or k in allowed for k in range(len(b)))
  dest=O/'patched'/row['system']/'VGA.DRV';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(patched)
  build.append({'system':row['system'],'file':'vga.drv','variant':'runtime','source':row['path'],'source_cab':Path(row['source_cab']).name,'baseline':row['path'],'baseline_sha256':row['sha256'],'output':str(dest),'output_sha256':hashlib.sha256(patched).hexdigest(),'bytes_unchanged_except_sites':True,'sites':patches})
 reports.append(rep);print(row['system'],rep['variant'],'candidates',len(candidates),'AF-safe',rep['strong_AF_safe_candidates'],'patched',len(patches),flush=True)
(O/'analysis.json').write_text(json.dumps(reports,indent=2));(O/'build.json').write_text(json.dumps(build,indent=2))
summary={'files_reviewed':len(reports),'runtime_files_patched':len(build),'runtime_sites':sum(len(x['sites'])for x in build),'installer_files_changed':0,'operation':'SHL register,1 to ADD same register,same register; same byte length and no memory/I/O access changed','flags':'Defined CF/OF/SF/ZF/PF are equal. AF differs because SHL leaves it undefined; require a CFG proof that a defined AF overwrite precedes every observation. Calls, returns, flag saves, BCD adjust and unknown flow stop the proof.','cycles':'Intel 80386 nominal register timing: SHL by 1 is 3 clocks, ADD reg,reg is 2. No real guest graphics benchmark performed.','scope':'Strong NE entry/internal control-flow only, exact instruction boundaries, no loader-fixup overlap. Whole-driver, code-generation, exception/debug observation and hardware workload behavior are not certified.'}
(O/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2),flush=True)

