from pathlib import Path
import bisect,collections,hashlib,json,re,struct,sys,pickle
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'indirect-review';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone,pefile
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);detail=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);detail.detail=True
raw=json.loads((P/'user-cas-review/raw-user-CMPXCHG.json').read_text());old=json.loads((P/'user-cas-review/PE-boundary-review.json').read_text());pending={(r['system'],r['file'])for r in old if any(s['boundary'].startswith('unresolved')for s in r['sites'])}
reports=[];cache=Path(r'C:\Users\user\AppData\Local\Temp\win9x-indirect-cache');cache.mkdir(exist_ok=True)
for row in raw:
 if(row['system'],row['file'])not in pending:continue
 p=pefile.PE(row['source']);image=p.get_memory_mapped_image();base=p.OPTIONAL_HEADER.ImageBase
 ranges=[(s.VirtualAddress,s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData))for s in p.sections if s.Characteristics&0x20000000]
 inside=lambda at:any(a<=at<z for a,z in ranges)
 pointers=collections.defaultdict(list);relocs=set()
 for b in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[]):
  for e in b.entries:
   if e.type==3 and e.rva+4<=len(image):
    relocs.add(e.rva);v=int.from_bytes(image[e.rva:e.rva+4],'little')-base
    if inside(v):pointers[v].append(e.rva)
 strong={p.OPTIONAL_HEADER.AddressOfEntryPoint:'PE entry'}
 strong.update({e.address:'export '+str(e.name)for e in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])if not e.forwarder})
 seen={};tier={};parent={};indirect=[];edges=[];budget=False
 def walk(seeds,level):
  global budget
  work=[(at,why,None)for at,why in seeds.items()if inside(at)]
  while work:
   at,why,origin=work.pop()
   regs={};stack=[];memory_unknown=False
   while at not in seen and inside(at):
    if len(seen)>=2500000:budget=True;break
    end=min(z for a,z in ranges if a<=at<z);progress=False
    for addr,size,mn,op in md.disasm_lite(image[at:min(end,at+8192)],at):
     if addr in seen:break
     progress=True;seen[addr]=(size,mn,op);tier[addr]=level;parent[addr]=(origin,why);origin=addr;why='fallthrough';at=addr+size
     if mn in ['ret','retf','iret','iretd','int','int3','ud2','hlt']:break
     # Bounded block-local constant propagation. Values are absolute VAs.
     if mn in ['mov','lea','xor','add','sub','push','pop','pushfd','popfd']:
      parts=op.split(', ');reg=parts[0];src=parts[1]if len(parts)==2 else'';val=None
      fullregs=['eax','ecx','edx','ebx','esp','ebp','esi','edi']
      if mn=='push':
       try:val=int(reg,0)&0xffffffff
       except ValueError:val=regs.get(reg)
       stack.append(val)
      elif mn=='pushfd':stack.append(None)
      elif mn=='popfd':
       if stack:stack.pop()
      elif mn=='pop':
       val=stack.pop()if stack else None
       if reg in fullregs:regs[reg]=val
       else:regs={}
      elif reg in fullregs:
       if mn=='xor'and reg==src:val=0
       elif mn=='mov':
        try:val=int(src,0)&0xffffffff
        except ValueError:
         if src in fullregs:val=regs.get(src)
         elif not memory_unknown and src.startswith('dword ptr [0x')and src.endswith(']'):
          try:rva=int(src[11:-1],16)-base
          except ValueError:rva=-1
          if 0<=rva<=len(image)-4:val=int.from_bytes(image[rva:rva+4],'little')
       elif mn in ['add','sub']and regs.get(reg)is not None:
        try:val=(regs[reg]+(int(src,0)if mn=='add'else-int(src,0)))&0xffffffff
        except ValueError:pass
       regs[reg]=val
      elif reg.startswith(('byte ptr','word ptr','dword ptr','qword ptr')):
       memory_unknown=True
      else:
       # Partial register writes must kill their full-register constants.
       regs={}
     elif mn not in ['cmp','test','nop','pushfd','popfd']and not(mn=='call'or mn.startswith('j')or mn.startswith('loop')):
      # Avoid carrying constants through unmodeled writes or aliases.
      regs={};stack=[]
     if mn=='call'or mn.startswith('j')or mn.startswith('loop'):
      if op.startswith('0x'):
       try:dest=int(op,16)
       except ValueError:dest=-1
       if inside(dest):work.append((dest,'direct '+mn,addr))
      else:
       i=next(detail.disasm(image[addr:addr+size],addr));a=i.operands[0];targets=[];evidence=None
       if a.type==capstone.x86.X86_OP_REG:
        value=regs.get(i.reg_name(a.reg))
        if value is not None and inside(value-base):targets=[value-base];evidence='block-local register constant'
       elif a.type==capstone.x86.X86_OP_MEM:
        mem=a.mem;v=regs.get(i.reg_name(mem.base))if mem.base else 0
        if v is not None and not mem.index:
         ptr=(v+mem.disp)&0xffffffff;rva=ptr-base
         if not memory_unknown and 0<=rva<=len(image)-4:
          value=int.from_bytes(image[rva:rva+4],'little')
          if inside(value-base):targets=[value-base];evidence='initial pointer field '+hex(rva)
        elif not mem.base and mem.index and mem.scale==4:
         # Address-taken table targets are candidates, not a proved index range.
         rva=mem.disp-base
         if 0<=rva<len(image):
          for k in range(256):
           cell=rva+k*4
           if cell not in relocs or cell+4>len(image):break
           value=int.from_bytes(image[cell:cell+4],'little')-base
           if not inside(value):break
           targets.append(value)
          if targets:evidence='contiguous relocated jump-table candidates; index bound unproved'
       record={'rva':hex(addr),'instruction':mn+' '+op,'targets':[hex(v)for v in targets],'evidence':evidence,'seed_tier':level}
       indirect.append(record)
       for dest in targets:
        work.append((dest,evidence,addr));edges.append({'from':hex(addr),'to':hex(dest),'evidence':evidence,'tier':level})
      if mn=='call':
       for reg in ['eax','ecx','edx']:regs.pop(reg,None)
       stack=[];memory_unknown=True
      elif mn=='jmp':break
      else:regs={};stack=[]
    else:
     if progress:continue
    break
 walk(strong,'entry/export and resolved initial flow')
 # HIGHLOW targets may be data labels. Record this as a weaker, separate tier.
 weak={v:'address-taken candidate; pointer fields '+','.join(hex(x)for x in fields[:8])for v,fields in pointers.items()if v not in seen}
 walk(weak,'address-taken candidate; runtime use not proven')
 order=sorted(seen);sites=[]
 for s in row['sites']:
  if s['classification'].startswith(('relocation','declared')):continue
  address=int(s['rva'],0);opcode=int(s['opcode_rva'],0);found=None;start=address
  for attempt in [address,opcode]:
   if attempt in seen and'cmpxchg'in seen[attempt][1]:start=attempt;found=seen[attempt];break
  witness=[]
  if found:
   status='decoded CMPXCHG';cursor=start
   for k in range(16):
    size,mn,op=seen[cursor];prev,why=parent[cursor];witness.append({'rva':hex(cursor),'instruction':mn+' '+op,'via':why})
    if prev is None or prev not in seen:break
    cursor=prev
   result={'status':status,'tier':tier[start],'decoded_start':hex(start),'witness_reverse':witness}
  else:
   idx=bisect.bisect_right(order,opcode)-1
   if idx>=0 and order[idx]<opcode<order[idx]+seen[order[idx]][0]:
    a=order[idx];result={'status':'opcode inside another decoded instruction','tier':tier[a],'covering_rva':hex(a),'covering_instruction':seen[a][1]+' '+seen[a][2],'covering_bytes':image[a:a+seen[a][0]].hex()}
   else:result={'status':'unresolved; no rewrite'}
  sites.append({'rva':s['rva'],'opcode_rva':s['opcode_rva'],'instruction':s['instruction'],**result})
 report={'system':row['system'],'file':row['file'],'source':row['source'],'sha256':row['sha256'],'pointer_targets':len(pointers),'decoded_boundaries':len(seen),'budget_exhausted':budget,'indirect_transfers':indirect,'resolved_edges':edges,'sites':sites}
 reports.append(report)
 with (cache/(row['sha256']+'.pickle')).open('wb')as f:pickle.dump({'seen':seen,'tier':tier,'parent':parent,'pointers':dict(pointers)},f,protocol=4)
 if len(reports)%5==0:print('Deep PE modules',len(reports),'/',len(pending),flush=True)
 (O/'PE-progress.json').write_text(json.dumps({'modules_done':len(reports),'modules_total':len(pending)}))
(O/'PE-indirect.json').write_text(json.dumps(reports,indent=2));print(json.dumps(dict(collections.Counter(s['status']for r in reports for s in r['sites'])),indent=2),flush=True)
