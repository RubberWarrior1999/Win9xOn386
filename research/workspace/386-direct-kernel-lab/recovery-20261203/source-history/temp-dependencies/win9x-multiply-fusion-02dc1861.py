from pathlib import Path
import json,sys,types,collections
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/multiply';D=O/'fusion-v2';D.mkdir(exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import capstone,keystone
eq=types.ModuleType('eq');exec((T/'win9x-equivalent-encodings.py').read_text(),eq.__dict__)
parents={'ax':'eax','bx':'ebx','cx':'ecx','dx':'edx','sp':'esp','bp':'ebp','si':'esi','di':'edi'};reports=[]
for file in O.glob('*.json'):
 if len(file.stem)!=64:continue
 r=json.loads(file.read_text());plans=[]
 for site in r['sites']:
  if'following_sum'not in site or site.get('constant')is None or site['constant_source']!='immediate'or site['memory_operand']or site['double_width']:continue
  mode=site['mode'];width=site['operand_bits'];k=site['constant'];dst=site['destination'];src=site['variable_register'];sumsite=site['following_sum'];old=bytes.fromhex(site['bytes']+sumsite['bytes'])
  if width not in [16,32]or not dst or not src:continue
  md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16 if mode==16 else capstone.CS_MODE_32);md.detail=True;ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16 if mode==16 else keystone.KS_MODE_32);add=next(md.disasm(bytes.fromhex(sumsite['bytes']),0));sp=parents.get(src,src);terms=None
  if add.mnemonic in ['inc','dec']and k in [1,2,3,5,9]:
   disp=1 if add.mnemonic=='inc'else-1;terms=sp+('+'+sp+'*'+str({2:1,3:2,5:4,9:8}[k])if k!=1 else'')+('+'if disp>=0 else'')+str(disp)
  elif add.mnemonic=='add'and len(add.operands)==2:
   operand=add.operands[1]
   if operand.type==capstone.x86.X86_OP_IMM and k in [1,2,3,5,9]:
    disp=operand.imm;terms=sp+('+'+sp+'*'+str({2:1,3:2,5:4,9:8}[k])if k!=1 else'')+('+'if disp>=0 else'')+str(disp)
   elif operand.type==capstone.x86.X86_OP_REG and k in [1,2,4,8] and add.reg_name(operand.reg)!=dst:terms=parents.get(add.reg_name(operand.reg),add.reg_name(operand.reg))+'+'+sp+'*'+str(k)
  q={'block':site['block'],'address':site['address'],'instructions':site['instruction']+'; '+sumsite['instruction'],'bytes':old.hex(),'width':width,'mode':mode,'constant':k,'candidate_encodings':[],'shared_entry_known':sumsite['known_shared_entry']}
  if terms and sp=='esp':terms=None
  if terms:
   try:
    assembler32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
    core=bytes(assembler32.asm('lea '+dst+',['+terms+']')[0]);core=core[1:]if core.startswith(b'\x66')else core
    raw=(b'\x66'if width!=mode else b'')+(b'\x67'if mode==16 else b'')+core
    ins=next(md.disasm(raw,0));m=ins.operands[1].mem
    if ins.reg_name(m.index)=='esp':raise ValueError('ESP cannot be a SIB index')
    q['candidate_encodings']=eq.encodings(raw,md)
   except Exception as exc:q['generation_rejection']=str(exc)
  else:q['generation_rejection']='No one-LEA representation preserving the original memory behavior and every source register'
  fitting=[x for x in q['candidate_encodings']if x['length']<=len(old)];q['same_size_encodings']=[x for x in fitting if x['length']==len(old)]
  q['decision']='Rejected: sum has a known incoming entry'if q['shared_entry_known']else'Candidate only: requires all post-sum observable flags dead, no loader-fixup conflicts, and complete proof of every interior entry before compaction or fusion'
  q['potential_bytes_recovered']=max([len(old)-x['length']for x in fitting]or[0]);plans.append(q)
 if plans:
  out={'sha256':r['sha256'],'aliases':r.get('aliases',[]),'source':r['source'],'sites':plans};(D/file.name).write_text(json.dumps(out,indent=2));reports.append(out)
summary={'modules':len(reports),'multiply_plus_sum_windows':sum(len(r['sites'])for r in reports),'windows_with_exact_size_LEA':sum(bool(s['same_size_encodings'])for r in reports for s in r['sites']),'automatically_integrated':0,'reason':'A decoded adjacent sum is not proof that the sum has no other entry or that its flags are dead. USE16 encodings corrected; destination-as-addend and ESP index cases excluded.'};(O/'fusion-summary-v2.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
