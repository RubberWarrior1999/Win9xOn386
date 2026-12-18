from pathlib import Path
import bisect,collections,json,pickle,re,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'indirect-review';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone,pefile
MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
raw=json.loads((P/'user-cas-review/raw-user-CMPXCHG.json').read_text());deep=json.loads((O/'PE-indirect.json').read_text());excluded={'kernel32.dll','dsound3d.dll','dpvvox.dll'};reports=[]
for row in deep:
 sites=[s for s in row['sites']if s['status']=='unresolved; no rewrite']
 if not sites or row['file']in excluded:continue
 p=pefile.PE(row['source']);image=p.get_memory_mapped_image();base=p.OPTIONAL_HEADER.ImageBase;ranges=[(s.VirtualAddress,s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData))for s in p.sections if s.Characteristics&0x20000000];inside=lambda at:any(a<=at<z for a,z in ranges)
 cache=pickle.loads((Path(r'C:\Users\user\AppData\Local\Temp\win9x-indirect-cache')/(row['sha256']+'.pickle')).read_bytes());seen=cache['seen'];parents=cache['parent'];tier=cache['tier'];seeds={}
 def literal(addr,mn,op):
  if mn not in ['mov','push']:return
  m=re.search(r'(?:^|, )0x([0-9a-f]+)$',op)
  if not m:return
  at=int(m[1],16)-base
  if inside(at)and at not in seen:seeds.setdefault(at,{'instruction_rva':hex(addr),'instruction':mn+' '+op,'source_tier':tier.get(addr)})
 for addr,(size,mn,op)in list(seen.items()):literal(addr,mn,op)
 work=[(at,None,'literal code-address candidate '+str(why))for at,why in seeds.items()];added=set()
 while work and len(added)<500000:
  at,parent,why=work.pop()
  while inside(at)and at not in seen:
   end=min(z for a,z in ranges if a<=at<z);progress=False
   for addr,size,mn,op in MD.disasm_lite(image[at:min(end,at+4096)],at):
    if addr in seen:break
    progress=True;seen[addr]=(size,mn,op);added.add(addr);parents[addr]=(parent,why);tier[addr]='literal pointer candidate; callback runtime use unproved';parent=addr;why='fallthrough';at=addr+size
    before=len(seeds);literal(addr,mn,op)
    if len(seeds)>before:
     target=next(reversed(seeds));work.append((target,addr,'literal address construction'))
    if mn in ['ret','retf','iret','iretd','int3','int','ud2','hlt']:break
    if mn=='call'or mn.startswith('j')or mn.startswith('loop'):
     if op.startswith('0x'):
      try:dest=int(op,16)
      except ValueError:dest=-1
      if inside(dest):work.append((dest,addr,'direct '+mn))
     if mn=='jmp':break
   else:
    if progress:continue
   break
 ordered=sorted(seen);out=[]
 for s in sites:
  at=int(s['opcode_rva'],0);idx=bisect.bisect_right(ordered,at)-1
  if at in seen and'cmpxchg'in seen[at][1]:result={'status':'decoded CMPXCHG under literal-pointer candidate flow','tier':tier[at]}
  elif idx>=0 and ordered[idx]<at<ordered[idx]+seen[ordered[idx]][0]:
   a=ordered[idx];witness=[];cur=a
   for k in range(12):
    size,mn,op=seen[cur];prev,why=parents[cur];witness.append({'rva':hex(cur),'instruction':mn+' '+op,'via':why})
    if prev is None or prev not in seen:break
    cur=prev
   result={'status':'opcode inside another decoded instruction','tier':tier[a],'covering_rva':hex(a),'covering_instruction':seen[a][1]+' '+seen[a][2],'covering_bytes':image[a:a+seen[a][0]].hex(),'witness_reverse':witness}
  else:result={'status':'unresolved; no rewrite'}
  out.append({**s,**result})
 reports.append({'system':row['system'],'file':row['file'],'sha256':row['sha256'],'literal_pointer_seeds':{hex(k):v for k,v in seeds.items()},'new_decoded_boundaries':len(added),'sites':out})
 print(row['system'],row['file'],dict(collections.Counter(s['status']for s in out)),flush=True)
(O/'PE-literal-pointers.json').write_text(json.dumps(reports,indent=2))
