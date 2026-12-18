from pathlib import Path
import collections,importlib.util,json,struct,sys
from ne_fastload import finalize as finalize_ne, audit as audit_ne
from ne_template_checks import apply_data_read_veto,verify_protected_bytes
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r10b-sign-hybrid-audit/build-template-safe-ne/native';O.mkdir(parents=True,exist_ok=True)
ns={'__file__':str(P/'r2/source/win9x-build-pe-r2.py'),'__name__':'definitions'}
exec(Path(ns['__file__']).read_text().split('for row in decisions:')[0],ns)
lab=ns['lab'];bp=ns['build_pe'];swap=ns['swap'];rows=json.loads((P/'full-audit/instruction-candidates.json').read_text())
reports=[];review=[]

def decode(buf):
 md=lab.capstone.Cs(lab.capstone.CS_ARCH_X86,lab.capstone.CS_MODE_32);md.detail=True;md.skipdata=True
 return [i for i in md.disasm(buf,0)]

def plan(buf,sites,targets,fixups):
 code=bytearray(buf);cursor=(len(code)+15)&~15;code.extend(bytes(cursor-len(code)));records=[];covered=set()
 boundaries={i.address for i in decode(buf)}
 for src in sites:
  if src in covered:continue
  try:ins,length=bp.instructions(buf[src:src+24],src,5)
  except Exception:continue
  if any(src<t<src+length for t in targets)or any(src<=f<src+length for f in fixups):
   # Try a window ending at this BSWAP rather than taking the next label.
   found=None
   stop=src+2
   while stop not in targets and buf[stop:stop+1]==b'\x0f'and len(buf)>stop+1 and 0xc8<=buf[stop+1]<=0xcf:stop+=2
   for start in range(max(0,src-12),src):
    if start not in boundaries:continue
    block=buf[start:stop];ii=list(lab.MD.disasm(block,start))
    if len(block)<5 or sum(i.size for i in ii)!=len(block)or not ii or ii[-1].address!=stop-2:continue
    if any(start<t<stop for t in targets)or any(start<=f<stop for f in fixups):continue
    if any(i.group(lab.capstone.CS_GRP_JUMP)or i.group(lab.capstone.CS_GRP_CALL)or i.group(lab.capstone.CS_GRP_RET)or i.mnemonic not in ['mov','movzx','movsx','lea','add','sub','and','or','xor','bswap','xchg','inc','dec','not','neg','adc','sbb']for i in ii):continue
    if bytes(code[start:stop])!=block:continue
    found=(start,len(block),ii);break
   if not found:continue
   entry,length,ins=found
  else:entry=src
  if bytes(code[entry:entry+length])!=buf[entry:entry+length]:continue
  if any(i.group(lab.capstone.CS_GRP_JUMP)or i.group(lab.capstone.CS_GRP_CALL)or i.group(lab.capstone.CS_GRP_RET)for i in ins):continue
  if any(any(x in i.mnemonic for x in ['cmpxchg','xadd'])or(i.mnemonic=='bswap'and i.op_str=='esp')for i in ins):continue
  at=len(code);native=at+128;nc,rel=bp.relocate(ins,native,entry+length,set());assert not rel
  fallback=native+len(nc);fc=b''
  for i in ins:fc+=lab.asm(swap(i.op_str),fallback+len(fc))if i.mnemonic=='bswap'else bytes(i.bytes)
  fc+=lab.jump(fallback+len(fc),entry+length);gc=bp.guard(at,native,fallback)
  code.extend(gc.ljust(128,b'\x90')+nc+fc);code.extend(bytes(-len(code)%4))
  code[entry:entry+length]=lab.jump(entry,at).ljust(length,b'\x90');covered.update(range(entry,entry+length))
  records.append({'entry_rva':entry,'guard_rva':at,'native_rva':native,'fallback_rva':fallback,'resume_rva':entry+length,'original_span':buf[entry:entry+length].hex(),'guard_hex':gc.hex(),'native_hex':nc.hex(),'fallback_hex':fc.hex(),'BSWAPs':sum(i.mnemonic=='bswap'for i in ins)})
 return bytes(code),records

def ne_entries(b,h):
 result=collections.defaultdict(set);at=h+struct.unpack_from('<H',b,h+4)[0];end=at+struct.unpack_from('<H',b,h+6)[0]
 while at+2<=end:
  count,segment=b[at:at+2];at+=2
  if not count:break
  if not segment:continue
  for _ in range(count):
   if segment==255:s=b[at+3];offset=struct.unpack_from('<H',b,at+4)[0];at+=6
   else:s=segment;offset=struct.unpack_from('<H',b,at+1)[0];at+=3
   result[s].add(offset)
 return result

for row in rows:
 if row.get('format')!='NE'or row['name'].lower()not in ['neom.drv','dibeng.dll','nvdisp.drv']:continue
 raw=Path(row['path']).read_bytes();b=bytearray(raw);h=struct.unpack_from('<I',raw,60)[0];shift=struct.unpack_from('<H',raw,h+0x32)[0];table=h+struct.unpack_from('<H',raw,h+0x22)[0];entries=ne_entries(raw,h);segments=[]
 # Source fixups and internal targets are tracked in all segments.
 fixbyseg={};relbyseg={}
 for j in range(struct.unpack_from('<H',raw,h+0x1c)[0]):
  off,size,flags,alloc=struct.unpack_from('<4H',raw,table+8*j);off<<=shift;size=size or 65536;fix=set();reloc=b''
  if off and flags&0x100:
   n=struct.unpack_from('<H',raw,off+size)[0];reloc=raw[off+size:off+size+2+n*8]
   for k in range(n):
    kind,fl,src,targ,ofs=struct.unpack_from('<BBHHH',reloc,2+k*8)
    if fl&3==0 and targ&255!=255:entries[targ&255].add(ofs)
    seen=set()
    while src!=65535 and src<size and src not in seen:
     seen.add(src);fix.update(range(src,min(size,src+6)))
     if fl&4:break
     src=struct.unpack_from('<H',raw,off+src)[0]if src+2<=size else 65535
  fixbyseg[j+1]=fix;relbyseg[j+1]=reloc
 for j in range(struct.unpack_from('<H',raw,h+0x1c)[0]):
  rec=table+8*j;off,size,flags,alloc=struct.unpack_from('<4H',raw,rec);off<<=shift;size=size or 65536
  ss=[int(s['address'],0)for s in row['sites']if s['block']=='segment'+str(j+1)and s['instruction'].startswith('bswap ')and s['mode']==32 and not s['instruction'].endswith('esp')]
  if not ss:continue
  assert flags&0x2000;buf=raw[off:off+size];targets=set(entries[j+1])
  for i in decode(buf):
   if i.id and(i.group(lab.capstone.CS_GRP_JUMP)or i.group(lab.capstone.CS_GRP_CALL))and i.operands and i.operands[0].type==lab.capstone.x86.X86_OP_IMM:targets.add(i.operands[0].imm)
  code,rs=plan(buf,ss,targets,fixbyseg[j+1]);assert len(code)<65536,(row['name'],j,len(code))
  certificate_path=P/'r10b-sign-hybrid-audit/template-safe-modules'/row['system']/'read-certificate.json'
  if row['name'].lower()=='dibeng.dll' and j==4:
   certificate=json.loads(certificate_path.read_text(encoding='utf-8'));code,rs=apply_data_read_veto(code,buf,rs,certificate)
   assert verify_protected_bytes(buf,code,certificate)['passed'], 'Uncertified generator-byte transformation'
  # Retain the expanded layout and retired auxiliary bytes; do not reuse them.

  if not rs:continue
  pos=(len(b)+(1<<shift)-1)&~((1<<shift)-1);b.extend(bytes(pos-len(b)));b.extend(code);b.extend(relbyseg[j+1])
  struct.pack_into('<4H',b,rec,pos>>shift,len(code),flags,0 if not alloc else max(alloc,len(code)))
  assert b[pos+len(code):pos+len(code)+len(relbyseg[j+1])]==relbyseg[j+1]
  segments.append({'segment':j+1,'original_offset':off,'new_offset':pos,'original_size':size,'new_size':len(code),'sites':rs,'original_fixup_table_exact':True,'candidates':len(ss)})
 if segments:
  b,fastload_report=finalize_ne(bytes(b), 'reconstruct' if audit_ne(bytes(b))['fastload_enabled'] else 'conventional');b=bytearray(b)
  fastload_dir=O/row['system'];fastload_dir.mkdir(parents=True,exist_ok=True);(fastload_dir/(row['name']+'.fastload.json')).write_text(json.dumps(fastload_report,indent=2),encoding='utf-8')
  struct.pack_into('<I',b,h+8,0);dest=O/row['system']/row['name'];dest.parent.mkdir(exist_ok=True);dest.write_bytes(b)
  reports.append({'system':row['system'],'file':row['name'],'format':'NE32','source':row['path'],'original_sha256':row['sha256'],'output':str(dest),'output_sha256':lab.sha(b),'segments':segments})
  print(row['system'],row['name'],'active BSWAP sites',sum(s['BSWAPs']for g in segments for s in g['sites']if s.get('active',True)),flush=True)


(O/'build.json').write_text(json.dumps(reports,indent=2),encoding='utf-8')
