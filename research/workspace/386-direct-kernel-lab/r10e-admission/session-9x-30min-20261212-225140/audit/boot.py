"""Supplement LE-v3 DDB-only witnesses with LE start address, class expansion and raw-match attribution.
Static may-graph only. Each mode is determined by its own executable LE object.
No assumption that branches are taken, calls return, or that indirect cells remain stable."""
from core import *
import re,os
def loc(k):return f'{k[0]}:{k[1]:04X}'
def family(m,op):
 s=m.split()[-1]
 if s in 'cmpxchg cmpxchg8b invlpg bswap xadd cpuid rdtsc rdmsr wrmsr invd wbinvd rdpmc fxsave fxrstor sysenter sysexit rsm ud2'.split():return s
 if s.startswith('cmov'):return 'cmov'
 if s=='mov' and 'cr4' in op:return 'mov_cr4'
 if re.search(r'\b(?:mm[0-7]|xmm[0-7])\b',op):return 'simd'
 return ''
def calc(le,r):
 def width(o):
  if o<1 or o>len(le.objects):return 0
  f=le.objects[o-1]['flags']
  return (32 if f&0x2000 else 16) if f&4 else 0
 def valid(o,pc):return width(o) and 0<=pc<len(le.buffers[o])
 cache={};coverage=collections.defaultdict(set);labels=collections.defaultdict(dict)
 def node(o,pc):
  k=o,pc
  if k in cache:return cache[k]
  b=le.buffers[o];w=width(o);edges=[];issue='';fix=[]
  if w==32 and b[pc:pc+2]==b'\xcd\x20' and pc+6<=len(b):
   service=struct.unpack_from('<I',b,pc+2)[0];tail=bool(service&0x8000)
   m='VxDJmp' if tail else 'VxDCall';op=hex(service&~0x8000);n=6
   if not tail:edges.append(((o,pc+6),'after inline DWORD'))
  else:
   i=next(md[w].disasm_lite(b[pc:pc+15],pc),None)
   if i is None:n=1;m='?';op='';issue='decode stop'
   else:
    _,n,m,op=i
    if m.startswith(('j','call','lcall','ljmp','loop')):
     di=next(md[w].disasm(b[pc:pc+15],pc));ops=di.operands
     fix=[le.fixups[o,a] for a in range(pc+1,pc+n) if (o,a) in le.fixups]
     t=None;how=''
     if m in ('ljmp','lcall'):
      issue='far unresolved'
     elif ops and ops[0].type==x.X86_OP_IMM:
      if fix:
       if len(fix)==1 and fix[0]['source_type']==8 and fix[0]['target'] and fix[0]['additive'] is None and fix[0]['source']==(o,pc+di.imm_offset) and di.imm_size==4:
        t=tuple(fix[0]['target']);how='rel32 fixup'
       else:issue='fixup unresolved'
      else:t=(o,ops[0].imm&((1<<w)-1));how='relative'
     else:issue='indirect unresolved'
     if t and valid(*t) and width(t[0])==w:edges.append((t,how))
     elif t:issue='transfer outside mode/object'
     if m not in ('jmp','ljmp'):edges.append(((o,pc+n),'after call?' if 'call' in m else 'next'))
    elif not m.startswith(('ret','iret','hlt','ud2','int3','rsm')):edges.append(((o,pc+n),'next'))
  data=b[pc:pc+n];s=family(m,op)
  rec={'n':n,'asm':(m+' '+op).strip(),'bytes':data.hex(),'class':s,'stop':issue,'edges':edges}
  cache[k]=rec
  for byte in range(pc,pc+n):coverage[o,byte].add(k)
  return rec
 roots={}
 if le.u(0x18): roots['LE-EIP']=[(le.u(0x18),le.u(0x1c))]
 d=le.ddb_info()
 if d and d['control']: roots['DDB-control']=[tuple(d['control'])]
 roots['DDB-rest']=[(i['object'],int(i['offset'],16)) for i in r['roots'] if i['why']!='DDB control']
 # Separate weak hypotheses, never elevate first byte of a real-mode object to a DDB witness.
 roots['USE16-hypothesis']=[(o,0) for o in le.buffers if width(o)==16]
 info={}
 for kind,seeds in roots.items():
  q=collections.deque((k,None,'root') for k in seeds if valid(*k));stops=collections.Counter();hit=collections.Counter();count=0
  while q:
   k,parent,how=q.popleft()
   if kind in labels[k] or not valid(*k):continue
   labels[k][kind]=parent,how;count+=1
   rec=node(*k)
   if rec['stop']:stops[rec['stop']]+=1
   if rec['class']:hit[rec['class']]+=1
   for dest,how in rec['edges']:q.append((dest,k,how))
   if count>200000:raise RuntimeError('budget')
  info[kind]=dict(roots=len(seeds),nodes=count,stops=dict(stops),matches=dict(hit))
 matches=[]
 for k,i in sorted(cache.items()):
  if not i['class']:continue
  o,pc=k
  heads={};trail={}
  for kind in labels[k]:
   j=k;chain=[]
   while j:
    pred,how=labels[j][kind]
    chain.append([loc(j),cache[j]['asm'],how])
    j=pred
   chain.reverse()
   heads[kind]={'root':chain[0][0],'nodes':len(chain),'path_sha256':sha(json.dumps(chain).encode()),'calls_assumed_returning':sum(a[2]=='after call?' for a in chain),'path_head':chain[:2],'path_tail':chain[-7:]}
  overlap={loc(k2) for p in range(pc,pc+i['n']) for k2 in coverage[o,p] if k2!=k}
  relocation=sorted(set(le.fields[o,p]['record_file_offset'] for p in range(pc,pc+i['n']) if (o,p) in le.fields))
  matches.append(dict(site=loc(k),mode=width(o),asm=i['asm'],op=i['class'],bytes=i['bytes'],roots=heads,overlaps=sorted(overlap),relocations=relocation))
 raw=collections.Counter();rawrows=[]
 for o,b in le.buffers.items():
  for a in re.finditer(rb'\x0f(?:[\xb0\xb1\xc0\xc1\xc8-\xcf]|\x01(?=[\x38-\x3f\x78-\x7f\xb8-\xbf])|\xc7(?=[\x08-\x0f\x48-\x4f\x88-\x8f]))',b):
   pc=a.start();k=o,pc;owners=coverage.get(k,set())
   if not width(o):tag='non-exec'
   elif not owners:tag='unreached'
   elif len(owners)>1:tag='overlap'
   else:
    owner=next(iter(owners));i=cache[owner];j=pc-owner[1]
    if i['class'] in ('xadd','cmpxchg','cmpxchg8b','invlpg','bswap') and i['bytes'].index('0f')==2*j:tag='boundary'
    elif i['asm'].startswith('VxD'):tag='service-dword'
    elif i['asm']=='?':tag='decode-failure'
    else:tag='interior-or-straddle'
   raw[tag]+=1
   rawrows.append(dict(at=loc(k),mode=width(o),bytes=b[pc:pc+6].hex(),tag=tag,owners=[(loc(h),cache[h]['asm'],cache[h]['bytes']) for h in sorted(owners)]))
 prior={(i['object'],int(i['offset'],16)) for i in r['special_instructions'] if i['instruction'].split()[0] not in ('pushfd','popfd','lahf','sahf')}
 new={(int(a['site'].split(':')[0]),int(a['site'].split(':')[1],16)) for a in matches if a['op'] in ('xadd','cmpxchg','cmpxchg8b','invlpg','bswap')}
 return dict(system=r['system'],module=r['name'],source=r['source'],sha256=r['source_sha256'],root_groups=info,unique_nodes=len(cache),boot_exclusive=sum('LE-EIP' in q and not ('DDB-control' in q or 'DDB-rest' in q) for q in labels.values()),matches=matches,raw_counts=dict(raw),raw=rawrows,missed_prior=sorted(map(loc,prior-new)),new_vs_DDB=sorted(map(loc,new-prior)))
if __name__=='__main__':
 order=sorted(idx,key=lambda t:0 if t['name']=='VMM' else 1 if t['name']=='ntkern.vxd' else 2)
 for t in order:
  r,le=load(t);z=calc(le,r);save(t['system']+'-'+t['name']+'-roots.json',z)
  print(t['system'],t['name'],z['unique_nodes'],z['boot_exclusive'],z['raw_counts'],dict(collections.Counter(m['op'] for m in z['matches'])),z['missed_prior'],flush=True)

