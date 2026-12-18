"""Extend existing IOS local endpoint proof to incoming RF=0/1, not #DB traces."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P/'r10-performance-integration/tools/python'),str(P.parent/'xp486-cpuid/tools/python')]
import z3 as Z,capstone as C
Z.set_param('memory_max_size',512)
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
parent=json.loads((N/'IOS-FLAGS-local-contract.json').read_text());site=parent['sites'][0]
F=Z.BitVec('IOS_RF_input_FLAGS',32);SP=Z.BitVec('IOS_RF_input_ESP',32)
R={r:Z.BitVec('IOS_RF_input_'+r,32) for r in ['eax','ebx','ecx','edx','esi','edi','ebp']};R['esp']=SP
M=Z.Array('IOS_RF_memory',Z.BitVecSort(32),Z.BitVecSort(8))
valid=Z.And((F&~0x17fd7)==0,(F&2)==2,Z.UGE(SP,Z.BitVecVal(4,32)))
def store(m,a,v):
 for j in range(4):m=Z.Store(m,a+j,Z.Extract(8*j+7,8*j,v))
 return m
def load(m,a):return Z.Concat(*[Z.Select(m,a+j) for j in [3,2,1,0]])
def execute(raw,mode):
 r=dict(R);f=F;m=M
 for i in md.disasm(bytes.fromhex(raw),0):
  if i.mnemonic=='pushfd':r['esp']-=4;m=store(m,r['esp'],f&~0x30000)
  elif i.mnemonic=='mov':
   a,b=i.operands;assert a.type==C.x86.X86_OP_REG and a.size==4 and i.reg_name(a.reg)=='eax' and b.imm==1;r['eax']=Z.BitVecVal(1,32)
  elif i.mnemonic=='lea':
   a,b=i.operands;assert a.size==4 and b.type==C.x86.X86_OP_MEM and not b.mem.base and not b.mem.index and b.mem.disp==1;r['eax']=Z.BitVecVal(1,32)
  elif i.mnemonic=='popfd':
   image=load(m,r['esp']);r['esp']+=4;f=(f&~0x7fd5)|(image&0x7fd5)
   if mode=='load_RF':f=(f&~0x10000)|(image&0x10000)
   elif mode=='clear_RF':f&=~0x10000
   else:assert mode=='preserve_RF'
  else:raise AssertionError(i.mnemonic)
  # Every regular successful instruction in these blocks clears RF. POPFD's
  # historical wording is handled by three explicit models; RF is already zero
  # from the preceding MOV, so the endpoint does not depend on that distinction.
  if i.mnemonic!='popfd':f&=~0x10000
 return r,f,m
queries=[]
def query(name,bad,want):
 s=Z.Solver();s.set(timeout=10000);s.add(valid,bad);result=str(s.check());assert result==want
 p=N/('IOS-RF-'+name+'.smt2');assert not p.exists();p.write_text(s.to_smt2(),newline='\n')
 queries.append(dict(name=name,result=result,query=p.name,SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),counterexample=str(s.model()) if result=='sat' else None))
for mode in ['preserve_RF','load_RF','clear_RF']:
 a,af,am=execute(site['original'],mode)
 for label,key in [('exact7','exact_size_alternative'),('compact5','compact_alternative')]:
  b,bf,bm=execute(site[key],mode)
  query(mode+'-'+label+'-endpoint',Z.Or(af!=bf,af!=(F&~0x10000),*[a[r]!=b[r] for r in R]),'unsat')
  address=Z.BitVec('IOS_RF_live_address_'+mode+'_'+label,32)
  live=Z.Or(Z.ULT(address,SP-4),Z.UGE(address,SP))
  query(mode+'-'+label+'-live-memory',Z.And(live,Z.Select(am,address)!=Z.Select(bm,address)),'unsat')
a,af,am=execute(site['original'],'preserve_RF');b,bf,bm=execute(site['exact_size_alternative'],'preserve_RF')
query('private-residue-remains-observable',Z.And((F&0x10000)!=0,load(am,SP-4)!=load(bm,SP-4)),'sat')
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),systems=[x['system'] for x in parent['sites']],
 actual_active_ISO_sites_identity_reference='Active-ISO-IOS-identity-and-FLAGS-sites.json',queries=queries,
 UNSAT=sum(x['result']=='unsat' for x in queries),SAT=sum(x['result']=='sat' for x in queries),
 result='Local normal endpoints also agree for incoming RF=1: RF ends zero, other modeled FLAGS/GPR and live memory agree. Dead private stack residue remains different.',
 assumptions=['Protected-mode Ring0 386 FLAGS domain, VM=0','Successful ordinary private stack accesses and immutable instruction bytes','No asynchronous mutation or exception handler during the block'],
 not_proven=['Native RF behavior of linked 86Box CPU model','TF/#DB event sequence, DR6/DR7 behavior, intermediate faults or Windows recovery',
 'Global code entries/readers and kernel stack lifetime','Per-CPU initialization selector and profitability'],
 references=['https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf#page=201',
 'https://www.ardent-tool.com/CPU/docs/Intel/386/manuals/prref386/POPF.htm'],
 historical_POPFD_distinction_does_not_change_this_endpoint=True,admitted=False,Windows_disks_ISOs_modified=False)
p=N/'IOS-RF-expanded-local-endpoint-proof.json';assert not p.exists();p.write_text(json.dumps(out,indent=2));print(json.dumps({'UNSAT':out['UNSAT'],'SAT':out['SAT'],'native_debugger_certificate':False}))
