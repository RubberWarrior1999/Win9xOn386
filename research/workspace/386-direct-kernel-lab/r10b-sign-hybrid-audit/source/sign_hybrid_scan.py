from lab import *
import collections,pickle,math,functools,types,time
sys.path.insert(0,str(P.parent/'nt4-386-audit/tools/python'));import keystone,capstone,pefile
KS={m:keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16 if m==16 else keystone.KS_MODE_32)for m in[16,32]}
MD={m:capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16 if m==16 else capstone.CS_MODE_32)for m in[16,32]}
for x in MD.values():x.detail=True
def asm(text,mode):return bytes(KS[mode].asm(text)[0])
def parts(raw,mode):return[bytes(i.bytes)for i in MD[mode].disasm(raw,0)]
def signed(k,w):return((k+(1<<(w-1)))%(1<<w))-(1<<(w-1))
def parent(r):return S.Q.aliases[r][0]
def emit_seed(a,src,dst,mode):return asm(f'mov {dst},{a}'if a==0 else f'mov {dst},{src}'if a==1 else f'imul {dst},{src},{a}',mode)
@functools.lru_cache(maxsize=8192)
def generate(k,src,dst,width,mode):
 if src in['sp','esp']or dst in['sp','esp']:return []
 modulus=1<<width;found={};scales={1:[]}
 for b in[2,3,4,5,8,9,16,32,64,128,256]:scales[b]=[b]
 for a in[3,5,9]:
  for b in[3,5,9]:scales.setdefault(a*b,[a,b])
 for b,plan in scales.items():
  for c in[-2,-1,0,1,2,4,8]:
   if c and src==dst:continue
   g=math.gcd(b,modulus);res=(k-c)%modulus
   if res%g:continue
   reduced=modulus//g;q=(res//g)*pow(b//g,-1,reduced)%reduced if reduced>1 else 0
   seeds={signed(q+t*reduced,width)for t in(range(g)if g<=8 else[0,g-1])}
   seeds.update(t for t in range(-128,128)if(b*t+c)%modulus==k%modulus)
   for a in sorted(seeds,key=lambda x:(not -128<=x<=127,abs(x)))[:4]:
    try:
     raw=emit_seed(a,src,dst,mode);d=parent(dst);r=parent(src);tail=[]
     if len(plan)==1 and c==1 and b in[2,4,8]:tail=[f'lea {dst},[{r}+{d}*{b}]']
     elif b==1 and c in[2,4,8]:tail=[f'lea {dst},[{d}+{r}*{c}]']
     else:
      for scale in plan:
       tail +=[f'add {dst},{dst}']if scale==2 else[f'lea {dst},[{d}+{d}*{scale-1}]']if scale in[3,5,9]else[f'shl {dst},{scale.bit_length()-1}']
      if c in[-1,1]:tail +=[f'{"add"if c==1 else"sub"} {dst},{src}']
      elif c in[2,4,8]:tail +=[f'lea {dst},[{d}+{r}*{c}]']
      elif c:continue
     if tail:raw+=asm(';'.join(tail),mode)
     if len(raw)>30:continue
     family='native'if not tail else'hybrid'if a not in[0,1]else'arithmetic'
     found.setdefault(raw,{'raw':raw.hex(),'family':family,'decomposition':{'a':a,'b':b,'c':c,'modulus':modulus,'k':signed(k,width)},'prefix66':sum(0x66 in i.prefix for i in MD[mode].disasm(raw,0)),'prefix67':sum(0x67 in i.prefix for i in MD[mode].disasm(raw,0))})
    except(keystone.KsError,ValueError,KeyError):continue
 out=[]
 for family in['native','hybrid','arithmetic']:
  out+=sorted([r for r in found.values()if r['family']==family],key=lambda r:(len(bytes.fromhex(r['raw'])),abs(r['decomposition']['a'])))[:8]
 return out
reader=types.ModuleType('readonly_reader');source=(P/'r6/source/win9x-multiply-inventory.py').read_text(encoding='utf-8').split('started=time.monotonic();reports=[]')[0];source=source.replace('O.mkdir(parents=True,exist_ok=True)','None');exec(compile(source,'read-only-binary-adapter','exec'),reader.__dict__)
counts=collections.Counter();discoveries=[];hybrid_windows=[];fixup_rejections=[];diagnostic=[];constant_counts=collections.Counter();source_evidence=[]
priority={'dibeng.dll','vga.drv','gdi.exe','gdi32.dll','ddraw.dll','msvcrt.dll','glu32.dll','opengl32.dll'}
files=sorted((P/'r6/multiply').glob('*.json'))
for index,path in enumerate(files):
 if len(path.stem)!=64:continue
 d=json.loads(path.read_text());counts['modules']+=1;sites=d.get('sites',[]);counts['multiply_sites']+=len(sites)
 if not sites:continue
 aliases=d['aliases'];names={a['name'].lower()for a in aliases};sha0=d['sha256'];src=Path(d['source']);raw=src.read_bytes();assert sha(src)==sha0
 row=next((r for r in reader.rows if r['sha256']==sha0),None)
 if row is None:continue
 blockmap={(b.get('object'),b['label']):b for b in reader.blocks(row,raw)}
 for site in sites:
  if site.get('constant')is not None:constant_counts[site['constant']]+=1
  block=blockmap.get((site.get('object'),site['block']))
  if not block:continue
  mode=site['mode'];at=site['address'];buf=block['buffer'];base=block['base'];ins=next(MD[mode].disasm(bytes.fromhex(site['bytes']),at),None)
  if not ins:continue
  prior=site.get('prior',[]);dependencies=prior+[dict(address=at,bytes=site['bytes'])]
  affected=[p for p in dependencies if any(i in block['covered']for i in range(p['address'],p['address']+len(bytes.fromhex(p['bytes']))))]
  if affected:
   if site.get('constant')is not None or any(p.get('instruction','').startswith('mov ')for p in affected):fixup_rejections.append({'source':str(src),'sha256':sha0,'block':site['block'],'offset':at,'multiply':site['instruction'],'raw_constant':site.get('constant'),'affected_dependencies':affected,'disposition':'VETO_RAW_CONSTANT_FIXUP_DEPENDENCY; provider binding/addends must be certified before propagation'})
  nearby=buf[max(0,at-base-80):at-base+80]
  purpose_probe=(b'\x0f\xa2'in nearby or b'\x0f\x32'in nearby or b'\x0f\x30'in nearby or (b'\x9c'in nearby and b'\x9d'in nearby and b'\x00\x00\x20\x00'in nearby))
  if purpose_probe:diagnostic.append({'source':str(src),'sha256':sha0,'block':site['block'],'offset':at,'reason':'Nearby CPUID/MSR or EFLAGS.ID probe; purpose review veto independent of endpoint arithmetic proof.'})
  if ins.mnemonic!='imul'or len(ins.operands)!=3 or ins.operands[2].type!=capstone.x86.X86_OP_IMM or site.get('memory_operand'):continue
  counts['register_immediate_IMUL']+=1;dst=ins.reg_name(ins.operands[0].reg);src_reg=ins.reg_name(ins.operands[1].reg);k=ins.operands[2].imm;width=ins.operands[0].size*8
  following=[];pc=at+ins.size
  for nxt in MD[mode].disasm(buf[pc-base:pc-base+28],pc):
   if nxt.mnemonic not in S.SUPPORTED or any(o.type==capstone.x86.X86_OP_MEM for o in nxt.operands)and nxt.mnemonic!='lea':break
   following.append(nxt)
   if len(following)==3:break
  suffix=b''.join(bytes(i.bytes)for i in following[:2]);proof_candidates=[]
  if prior and prior[-1]['address']+len(bytes.fromhex(prior[-1]['bytes']))==at:
   prev=next(MD[mode].disasm(bytes.fromhex(prior[-1]['bytes']),prior[-1]['address']),None)
   if prev and prev.mnemonic=='neg'and prev.op_str==src_reg:
    proof_candidates.append(('NEG-before-IMUL',prior[-1]['address'],bytes(prev.bytes)+bytes(ins.bytes)+suffix,asm(f'imul {dst},{src_reg},{signed(-k,width)}',mode)+suffix))
  if following and following[0].mnemonic=='neg'and following[0].op_str==dst:
   tail=b''.join(bytes(i.bytes)for i in following[1:]);proof_candidates.append(('NEG-after-IMUL',at,bytes(ins.bytes)+bytes(following[0].bytes)+tail,asm(f'imul {dst},{src_reg},{signed(-k,width)}',mode)+tail))
  if following and following[0].mnemonic=='imul':
   n=following[0];o=n.operands
   if len(o)==3 and o[2].type==capstone.x86.X86_OP_IMM and o[0].size*8==width and n.reg_name(o[1].reg)==dst:
    tail=b''.join(bytes(i.bytes)for i in following[1:]);proof_candidates.append(('consecutive-IMUL',at,bytes(ins.bytes)+bytes(n.bytes)+tail,asm(f'imul {n.reg_name(o[0].reg)},{src_reg},{signed(k*o[2].imm,width)}',mode)+tail))
  for family,start,old,new in proof_candidates:
   discoveries.append({'family':family,'source':str(src),'source_sha256':sha0,'aliases':aliases,'mode':mode,'block':site['block'],'object':site.get('object'),'offset':start,'original':old.hex(),'alternative':new.hex(),'fixup_dependency_veto':bool(affected),'diagnostic_veto':purpose_probe,'rooted_boundary':block['strong']is not None and start in block['strong'],'integration_approved':False})
  if names&priority and block['strong']is not None and at in block['strong']and not affected and not purpose_probe:
   hybrid_windows.append({'source':str(src),'sha256':sha0,'aliases':aliases,'mode':mode,'width':width,'block':site['block'],'object':site.get('object'),'offset':at,'original':(bytes(ins.bytes)+suffix).hex(),'constant':k,'src':src_reg,'dst':dst,'suffix':suffix.hex()})
 if index%200==0:print('Scanned multiply reports',index,'sign windows',len(discoveries),flush=True)
save('discovery.json',{'counts':dict(counts),'sign_windows':discoveries,'hybrid_windows':hybrid_windows,'fixup_dependency_rejections':fixup_rejections,'diagnostic_vetoes':diagnostic,'constants_actually_found':dict(constant_counts),'all_sources_read_only':True,'scope':'All preserved R6 multiply-report modules/sites inventoried. Reachability labels are evidence, not complete indirect closure. Hybrid proof search below is bounded, not exhaustive.'})
proved=[];rejected=[];budget=400
windows=sorted(discoveries,key=lambda r:(not any(a['name'].lower()=='dibeng.dll'for a in r['aliases']),not r['rooted_boundary']))
for r in windows:
 if r['fixup_dependency_veto']or r['diagnostic_veto']or not r['rooted_boundary']:continue
 proof=S.compare(parts(bytes.fromhex(r['original']),r['mode']),parts(bytes.fromhex(r['alternative']),r['mode']),r['mode'],timeout_ms=1000);(proved if proof['equivalence']=='unsat'else rejected).append({**r,'proof':proof});budget-=1
 if budget<=0:break
hybrid_seen=set()
for r in sorted(hybrid_windows,key=lambda r:(not any(a['name'].lower()=='dibeng.dll'for a in r['aliases']),len(bytes.fromhex(r['original'])))):
 key=(r['mode'],r['original'])
 if key in hybrid_seen:continue
 hybrid_seen.add(key)
 for p in generate(r['constant'],r['src'],r['dst'],r['width'],r['mode']):
  new=bytes.fromhex(p['raw']+r['suffix']);old=bytes.fromhex(r['original'])
  if new==old:continue
  proof=S.compare(parts(old,r['mode']),parts(new,r['mode']),r['mode'],timeout_ms=1000)
  item={**r,**p,'family':'coefficient-'+p['family'],'alternative':new.hex(),'proof':proof,'integration_approved':False};(proved if proof['equivalence']=='unsat'else rejected).append(item);budget-=1
  if budget<=0:break
 if budget<=0:break
save('arithmetic-search.json',{'proved_local':proved,'rejected_or_unknown':rejected,'proof_budget':400,'proofs_used':400-budget,'distinct_hybrid_windows_attempted':len(hybrid_seen),'generator':'Bounded modular inverse k=a*b+c, signed-imm8 seeds, native/hybrid/arithmetic families, real USE16 66/67 prefixes. No scratch register assumptions, no MUL double-width rewrite.','no_heuristic_CPU_estimate_promoted':True,'all_indirect_entries_closed':False});print('Arithmetic search done',len(proved),'UNSAT,',len(rejected),'SAT/unknown',flush=True)
