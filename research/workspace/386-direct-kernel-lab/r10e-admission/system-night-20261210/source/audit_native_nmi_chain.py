"""Actual stock NMI registration/handler evidence; no adversarial model admission.
Decode payloads across logical LE pages before matching inline service bytes.
The stock-media scan is not a loaded-module or complete runtime-chain proof.
"""
from pathlib import Path
import sys,json,struct,hashlib,datetime,collections
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(N/'source'),str(D/'xp486-cpuid/tools/python')]
from le_readonly_v2 import LE,modules
import capstone as C
from unicorn import *
from unicorn.x86_const import *
MD=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);MD.detail=True
def sha(b):return hashlib.sha256(b).hexdigest()
def decode(le,o,start,end):
 out=[];pc=start;b=le.buffers[o]
 while pc<end:
  if b[pc:pc+2]==b'\xcd\x20':
   out.append({'offset':pc,'bytes':b[pc:pc+6].hex(),'service':hex(struct.unpack_from('<I',b,pc+2)[0])});pc+=6;continue
  i=next(MD.disasm(b[pc:pc+15],pc),None);assert i
  out.append({'offset':pc,'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str,
   'fixups':[r for key,r in le.fixups.items() if key[0]==o and pc<=key[1]<pc+i.size]})
  pc+=i.size
 assert pc==end;return out
def payloads(raw):
 h=struct.unpack_from('<I',raw,60)[0];sig=raw[h:h+2]
 if sig!=b'LE':raise ValueError(('not standalone LE',sig.hex()))
 u=lambda a:struct.unpack_from('<I',raw,h+a)[0]
 ps=u(0x28);assert 0<ps<=65536;ot=h+u(0x40);pt=h+u(0x48);dp=u(0x80)
 out=[]
 for j in range(u(0x44)):
  size,base,flags,page,np,_=struct.unpack_from('<6I',raw,ot+24*j);assert size<8_000_000
  b=bytearray()
  for k in range(np):
   p=pt+4*(page-1+k);pn=int.from_bytes(raw[p:p+3],'big');kind=raw[p+3];n=min(ps,max(0,size-k*ps))
   if kind==0:
    assert pn;at=dp+(pn-1)*ps;chunk=raw[at:at+n];assert len(chunk)==n
   elif kind in [2,3]:chunk=bytes(n)
   else:raise ValueError(('unsupported page kind',kind))
   b.extend(chunk)
  assert len(b)<=size;b.extend(bytes(size-len(b)));out.append((j+1,flags,bytes(b)))
 return out

index=json.loads((N/'core-LE-qualified-index.json').read_text());qualified={}
for r in index['qualified_modules']:
 g=json.loads(Path(r['path']).read_text());qualified[r['system'],r['name']]=g
scan=[];skips=[];total=0
for system in ['98fe','98se','me']:
 for path in sorted((P/'full-audit/stock'/system).glob('*/*.vxd')):
  total+=1;raw=path.read_bytes()
  try:objects=payloads(raw)
  except (ValueError,AssertionError,struct.error) as ex:
   skips.append({'system':system,'path':str(path),'SHA256':sha(raw),'reason':str(ex)});continue
  for o,flags,b in objects:
   if not(flags&4 and flags&0x2000):continue
   for ordinal,role in [(0x17,'immediate NMI handler setter'),(0x18,'deferred NMI event registration')]:
    pattern=b'\xcd\x20'+struct.pack('<I',0x10000+ordinal);a=b.find(pattern)
    while a>=0:
     g=qualified.get((system,path.name),{});rooted=any(r['object']==o and int(r['offset'],16)==a and r['device']==1 and r['ordinal']==ordinal for r in g.get('inline_services',[]))
     le=LE(raw);assert le.buffers[o]==b
     target=le.target(o,a-4) if a>=5 and b[a-5]==0xbe else None
     scan.append({'system':system,'module':path.name,'source':str(path),'source_SHA256':sha(raw),
      'object':o,'offset':a,'role':role,'rooted_in_existing_core_CFG':rooted,
      'candidate_only_if_not_rooted':not rooted,'ESI_immediate_fixup_when_adjacent':target,
      'context_bytes':b[max(0,a-12):a+7].hex(),'loaded_or_executed_not_inferred':True})
     a=b.find(pattern,a+1)

parity=[];vmm=[]
for system in ['98fe','98se','me']:
 meta=qualified[system,'parity.vxd'];raw=Path(meta['source']).read_bytes();le=LE(raw)
 hooks=[r for r in scan if r['system']==system and r['module']=='parity.vxd' and r['role'].startswith('immediate')]
 assert len(hooks)==1 and hooks[0]['rooted_in_existing_core_CFG']
 handler=tuple(hooks[0]['ESI_immediate_fixup_when_adjacent']);o,a=handler;b=bytearray(le.buffers[o])
 # Relocate only this tiny isolated handler; all internal32-bit fields resolved.
 for r in le.records:
  if r['source'][0]!=o:continue
  off=r['source'][1]
  if not(a<=off<len(b)):continue
  assert r['source_type']==7 and r['target'] and r['additive'] is None
  to,ta=r['target'];struct.pack_into('<I',b,off,(0x100000 if to==o else 0x200000)+ta)
 first_test=next(i for i in MD.disasm(bytes(b[a:]),a) if i.mnemonic=='test' and i.op_str=='dword ptr [0x100054], 0x40000')
 machine_cell=0x100000+0x54;chain_cell=0x100000+0x50
 # Offsets54/50 and source bytes are explicitly validated instead of assumed
 # from another system's source hash.
 assert first_test.address==0x7e and a==0x63
 assert any(r['target']==(o,0x50) for r in le.records)
 cases=[]
 for name,info,port61,port90,normal in [
  ('unclaimed ordinary NMI',0,[0,0],0,True),('transient parity cleared',0,[0x80,0],0,True),
  ('PS2 secondary source clears',0x40000,[0,0],0x40,True),
  ('PS2 no error',0x40000,[0,0],0,True),
  ('persistent parity fatal',0,[0x80,0x80],0,False),
  ('PS2 channel error fatal',0x40000,[0,0],0x20,False)]:
  u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0x100000,0x1000);u.mem_write(0x100000,bytes(b))
  u.mem_map(0x200000,0x1000);u.mem_write(0x200000,le.buffers[2])
  u.mem_map(0x300000,0x1000);u.mem_map(0x400000,0x2000);stack=0x401000
  u.mem_write(machine_cell,struct.pack('<I',info));u.mem_write(chain_cell,struct.pack('<I',0x300000))
  u.reg_write(UC_X86_REG_ESP,stack);u.reg_write(UC_X86_REG_EAX,0x12345678);u.reg_write(UC_X86_REG_EFLAGS,2)
  reads=[];outputs=[];writes=[];stopped=[]
  def inp(uc,p,size,user):
   if p==0x61:
    value=port61[min(sum(x[0]==p for x in reads),len(port61)-1)]
   elif p==0x90:value=port90
   else:value=0
   reads.append((p,value));return value
  def out(uc,p,size,value,user):outputs.append((p,value))
  def memwrite(uc,access,address,size,value,user):writes.append((address,size,value))
  def code(uc,pc,size,user):
   # Stop before the fatal path's VMM service: do not execute/repair it.
   if pc==0x1000f5:stopped.append('fatal branch before services');uc.emu_stop()
  u.hook_add(UC_HOOK_INSN,inp,None,1,0,UC_X86_INS_IN);u.hook_add(UC_HOOK_INSN,out,None,1,0,UC_X86_INS_OUT)
  u.hook_add(UC_HOOK_MEM_WRITE,memwrite);u.hook_add(UC_HOOK_CODE,code)
  u.emu_start(0x100000+a,0x300000,count=128)
  returned=u.reg_read(UC_X86_REG_EIP)==0x300000;assert returned==normal
  assert all(addr==stack-4 and width==4 for addr,width,value in writes)
  if normal:assert u.reg_read(UC_X86_REG_EAX)==0x12345678 and u.reg_read(UC_X86_REG_ESP)==stack
  cases.append({'case':name,'chained':returned,'fatal_preserved':bool(stopped),'RAM_writes':writes,
    'I_O_reads':reads,'I_O_writes':outputs,'external_target_RAM_writes':0})
 parity.append({'system':system,'source_SHA256':sha(raw),'handler':handler,
   'handler_bytes_SHA256':sha(le.buffers[o][a:]),'cases':cases,
   'closed':'This exact PARITY handler has no non-stack RAM write on its nonfatal path; it chains to the saved predecessor. Fatal paths were preserved, not emulated as successes.',
   'saved_previous_handler_live_identity_closed':False,'actual_host_NMI_test':False})
 meta=qualified[system,'VMM'];w=Path(meta['source']).read_bytes();vl=LE(w,dict(modules(w))['VMM']);so,sa=vl.ddb_info()['service_table']
 services={str(k):vl.target(so,sa+4*k) for k in [0x16,0x17,0x18]};go,ga=services['22'];setter=services['23']
 assert vl.at(go,ga,2)==bytes.fromhex('8b35') and vl.at(setter[0],setter[1],2)==bytes.fromhex('8935')
 cell=vl.target(go,ga+2);assert cell==vl.target(setter[0],setter[1]+2)
 default=vl.target(*cell);assert vl.at(*default,1)==b'\xc3'
 pointer_refs=[r for r in vl.records if r['target']==cell]
 vmm.append({'system':system,'source_SHA256':sha(w),'services':services,
   'immediate_handler_cell':cell,'initial_default_handler':default,'default_is_RET':True,
   'all_internal_fixup_references_to_cell':pointer_refs,
   'setter_bytes':vl.at(*setter,7).hex(),'getter_bytes':vl.at(go,ga,7).hex(),
   'runtime_head_and_full_chain_not_certified':True})

result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stock_VXD_files_considered':total,
 'format_skips':skips,'service_matches':scan,'PARITY_local_handlers':parity,'VMM_NMI_services':vmm,
 'historical_primary_design_reference':'https://www.pcjs.org/documents/books/mspl13/win/w3ddkvxd/',
 'reference_scope':'Historical DDK distinguishes immediate handlers from event callbacks and restricts immediate accesses. It is guidance, not a complete Me runtime certificate.',
 'retained_negative_models':str(P/'r10b-sign-hybrid-audit/kernel-contracts.json'),
 'NMI_writers_to_six_KS_NIC_targets_excluded_globally':False,
 'remaining':['live head/predecessor/event list and installed dynamic/private hooks',
  'Ring0 NMI return/scheduling paths and actual target allocation/alias domains',
  'page faults/residency, ISR/DMA writers and kernel primitive recovery contracts'],
 'new_binary_admissions':0,'Windows_or_ISO_modified':False}
(N/'NMI-native-chain-evidence.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'stock_files':total,'matches':len(scan),'format_skips':len(skips),
 'PARITY_cases':sum(len(r['cases']) for r in parity),'six_kernel_candidates_admitted':0}))
