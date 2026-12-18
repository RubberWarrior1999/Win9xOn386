from pathlib import Path
import collections,importlib.util,json,struct,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r3/PE';O.mkdir(parents=True,exist_ok=True)
ns={'__file__':str(P/'r2/source/win9x-build-pe-r2.py'),'__name__':'definitions'}
exec(Path(ns['__file__']).read_text().split('for row in decisions:')[0],ns)
lab=ns['lab'];bp=ns['build_pe'];swap=ns['swap'];finalize=ns['finalize']
decisions=json.loads((P/'full-audit/PE-decisions.json').read_text());raws=json.loads((P/'full-audit/instruction-candidates.json').read_text())
pending=json.loads((P/'r2/PE/deferred.json').read_text());r2=json.loads((P/'r2/PE/build.json').read_text());lookup={(x['system'],x['file'].lower()):x for x in r2}
groups=collections.defaultdict(list)
for x in pending:
 if x['reason'].startswith('already changed'):continue
 groups[(x['system'],x['file'].lower())].append(x)
for system in ['98fe','98se','me']:groups[(system,'acpi.sys')].append({'compound':True})
reports=[];unresolved=[]

for (system,name),todo in groups.items():
 row=next(x for x in decisions if x['system']==system and x['name'].lower()==name)
 old=Path(row['path']).read_bytes();p=lab.pefile.PE(data=old);baseline=Path(lookup[(system,name)]['output']);base=baseline.read_bytes();q=lab.pefile.PE(data=base)
 b=bytearray(base);last=max(q.sections,key=lambda s:s.VirtualAddress);b.extend(bytes(-len(b)%16));here=lambda:last.VirtualAddress+len(b)-last.PointerToRawData
 relocs={(e.type,e.rva)for block in q.DIRECTORY_ENTRY_BASERELOC for e in block.entries if e.type};orels={e.rva for block in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type==3}
 targets=set(row['entry_targets']);records=[];changes=[]
 rr=next(x for x in raws if x['system']==system and x['sha256']==row['sha256'])
 for item in todo:
  bridge=None
  if item.get('compound'):
   at={'98fe':0x2437,'98se':0x2585,'me':0x2572}[system]
   span=bytes.fromhex('8bd083e2fe0fbaea0183d200f00fb11175ee');assert p.get_data(at,len(span))==span
   ins=list(lab.MD.disasm(span,at));length=len(span);kind='kernel-CLI-compound-XCHG'
   restore='push edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd'
   body='pushfd;cli;mov eax,[ecx];mov edx,eax;and edx,0xfffffffe;bts edx,1;adc edx,0;push edx;xchg [ecx],edx;mov eax,edx;pop edx;cmp eax,eax;'+restore
  else:
   src=int(item['rva'],0);s=next(x for x in rr['sites']if int(x['address'],0)==src)
   found=None
   for candidate in reversed(s['prior']):
    start=int(candidate['address'],0)
    if src+2-start<5 or src-start>20:continue
    block=p.get_data(start,src+2-start);insn=list(lab.MD.disasm(block,start))
    if sum(i.size for i in insn)!=len(block)or not insn or insn[-1].address!=src or insn[-1].mnemonic!='bswap':continue
    if any(start<t<src+2 for t in targets):continue
    if any(i.group(lab.capstone.CS_GRP_JUMP)or i.group(lab.capstone.CS_GRP_CALL)or i.group(lab.capstone.CS_GRP_RET)or any(x in i.mnemonic for x in ['xadd','cmpxchg'])for i in insn):continue
    if q.get_data(start,len(block))!=block or bytes(b[q.get_offset_from_rva(start):q.get_offset_from_rva(start)+len(block)])!=block:continue
    if any(i.mnemonic=='bswap'and i.op_str=='esp'for i in insn):continue
    found=(start,len(block),insn);break
   if found:at,length,ins=found
   else:
    for section in q.sections:
     if not section.Characteristics&0x20000000:continue
     lo=max(section.VirtualAddress,src+2-128);hi=min(section.VirtualAddress+section.SizeOfRawData-5,src+2+127)
     for cave in range(lo,hi+1):
      off=q.get_offset_from_rva(cave)
      if bytes(b[off:off+5])!=b'\xcc'*5:continue
      if any(cave<=t<cave+5 for t in targets)or any(cave<=r<cave+5 for r in orels):continue
      bridge=cave;break
     if bridge is not None:break
    if bridge is None:
     # Two-entry gateway: normal execution relocates a whole nearby block;
     # the BSWAP enters a separate JMP at gateway+5. No register/flag marker.
     gateway=None;scanner=lab.capstone.Cs(lab.capstone.CS_ARCH_X86,lab.capstone.CS_MODE_32);scanner.skipdata=True
     allowed={'mov','movzx','movsx','lea','add','sub','xor','or','and','cmp','test','push','pop','inc','dec','adc','sbb','shl','shr','sar','rol','ror','not','neg'}
     for sec in p.sections:
      if not sec.Characteristics&0x20000000:continue
      for candidate,_,_,_ in scanner.disasm_lite(sec.get_data()[:sec.Misc_VirtualSize],sec.VirtualAddress):
       if not -128<=candidate+5-src-2<=127:continue
       try:gi,gl=bp.instructions(p.get_data(candidate,32),candidate,10)
       except Exception:continue
       if candidate<=src+1 and src<candidate+gl:continue
       if any(candidate<t<candidate+gl for t in targets):continue
       if any(i.mnemonic not in allowed or any(r in i.op_str for r in ['xmm','mm0','mm1','mm2','mm3'])for i in gi):continue
       po=q.get_offset_from_rva(candidate);original=p.get_data(candidate,gl)
       if bytes(b[po:po+gl])!=original:continue
       gateway=(candidate,gi,gl);break
      if gateway:break
     if gateway is None:
      unresolved.append({**item,'reason':'No safe backward window, padding bridge or two-entry gateway'});continue
     win,gi,gl=gateway;stub=here();moved,mrels=bp.relocate(gi,stub,win+gl,orels)
     b.extend(moved);b.extend(bytes(-len(b)%16));wo=q.get_offset_from_rva(win)
     b[wo:wo+gl]=lab.jump(win,stub)+b'\xcc'*5+bytes(gl-10)
     relocs={x for x in relocs if not win<=x[1]<win+gl};relocs|={(3,x)for x in mrels}
     records.append({'entry_rva':win,'guard_rva':stub,'native_rva':stub,'fallback_rva':stub,'resume_rva':win+gl,'original_span':p.get_data(win,gl).hex(),'guard_hex':'','native_hex':moved.hex(),'unconditional_relocation':True})
     changes.append({'rva':win,'kind':'two-entry-gateway-relocation','fallback_hex':moved.hex(),'original_BSWAPs_replaced':0})
     bridge=win+5
    at=src;length=2;ins=list(lab.MD.disasm(p.get_data(src,2),src))
   kind='BSWAP-backward-window'if bridge is None else'BSWAP-short-bridge';body=None
  assert q.get_data(at,length)==p.get_data(at,length)
  entry=here();native=entry+128;nc,nrels=bp.relocate(ins,native,at+length,orels)
  fallback=native+len(nc);fb=b'';frels=[]
  if body:fb=lab.asm(body,fallback)
  else:
   for i in ins:
    dest=fallback+len(fb);code=lab.asm(swap(i.op_str),dest)if i.mnemonic=='bswap'else bytes(i.bytes)
    for r in orels:
     if i.address<=r<i.address+i.size:frels.append(dest+r-i.address)
    fb+=code
  fb+=lab.jump(fallback+len(fb),at+length);gc=bp.guard(entry,native,fallback);assert len(gc)<=128
  b.extend(gc.ljust(128,b'\x90')+nc+fb);b.extend(bytes(-len(b)%16))
  off=q.get_offset_from_rva(at)
  if bridge is None:b[off:off+length]=lab.jump(at,entry).ljust(length,b'\x90')
  else:
   b[off:off+2]=bytes([0xeb,(bridge-at-2)&255]);bo=q.get_offset_from_rva(bridge);b[bo:bo+5]=lab.jump(bridge,entry)
  relocs={x for x in relocs if not at<=x[1]<at+length};relocs|={(3,x)for x in nrels+frels}
  records.append({'entry_rva':at,'guard_rva':entry,'native_rva':native,'fallback_rva':fallback,'resume_rva':at+length,'original_span':p.get_data(at,length).hex(),'guard_hex':gc.hex(),'native_hex':nc.hex()})
  changes.append({'rva':at,'kind':kind,'fallback_hex':fb.hex(),'original_BSWAPs_replaced':sum(i.mnemonic=='bswap'for i in ins),'bridge_rva':bridge})
 if records:
  out=finalize(b,q,relocs,last,here(),len(b));dest=O/system/row['name'];dest.parent.mkdir(exist_ok=True);dest.write_bytes(out)
  reports.append({'system':system,'file':row['name'],'output':str(dest),'output_sha256':lab.sha(out),'source':row['path'],'original_sha256':lab.sha(old),'baseline':str(baseline),'sites':records,'new_changes':changes})
  print(system,name,'additional sites',len(records),flush=True)
(O/'build.json').write_text(json.dumps(reports,indent=2));(O/'unresolved.json').write_text(json.dumps(unresolved,indent=2))
print(json.dumps({'files':len(reports),'new_sites':sum(len(x['sites'])for x in reports),'unresolved':len(unresolved)}),flush=True)
