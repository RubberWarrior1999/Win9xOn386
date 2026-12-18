from pathlib import Path
import json,sys,collections,bisect,re,struct
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'user-cas-review'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone,pefile
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
raw=json.loads((O/'raw-user-CMPXCHG.json').read_text());reports=[]
for row in raw:
 candidates=[s for s in row['sites']if not s['classification'].startswith(('relocation','declared'))]
 if not candidates:continue
 p=pefile.PE(row['source']);image=p.get_memory_mapped_image();ranges=[(s.VirtualAddress,s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData))for s in p.sections if s.Characteristics&0x20000000]
 inside=lambda at:any(a<=at<z for a,z in ranges)
 seeds={p.OPTIONAL_HEADER.AddressOfEntryPoint}|{e.address for e in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])if not e.forwarder}
 work=[s for s in seeds if inside(s)];seen={};indirect=0;overlaps=[]
 while work:
  at=work.pop()
  while at not in seen and inside(at)and len(seen)<2000000:
   end=min(z for a,z in ranges if a<=at<z)
   progressed=False
   for addr,size,mn,op in md.disasm_lite(image[at:min(end,at+4096)],at):
    if addr in seen:break
    progressed=True;seen[addr]=(size,mn,op);at=addr+size
    if mn in ['ret','retf','retfq','iret','iretd','int','int3','ud2','hlt']:break
    if mn=='call'or mn.startswith('j')or mn.startswith('loop'):
     if op.startswith('0x'):
      try:dest=int(op,16)
      except ValueError:dest=-1
      if inside(dest):work.append(dest)
     else:indirect+=1
     if mn=='jmp':break
   else:
    if progressed:continue
   break
  # Entry/export reachability is evidence of a boundary, not a complete CFG.
 ordered=sorted(seen);ss=[]
 for s in candidates:
  at=int(s['rva'],0);found=seen.get(at);idx=bisect.bisect_right(ordered,at)-1
  if found and 'cmpxchg'in found[1]:status='CMPXCHG reached from entry/export via direct control flow'
  elif idx>=0 and ordered[idx]<at<ordered[idx]+seen[ordered[idx]][0]:
   a=ordered[idx];status='opcode bytes inside another reachable instruction operand';found=(a,*seen[a])
  else:status='unresolved boundary or indirect/generated code: no rewrite'
  ss.append({'rva':s['rva'],'instruction':s['instruction'],'raw_classification':s['classification'],'boundary':status,'covering_instruction':found,'loop':s.get('loop')})
 reports.append({'system':row['system'],'file':row['file'],'sha256':row['sha256'],'entry_export_seeds':len(seeds),'decoded_boundaries':len(seen),'indirect_edges':indirect,'budget_exhausted':len(seen)>=2000000,'sites':ss})
 if len(reports)%10==0:print('Boundary modules',len(reports),flush=True)
(O/'PE-boundary-review.json').write_text(json.dumps(reports,indent=2))
print(json.dumps(dict(collections.Counter(s['boundary']for r in reports for s in r['sites'])),indent=2),flush=True)

# NE modules have segmented entry/fixup rules, so raw byte hits are retained
# separately and never upgraded to executable proof through a flat PE CFG.
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());nrows=[];modules=0;segments=0;codebytes=0
for row in rows:
 if row.get('format')!='NE':continue
 modules+=1;b=Path(row['path']).read_bytes();h=struct.unpack_from('<I',b,60)[0];shift=struct.unpack_from('<H',b,h+0x32)[0];table=h+struct.unpack_from('<H',b,h+0x22)[0];ss=[]
 for j in range(struct.unpack_from('<H',b,h+0x1c)[0]):
  off,size,flags,alloc=struct.unpack_from('<4H',b,table+8*j)
  if not off or flags&1:continue
  data=b[off<<shift:(off<<shift)+(size or 65536)];segments+=1;codebytes+=len(data)
  decoder=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32 if flags&0x2000 else capstone.CS_MODE_16)
  for m in re.finditer(rb'\x0f[\xb0\xb1]',data):
   at=m.start();i=next(decoder.disasm(data[at:at+15],at),None)
   if i and'cmpxchg'in i.mnemonic:ss.append({'segment':j+1,'mode':32 if flags&0x2000 else 16,'offset':hex(at),'bytes':bytes(i.bytes).hex(),'instruction':i.mnemonic+' '+i.op_str,'status':'unproved segmented boundary; preserve runtime/driver handling','prior_raw_hex':data[max(0,at-16):at].hex(),'following_hex':data[at+i.size:at+i.size+24].hex()})
 if ss:nrows.append({'system':row['system'],'file':row['name'],'sha256':row['sha256'],'sites':ss})
nr={'NE_modules_scanned':modules,'code_segments':segments,'code_bytes':codebytes,'raw_sites':sum(len(x['sites'])for x in nrows),'candidate_modules':nrows,'scope':'All code segments in inventoried NE files, respecting USE16/USE32. Byte hits are not instruction proof. No unconditional CAS rewrite is justified without segmented entry and dataflow evidence.'}
(O/'NE-review.json').write_text(json.dumps(nr,indent=2));print('NE raw sites',nr['raw_sites'],flush=True)
