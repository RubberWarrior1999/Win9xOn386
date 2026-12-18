from lab import *
import types,collections
ns={'__name__':'generator_only','__file__':__file__};text=(O/'source/sign_hybrid_scan.py').read_text(encoding='utf-8');exec(compile(text[:text.index('reader=types.')],'generator-without-scan','exec'),ns)
generate,parts=ns['generate'],ns['parts'];MD=ns['MD'];C=ns['capstone'].x86
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());chosen={}
for name in['msvcrt.dll','gdi32.dll','ddraw.dll','glu32.dll','opengl32.dll']:
 for system in['98fe','98se','me']:
  pool=[r for r in rows if r.get('system')==system and r['name'].lower()==name and r['format']=='PE']
  if pool:
   r=min(pool,key=lambda r:(not Path(r.get('source_cab','')).name.upper().startswith(('WIN','BASE','PRECOPY')),len(r['path'])));chosen[r['sha256']]=r
proved=[];rejected=[];modules=[];budget=350
for sha0,r in chosen.items():
 raw=Path(r['path']).read_bytes();assert sha(r['path'])==sha0;strong=S.L.pe_boundaries(r,raw);p=ns['pefile'].PE(data=raw);image=p.get_memory_mapped_image();covered={a for block in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type for a in range(e.rva,e.rva+(4 if e.type==3 else 2))};d=json.loads((P/'r6/multiply'/(sha0+'.json')).read_text());count=0
 for site in d['sites']:
  at=site['address'];i=next(MD[32].disasm(bytes.fromhex(site['bytes']),at),None)
  if at not in strong or not i or i.mnemonic!='imul'or len(i.operands)!=3 or i.operands[2].type!=C.X86_OP_IMM or any(o.type==C.X86_OP_MEM for o in i.operands):continue
  suffix=[]
  for nxt in MD[32].disasm(image[at+i.size:at+i.size+40],at+i.size):
   if nxt.address not in strong or nxt.mnemonic not in S.SUPPORTED or any(o.type==C.X86_OP_MEM for o in nxt.operands)and nxt.mnemonic!='lea':break
   suffix.append(bytes(nxt.bytes))
   if len(suffix)==3:break
  old=bytes(i.bytes)+b''.join(suffix)
  if any(a in covered for a in range(at,at+len(old))):continue
  count+=1;src=i.reg_name(i.operands[1].reg);dst=i.reg_name(i.operands[0].reg);k=i.operands[2].imm
  proposals=generate(k,src,dst,i.operands[0].size*8,32)
  # Preserve a compact and a second hybrid schedule per site before broadening.
  proposals=[x for x in proposals if x['family']=='hybrid'][:4]+[x for x in proposals if x['family']=='arithmetic'][:2]
  for q in proposals:
   new=bytes.fromhex(q['raw'])+b''.join(suffix)
   if old==new:continue
   proof=S.compare(parts(old,32),parts(new,32),32,timeout_ms=1000);row={**q,'source':r['path'],'source_sha256':sha0,'aliases':[{'system':r['system'],'name':r['name']}],'RVA':at,'mode':32,'constant':k,'original':old.hex(),'alternative':new.hex(),'proof':proof,'integration_approved':False,'entries':'PE EP/export/direct-flow evidence only; indirect closure remains open'};(proved if proof['equivalence']=='unsat'else rejected).append(row);budget-=1
   if budget<=0:break
  if budget<=0:break
 modules.append({'name':r['name'],'system':r['system'],'sha256':sha0,'rooted_instruction_boundaries':len(strong),'eligible_windows_seen':count});print('PE hybrid',r['name'],r['system'],count,'local UNSAT',len(proved),flush=True)
 if budget<=0:break
save('PE-hybrid-search.json',{'modules':modules,'proved_local':proved,'rejected_or_unknown':rejected,'proofs_used':350-budget,'proof_budget':350,'all_sources_unchanged':True,'scope':'Incremental PE32 EP/export/direct-flow candidates in main-media graphics/runtime libraries. Bounded local proofs, no deployed binaries or CPU performance assumptions.'})
