from pathlib import Path
import collections, hashlib, json, re, struct, sys, time
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab'/'full-audit';O.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(R/'386-cpu-identification-audit/iso-update'),str(R/'xp486-cpuid/tools/python')]
from microsoft_fdi import extract
import pefile,capstone
sha=lambda b:hashlib.sha256(b).hexdigest()
needle=re.compile(rb'\x0f[\xc8-\xcf\xc0\xc1\xb0\xb1]')
SOURCES={'98fe':R/'386-cpuid-dispatch/stock/98fe','98se':R/'win98se-386-audit/original/WIN98','me':R/'winme-386-audit/original/WIN9X'}

def cabnames(b):
 if b[:4]!=b'MSCF':raise ValueError('Not an MSCF cabinet: '+b[:16].hex())
 at=struct.unpack_from('<I',b,16)[0];rows=[]
 for _ in range(struct.unpack_from('<H',b,28)[0]):
  size,off,folder,date,tm,attrs=struct.unpack_from('<II4H',b,at);end=b.index(0,at+16)
  rows.append({'name':b[at+16:end].decode('cp1252'),'size':size,'folder':folder});at=end+1
 return rows

def extract_system(system,root):
 out=O/'stock'/system;out.mkdir(parents=True,exist_ok=True);catalog=[];reports=[]
 cabs=sorted(p for p in root.iterdir()if p.suffix.lower()=='.cab')
 for ix,cab in enumerate(cabs):
  raw=cab.read_bytes()
  try:rows=cabnames(raw)
  except Exception as e:
   report={'cab':str(cab),'error':str(e)}
   if bytes.fromhex('06092a864886f70d010702')in raw[:32]:report['excluded_format']='ASN.1 SignedData container, not an MSCF cabinet'
   reports.append(report);continue
  names=[x['name']for x in rows if Path(x['name']).name==x['name'] and x['folder']not in [0xfffd,0xffff]]
  target=out/cab.stem;target.mkdir(exist_ok=True);cache=target/'_FDI.json'
  if cache.exists() and (res:=json.loads(cache.read_text())).get('cab_sha256')==sha(raw) and all((target/x['name']).exists()for x in res['extracted']):pass
  else:
   res=extract(cab,target,names)
   cache.write_text(json.dumps(res,indent=2))
  reports.append({'cab':str(cab),'names_requested':len(names),'extracted':len(res['extracted']),
                  'success':res['Microsoft_FDICopy_success'],'errors':res['callback_errors'],'ERF':res['ERF']})
  for member in res['extracted']:
   p=target/member['name']
   with p.open('rb')as f:head=f.read(64)
   if head.startswith(b'MZ'):catalog.append({'system':system,'source_cab':str(cab),'path':str(p),**member})
  if ix%8==0 or ix==len(cabs)-1:print(system,'cabinets',ix+1,'/',len(cabs),'MZ instances',len(catalog),flush=True)
 for p in root.iterdir():
  if p.is_file() and p.suffix.lower()!='.cab':
   raw=p.read_bytes()
   if raw.startswith(b'MZ'):catalog.append({'system':system,'source_cab':None,'path':str(p),'name':p.name,'bytes':len(raw),'sha256':sha(raw)})
 return catalog,reports

def leblocks(b,le,label):
 u=lambda at:struct.unpack_from('<I',b,le+at)[0]
 ps=u(0x28);assert 0<ps<=65536
 for idx in range(u(0x44)):
  size,base,flags,page,np,_=struct.unpack_from('<6I',b,le+u(0x40)+idx*24)
  if not flags&4:continue
  buf=bytearray();complete=True
  for j in range(np):
   m=le+u(0x48)+(page-1+j)*4;pn=int.from_bytes(b[m:m+3],'big');typ=b[m+3]
   if typ==3 or not pn:buf.extend(bytes(ps))
   elif typ==0:
    a=u(0x80)+(pn-1)*ps;buf.extend(b[a:a+ps].ljust(ps,b'\0'))
   else:complete=False;break
  if complete:yield label+'/object'+str(idx+1),0,bytes(buf[:size]),32 if flags&0x2000 else 16

def blocks(b):
 if len(b)<64:return 'DOS',[]
 h=struct.unpack_from('<I',b,60)[0];fmt=b[h:h+2];out=[]
 if fmt==b'PE':
  p=pefile.PE(data=b)
  for s in p.sections:
   if s.Characteristics&0x20000000:out.append((s.Name.strip(b'\0').decode('ascii','replace'),s.VirtualAddress,s.get_data()[:s.Misc_VirtualSize],32))
 elif fmt==b'LE':out=list(leblocks(b,h,'LE'))
 elif fmt==b'NE':
  shift=struct.unpack_from('<H',b,h+0x32)[0];table=h+struct.unpack_from('<H',b,h+0x22)[0]
  for j in range(struct.unpack_from('<H',b,h+0x1c)[0]):
   off,size,flags,alloc=struct.unpack_from('<4H',b,table+8*j)
   if off and not flags&1:out.append(('segment'+str(j+1),0,b[off<<shift:(off<<shift)+(size or 65536)],32 if flags&0x2000 else 16))
 elif fmt==b'W3':
  for j in range(struct.unpack_from('<H',b,h+4)[0]):
   at=h+16+j*16;n=b[at:at+8].strip().decode('ascii','replace');le=struct.unpack_from('<I',b,at+8)[0]
   if b[le:le+2]==b'LE':out.extend(leblocks(b,le,n))
 return fmt.decode('ascii','replace'),out

def scan(row):
 b=Path(row['path']).read_bytes();assert sha(b)==row['sha256']
 fmt,bs=blocks(b);sites=[];scanned_bytes=0;insn_count=0
 for label,base,buf,mode in bs:
  scanned_bytes+=len(buf)
  if not needle.search(buf):continue
  md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32 if mode==32 else capstone.CS_MODE_16);md.skipdata=True
  context=collections.deque(maxlen=5);pending=[]
  for address,size,mnemonic,ops in md.disasm_lite(buf,base):
   insn_count+=1;item={'address':hex(address),'instruction':mnemonic+' '+ops,'bytes':buf[address-base:address-base+size].hex()}
   for site in pending:site['following'].append(item)
   pending=[s for s in pending if len(s['following'])<8]
   if mnemonic in ['bswap','cmpxchg','lock cmpxchg','xadd','lock xadd']:
    site={'block':label,'mode':mode,**item,'prior':list(context),'following':[],'status':'candidate; instruction boundary/reachability not independently proved'}
    sites.append(site);pending.append(site)
   context.append(item)
 return {**row,'format':fmt,'code_blocks':len(bs),'code_bytes':scanned_bytes,'decoded_instructions_in_candidate_blocks':insn_count,'sites':sites}

all_rows=[];cab_reports=[];catalog=[]
for system,root in SOURCES.items():
 cat,reps=extract_system(system,root);catalog+=cat;cab_reports+=reps
 (O/'extraction.json').write_text(json.dumps({'catalog':catalog,'cabinets':cab_reports},indent=2))
 unique={}
 for row in cat:unique.setdefault(row['sha256'],row)
 print(system,'scanning unique MZ files',len(unique),flush=True)
 for ix,row in enumerate(unique.values()):
  try:result=scan(row)
  except Exception as e:result={**row,'error':repr(e),'sites':[]}
  all_rows.append(result)
  if ix%40==0:print(system,'scan',ix+1,'/',len(unique),flush=True)
 (O/'instruction-candidates.json').write_text(json.dumps(all_rows,indent=2))
 print(system,'candidate sites',sum(len(x['sites'])for x in all_rows if x['system']==system),flush=True)
summary=[]
for system in SOURCES:
 rs=[x for x in all_rows if x['system']==system];cs=[x for x in cab_reports if str(SOURCES[system]) in x['cab']]
 summary.append({'system':system,'cabinet_count':len(cs),'failed_cabinets':[x for x in cs if not x.get('success')and not x.get('excluded_format')],
                 'non_cabinet_containers':[x for x in cs if x.get('excluded_format')],
                 'MZ_instances':sum(x['system']==system for x in catalog),'unique_MZ_files':len(rs),
                 'formats':dict(collections.Counter(x.get('format','error')for x in rs)),
                 'scan_errors':[{'path':x['path'],'error':x['error']}for x in rs if 'error'in x],
                 'candidate_counts':dict(collections.Counter(s['instruction'].split()[1]if s['instruction'].startswith('lock ')else s['instruction'].split()[0]for x in rs for s in x['sites'])),
                 'scope':'All flat member starts in top-level distribution CAB files plus direct MZ files in source directories. Continued files are extracted from their starting cabinet. Nested cabinets, compressed W4 and runtime-generated installed containers require separate handling. Candidate opcode decoding is not proof of executed instructions.'})
(O/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2),flush=True)
