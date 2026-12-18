from pathlib import Path
import collections,importlib.util,json,struct,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r2/PE';O.mkdir(parents=True,exist_ok=True)
s=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(s);s.loader.exec_module(lab)
sys.path.insert(0,str(R/'386-cpuid-dispatch-v2'));import build_pe
build_pe.OUT=O
V=R/'386-cpuid-dispatch-v2'
vrows=json.loads((V/'PE-build.json').read_text());vlookup={(r['system'],r['file'].lower()):r for r in vrows}
decisions=json.loads((P/'full-audit/PE-decisions.json').read_text())
records=[];deferred=[]

def swap(reg):
 if reg in ['eax','ecx','edx','ebx']:
  lo,hi={'eax':('al','ah'),'ecx':('cl','ch'),'edx':('dl','dh'),'ebx':('bl','bh')}[reg]
  return f'pushfd;xchg {lo},{hi};rol {reg},16;xchg {lo},{hi};popfd'
 assert reg in ['esi','edi','ebp']
 return f'pushfd;push eax;mov eax,{reg};xchg al,ah;rol eax,16;xchg al,ah;mov {reg},eax;pop eax;popfd'

def locked_transform(loop):
 op,args=loop['transformation'].split(' ',1);memory=loop['memory']
 if op in ['inc','dec','not','neg']:return f'lock {op} '+memory
 value=args.split(',',1)[1].strip()
 try:
  imm=int(value,0)&0xffffffff
  if op in ['bts','btr','btc']:value=str(imm&31)
  elif op in ['or','xor']and imm and imm&(imm-1)==0:
   op='bts'if op=='or'else'btc';value=str(imm.bit_length()-1)
  elif op=='and'and(inv:=(~imm)&0xffffffff)and inv&(inv-1)==0:
   op='btr';value=str(inv.bit_length()-1)
 except ValueError:pass
 return 'lock '+op+' '+memory+','+value

def finalize(b,q,relocs,last,reloc_rva,reloc_raw):
 pages=collections.defaultdict(list)
 for typ,r in sorted(relocs):pages[r&~4095].append((typ<<12)|(r&4095))
 raw=b''
 for page,items in sorted(pages.items()):
  if len(items)&1:items.append(0)
  raw+=struct.pack('<II',page,len(items)*2+8)+struct.pack('<'+'H'*len(items),*items)
 b.extend(raw);b.extend(bytes(-len(b)%q.OPTIONAL_HEADER.FileAlignment))
 size=len(b)-last.PointerToRawData
 struct.pack_into('<I',b,last.get_file_offset()+8,size);struct.pack_into('<I',b,last.get_file_offset()+16,size)
 struct.pack_into('<I',b,last.get_file_offset()+36,(last.Characteristics|0x60000000)&~0x02000000)
 end=last.VirtualAddress+size;sa=q.OPTIONAL_HEADER.SectionAlignment
 struct.pack_into('<I',b,q.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),(end+sa-1)//sa*sa)
 struct.pack_into('<II',b,q.OPTIONAL_HEADER.DATA_DIRECTORY[5].get_file_offset(),reloc_rva,len(raw))
 qq=lab.pefile.PE(data=bytes(b));struct.pack_into('<I',b,qq.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),qq.generate_checksum())
 return bytes(b)

for row in decisions:
 native_kernel=lab.pefile.PE(row['path'],fast_load=True).OPTIONAL_HEADER.Subsystem==1
 approved=[s for s in row['sites']if s['decision']in ['confirmed-CFG-BSWAP','direct-LOCK-ADD','fixed-exchange-XCHG']or s.get('loop',{}).get('direct_LOCK_eligible')or(native_kernel and s.get('loop',{}).get('kind','').startswith('atomic-'))]
 if not approved:continue
 old=Path(row['path']).read_bytes();p=lab.pefile.PE(data=old)
 prior=vlookup.get((row['system'],row['name'].lower()))
 if row['system']=='me'and row['name'].lower()=='tcpip.sys':base=(P/'me/TCPIP.SYS').read_bytes()
 elif prior:
  assert lab.sha(old)==prior['original_sha256'];base=Path(prior['output']).read_bytes()
 else:base=old
 q=lab.pefile.PE(data=base);b=bytearray(base);last=max(q.sections,key=lambda s:s.VirtualAddress)
 if last is not max(q.sections,key=lambda s:s.PointerToRawData+s.SizeOfRawData):
  deferred.append({'system':row['system'],'file':row['name'],'reason':'last-section layout requires manual handling'});continue
 b.extend(bytes(-len(b)%16));here=lambda:last.VirtualAddress+len(b)-last.PointerToRawData
 relocs={(e.type,e.rva)for bl in getattr(q,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type}
 origrel={e.rva for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type==3}
 sites=[];covered=set();targets=set(row['entry_targets'])
 for site in approved:
  src=int(site['address'],0)
  if src in covered:continue
  why=None
  if q.get_data(src,len(bytes.fromhex(site['bytes'])))!=bytes.fromhex(site['bytes']):why='already changed by existing v2 fallback; preserve it'
  required=5;body=None;kind=site['decision']
  if kind=='fixed-exchange-XCHG':
   loop=site['loop'];required=loop['end']-src
   body=f"mov eax,{loop['desired']};xchg {loop['memory']},eax;cmp eax,eax"
  elif kind=='direct-LOCK-ADD':
   kill=site['liveness'].get('at')
   if not kill:why='kill is path-dependent'
   else:
    at=int(kill,0)
    if not src<=at<=src+64:why='kill is too distant'
    else:required=max(5,at+next(lab.MD.disasm(p.get_data(at,15),at)).size-src)
  elif native_kernel and site.get('loop',{}).get('kind','').startswith('atomic-'):
   loop=site['loop'];src=loop['start'];required=max(5,loop['end']-src)
   update=locked_transform(loop)
   restore='push edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd'
   body='pushfd;cli;mov eax,'+loop['memory']+';mov '+loop['desired']+',eax;'+loop['transformation']+';'+update+';cmp eax,eax;'+restore
   kind='kernel-CLI-'+loop['kind']
  elif site.get('loop',{}).get('direct_LOCK_eligible'):
   loop=site['loop'];src=loop['start'];ends=[]
   for live in [loop['old_accumulator_liveness'],loop['new_value_register_liveness']]:
    if 'at'not in live:why='path-dependent result kills';break
    at=int(live['at'],0);ends.append(at+next(lab.MD.disasm(p.get_data(at,15),at)).size)
   if not why:
    required=max(5,max(ends)-src)
    if required>64:why='result kills too distant'
    body=locked_transform(loop)
    body+=';cmp eax,eax'
  if why:
   deferred.append({'system':row['system'],'file':row['name'],'rva':hex(src),'reason':why});continue
  try:ins,length=build_pe.instructions(p.get_data(src,required+16),src,required)
  except Exception as e:
   deferred.append({'system':row['system'],'file':row['name'],'rva':hex(src),'reason':repr(e)});continue
  if any(src<t<src+length for t in targets):why='known entry/control-flow target in overwritten interior'
  if any(i.group(lab.capstone.CS_GRP_CALL)for i in ins):why='call in stolen span requires manual handling'
  if any(i.group(lab.capstone.CS_GRP_RET)and i.address+i.size<src+length for i in ins):why='span would cross a function return'
  if q.get_data(src,length)!=p.get_data(src,length):why='span intersects an existing patch'
  if any(i.mnemonic.startswith(('j','loop'))for i in ins)and kind!='fixed-exchange-XCHG'and not kind.startswith('kernel-CLI-atomic-'):why='branch in expanded span requires manual handling'
  if any(src<=i.address<src+length and any(x in i.mnemonic for x in ['xadd','cmpxchg'])and i.address!=int(site['address'],0)for i in ins):why='another unsupported atomic instruction in stolen span'
  if why:
   deferred.append({'system':row['system'],'file':row['name'],'rva':hex(src),'reason':why});continue
  at=here();blob=b'';moved=[]
  if kind=='fixed-exchange-XCHG':blob=lab.asm(body,at)
  else:
   for i in ins:
    dest=at+len(blob);raw=bytes(i.bytes)
    if i.mnemonic=='bswap':raw=lab.asm(swap(i.op_str),dest)
    elif i.address==int(site['address'],0)and kind=='direct-LOCK-ADD':raw=lab.asm(i.mnemonic.replace('xadd','add')+' '+i.op_str,dest)
    elif body and i.address<site['loop']['end']:
     if i.address==src:raw=lab.asm(body,dest)
     else:raw=b''
    for rel in origrel:
     if i.address<=rel<i.address+i.size:
      if not raw:raise AssertionError('relocation inside removed instruction')
      offset=rel-i.address
      if raw!=bytes(i.bytes):
       ni=next(lab.MD.disasm(raw,dest));assert offset==i.disp_offset and ni.disp_size==4
       offset=ni.disp_offset
      moved.append(dest+offset)
    blob+=raw
  blob+=lab.jump(at+len(blob),src+length)
  b.extend(blob);b.extend(bytes(-len(b)%16))
  off=q.get_offset_from_rva(src);b[off:off+length]=lab.jump(src,at).ljust(length,b'\x90')
  relocs={x for x in relocs if not src<=x[1]<src+length};relocs|={(3,r)for r in moved}
  sites.append({'rva':src,'written':length,'fallback':at,'kind':kind,'original_span':p.get_data(src,length).hex(),'fallback_hex':blob.hex(),
                'original_BSWAPs_replaced':sum(i.mnemonic=='bswap'for i in ins)})
  covered.update(range(src,src+length))
 if not sites:continue
 patched=finalize(b,q,relocs,last,here(),len(b))
 rec=build_pe.pe_gate(row['system'],row['name'],old,patched,sites)
 rec['new_changes']=sites;rec['baseline_sha256']=lab.sha(base);rec['baseline_v2_preserved_except_new_sites']=bool(prior)
 rec['CFG_limits']=row['CFG'];records.append(rec)
 print('Built PE',row['system'],row['name'],len(sites),'sites',flush=True)

(O/'build.json').write_text(json.dumps(records,indent=2));(O/'deferred.json').write_text(json.dumps(deferred,indent=2))
print(json.dumps({'files':len(records),'sites':sum(len(r['new_changes'])for r in records),'by_kind':dict(collections.Counter(s['kind']for r in records for s in r['new_changes']))}),flush=True)
