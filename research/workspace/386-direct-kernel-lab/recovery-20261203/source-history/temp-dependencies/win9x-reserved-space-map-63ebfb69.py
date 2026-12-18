from pathlib import Path
import sys,json,collections,hashlib,struct
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/space-map';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,capstone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True
latest=json.loads((P/'r3/patches.json').read_text())
for revision in ['r4','r5']:
 for system,files in json.loads((P/revision/'patches.json').read_text()).items():latest[system].update(files)
protos={s:{}for s in latest}
for folder in ['graphics-selector','second-pass','second-pass/xadd','second-pass/bswap-caves']:
 for row in json.loads((P/'r6'/folder/'build.json').read_text()):protos[row['system']][Path(row['output']).name.lower()]=row
paths=[P/x for x in ['r2/PE/build.json','r3/PE/build.json','r3/native/build.json','r4/build.json','r5/build.json']]
paths += list((R/'386-cpuid-dispatch-v2').glob('*build.json'))
metadata=[]
def walk(value,context):
 if isinstance(value,list):
  for v in value:walk(v,context)
 elif isinstance(value,dict):
  c={**context,**{k:value[k]for k in ['system','output','file','segment','object']if k in value}}
  if 'guard_hex'in value and('guard_rva'in value or'guard'in value):metadata.append((c,value))
  for k,v in value.items():
   if isinstance(v,(dict,list)):walk(v,c)
for path in paths:
 if path.exists():walk(json.loads(path.read_text()),{'producer_manifest':str(path)})
reports=[]
for system,files in latest.items():
 for name,record in files.items():
  path=Path(record['path']);b=path.read_bytes();fmt=b[struct.unpack_from('<I',b,60)[0]:][:2].decode('ascii','replace');regions=[];unknown=[];evidence=[]
  p=pefile.PE(data=b)if fmt=='PE'else None
  def get(at,n,c):
   if p:return p.get_data(at,n)
   if fmt=='NE'and'segment'in c:
    h=struct.unpack_from('<I',b,60)[0];shift=struct.unpack_from('<H',b,h+0x32)[0];tab=struct.unpack_from('<H',b,h+0x22)[0];sg=c['segment'];v=struct.unpack_from('<HHHH',b,h+tab+(sg-1)*8);return b[(v[0]<<shift)+at:(v[0]<<shift)+at+n]
   return b''
  unique={}
  for c,s in metadata:
   if c.get('system')!=system or str(c.get('file',Path(c.get('output','none')).name)).lower()!=name:continue
   guard=s.get('guard_rva',s.get('guard'));raw=bytes.fromhex(s['guard_hex'])
   if not raw or get(guard,len(raw),c)!=raw:continue
   key=(c.get('segment'),c.get('object'),guard);unique[key]=(c,s)
  for key,(c,s)in unique.items():
   guard=key[-1];raw=bytes.fromhex(s['guard_hex']);native=s.get('native_rva',s.get('native'));coord={'segment':key[0],'object':key[1]}
   regions.append({**coord,'start':guard,'length':len(raw),'kind':'active CPU selector','shared':False,'reclaimable':False,'sha256':hashlib.sha256(raw).hexdigest()})
   if native is not None and native>=guard+len(raw):
    size=native-guard-len(raw);pad=get(guard+len(raw),size,c)
    if size and pad==b'\x90'*size:regions.append({**coord,'start':guard+len(raw),'length':size,'kind':'reserved selector padding','shared':False,'reclaimable':False,'reason':'Producer-defined padding; generic reuse still needs all-reference and load-route proof.'})
   for kind,addr,hx in [('native operation clone',native,s.get('native_hex','')),('386 helper',s.get('fallback_rva',s.get('fallback')),s.get('fallback_hex','')or s.get('fallback_copy_hex',''))]:
    if addr is not None and hx and get(addr,len(bytes.fromhex(hx)),c)==bytes.fromhex(hx):regions.append({**coord,'start':addr,'length':len(bytes.fromhex(hx)),'kind':kind,'shared':False,'reclaimable':False})
  if not regions:unknown.append('No matching producer-owned interval metadata recovered; raw alignment zeros/CC/NOPs are not certified free space.')
  # Repeated code bodies are only sharing candidates. A CALL/RET or added JMP
  # can erase the gain, and branch-relative bytes cannot be hashed as semantics.
  signatures=collections.defaultdict(list)
  for z in regions:
   if z['kind']=='active CPU selector':signatures[z['sha256']].append(z['start'])
  repeated=[{'sha256':h,'starts':a,'decision':'Not consolidated: per-operation dispatch would remain and redirecting may add hot-path cycles.'}for h,a in signatures.items()if len(a)>1]
  proto=protos[system].get(name);new=None
  if proto:
   q=Path(proto['output']);new={'path':str(q),'sha256':hashlib.sha256(q.read_bytes()).hexdigest(),'file_size_change':q.stat().st_size-len(b),'initializer_only_CPU_selection':True,'potentially_obsolete_386_only_helpers':'Retained: 486/native and protection-failure routes can still reference old selectors/helpers; no global deletion inferred.'}
   if name=='1394bus.sys':
    # The old generated guard is an exact byte template ending in a taken JMP.
    # All of its direct destinations must bypass the trailing padding.
    targets=[]
    for site in proto['sites']:
     a=site['guard_rva'];h=bytes.fromhex(site['guard_hex']);pad0=a+len(h);pad1=site['native_rva'];ins=list(md.disasm(h,a));assert sum(i.size for i in ins)==len(h)
     assert ins[-1].mnemonic=='jmp'
     for i in ins:
      if i.mnemonic.startswith('j')or i.mnemonic=='call':
       if i.operands[0].type==capstone.x86.X86_OP_IMM:assert not pad0<=i.operands[0].imm<pad1;targets.append(i.operands[0].imm)
     assert p.get_data(pad0,pad1-pad0)==b'\x90'*(pad1-pad0)
    # Search every byte offset for literal RVA/preferred-VA pointers. A zero
    # result supports the closed producer proof, but is not an arbitrary
    # computed-address proof for the whole Windows program.
    literals=[];caves=proto['caves']
    for off in range(len(b)-3):
     value=struct.unpack_from('<I',b,off)[0]
     if any(a<=value<a+size or a<=value-p.OPTIONAL_HEADER.ImageBase<a+size for a,size in caves):literals.append({'file_offset':off,'value':value})
    new.update({'padding_bytes_reused':proto['padding_bytes_reused'],'padding_bytes_available':proto['padding_bytes_available'],'padding_free_after_initialization_code':proto['padding_bytes_available']-proto['padding_bytes_reused'],'native_template_direct_targets_verified':len(targets),'literal_RVA_or_VA_pointer_matches_into_padding':literals,'reference_proof':'Closed producer allocation: new appended guard slots, original generated guard bytes exact, last transfer unconditional, internal targets bypass padding, no exports/base fixups in reused intervals. No claim to solve arbitrary computed addresses across the whole OS.'})
  report={'system':system,'module':name,'format':fmt,'baseline':str(path),'sha256':hashlib.sha256(b).hexdigest(),'regions':regions,'repeated_selectors':repeated,'unclassified':unknown,'R6_prototype':new,'indirect_reference_completeness':False,'global_free_space_is_not_inferred_from_no_known_references':True}
  (O/(system+'-'+name+'.json')).write_text(json.dumps(report,indent=2));reports.append(report)
summary={'modules':len(reports),'modules_with_matching_helper_metadata':sum(bool(r['regions'])for r in reports),'producer_owned_padding_bytes_identified':sum(z['length']for r in reports for z in r['regions']if z['kind']=='reserved selector padding'),'active_selectors_identified':sum(z['kind']=='active CPU selector'for r in reports for z in r['regions']),'R6_BSWAP_padding_reused':1260,'R6_BSWAP_padding_remaining':576,'R6_BSWAP_file_growth':0,'R6_helpers_inlined':6,'R6_operation_path_edges_removed':72,'R6_obsolete_helpers_deleted':0,'R6_shared_helpers_consolidated':0,'R6_executed_NOPs_removed':0,'R6_real_disp0_encoding_bytes_used_in_inline_XADD_and_CAS':6,'limits':'Full indirect reachability is incomplete. Unclassified/possibly obsolete regions are never certified reusable merely because no direct references were found. 72 counts 54 BSWAP hot-jump bypasses plus 18 entry/guard/return edges in six inlined blocks, not 72 instructions removed from the file.'}
(O/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
