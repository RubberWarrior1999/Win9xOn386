"""Local offline composition of 386 Interlocked paths. No Windows files written.
Launch via python -B compose.py. All synthetic GDT, object bases, callback
registration state, far callback and non-pending return branch inputs are explicit cuts.
"""
from pathlib import Path
import hashlib,sys,json,struct,datetime
O=Path(__file__).resolve().parent;N=O.parent.parent/'system-night-20261210';P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
import unicorn as U,pefile
from unicorn.x86_const import *
from le_readonly_v2 import LE,modules
read=lambda n:json.loads((N/n).read_text(encoding='utf8'))
pack=lambda *x:struct.pack('<'+'I'*len(x),*x)
rd=lambda u,a:int.from_bytes(u.mem_read(a,4),'little')
W=lambda u,a,*x:u.mem_write(a,pack(*x))
h=lambda x:hashlib.sha256(x).hexdigest()
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
EFLAGS=UC_X86_REG_EFLAGS;EIP=UC_X86_REG_EIP;ESP=REG[4]
R=lambda u:[u.reg_read(r) for r in REG]
GDT=0x10000;V=0x100000;D=0x200000;W32=0x300000;TAB=0x400000
THREAD=0x510000;VM=0x512000;PMTABLE=0x520000;CB=0x206;KSP=0x530800;F=0x540800
BASE16=0x600000;USP=0x608000;DATA=0x700100;RET=0x800080
reg0=[0x11223344,0x778899aa,0xf0f0f0f0,0xdeadbef0,USP,0x45678901,0x88888888,0x12345670]
def desc(base,lim,ac,fl):return struct.pack('<HHBBBB',lim&65535,base&65535,(base>>16)&255,ac,(lim>>16&15)|fl,base>>24)
def bind(i):
 g=read('Win32-gateway-contract.json')['systems'][i];system=g['system']
 w=read('Win32-Interlocked-worker-contracts.json')['modules'][i];iso=read('KERNEL32-active-ISO-native-route-review.json')['modules'][i]
 init=read('Interlocked-init-selector-contract.json')['modules'][i]
 assert w['system']==iso['system']==init['system']==system
 raw=Path(g['source']).read_bytes();wr=Path(w['source']).read_bytes();kr=Path(iso['payload_content_reference']).read_bytes()
 assert h(raw)==g['source_sha256'] and h(wr)==w['source_sha256'] and h(kr)==iso['payload_SHA256']
 v=LE(raw,dict(modules(raw))['VMM']);win=LE(wr);pe=pefile.PE(data=kr)
 base=pe.OPTIONAL_HEADER.ImageBase;mm=pe.get_memory_mapped_image()
 names={q.name.decode():q.address for q in pe.DIRECTORY_ENTRY_EXPORT.symbols if q.name and q.name.startswith(b'Interlocked')}
 assert len(names)==5
 for p in init['pointers']:assert struct.unpack_from('<I',mm,p['pointer_RVA'])[0]==p['initial_slow_VA']
 assert mm[0x13d4:0x13de]==bytes.fromhex('8b4424048f04242eff1d')
 go,ga=g['callback_gateway'];do,da=g['Win32_dispatcher'];assert go==1 and do!=1
 for obj,le in [(go,v),(do,v),(1,win)]:assert le.objects[obj-1]['flags']&0x2000
 po,pa=g['provider_table'];co,ca=g['callback_table_pointer_cell'];assert po==co==1
 to,ta=w['Win32_registration']['table'];reg=w['Win32_registration']
 assert win.target(reg['object'],int(reg['offset'],16)-9)==(to,ta)
 assert int.from_bytes(win.at(to,ta,4),'little')==reg['count']==101
 patches=[];ptrs={};relocs=[]
 for q in ['gateway_code','dispatcher_body']:
  obj=go if q=='gateway_code' else do;addr=V if obj==go else D
  for ins in g[q]:
   rawb=bytes.fromhex(ins['bytes']);off=ins['offset']
   assert v.at(obj,off,len(rawb))==rawb
   patches.append((addr+off,rawb))
   for fx in ins['fixups']:
    src=tuple(fx['source']);a,b=fx['target']
    assert src[0]==obj and v.target(*src)==(a,b) and a==1 and fx['width']==4 and fx['additive'] is None
    value=(V+b)&0xffffffff
    if ins['asm'].startswith(('jmp dword ptr [eax*4','mov edx, dword ptr [eax*4')):
     value=(value+PMTABLE-(V+ca))&0xffffffff
     assert value==PMTABLE-0x800+(4 if ins['asm'].startswith('mov') else 0)
    elif ins['asm'].startswith('mov ebx,'):ptrs['vm']=value
    elif ins['asm'].startswith('push '):ptrs['ret']=value
    else:assert value==V+pa
    relocs.append((addr+src[1],value))
 assert len(relocs)==5 and len(ptrs)==2
 ra=ptrs['ret']-V
 rc=v.at(1,ra,0x4e)
 assert rc[0]==rc[0x30]==0x3d and rc[0xe]==0xfa and rc[-5:]==bytes.fromhex('6183c404cf')
 patches.append((V+ra,rc))
 refs=[fx for (o,x),fx in v.fixups.items() if o==1 and ra<=x<ra+len(rc)]
 assert len(refs)==4
 for fx in refs:
  src=fx['source'][1];off=src-ra;ret_to,ta2=fx['target']
  assert fx['width']==4 and fx['additive'] is None
  if fx['source_type']==8:
   assert off in (1,0x31) and ret_to not in (1,do)
   value=(0x900000+ta2-(V+src+4))&0xffffffff
  else:
   assert fx['source_type']==7 and ret_to==1 and off in (7,0x13)
   value=V+ta2;ptrs['thread' if off==7 else 'pending']=value
  relocs.append((V+src,value))
 ptrs['iret']=V+ra+0x4d
 targets={}
 for worker in w['workers']:
  ordinal=int(worker['ordinal'],16);o,a=worker['target'];assert o==1
  assert win.target(to,ta+8*(ordinal+1))==(o,a)
  code=b''.join(bytes.fromhex(k['bytes']) for k in worker['instructions'])
  assert win.at(o,a,len(code))==code and not any((o,vv) in win.fields for vv in range(a,a+len(code)))
  targets[ordinal]=W32+a;patches.append((W32+a,code))
 for j,name in enumerate(['compaction','exact32']):
  c=read('Win32-compare-'+name+'-local-proof.json')['modules'][i]
  assert c['source_SHA256']==h(wr) and int(c['offset'],16)+W32==targets[0x5a]
  assert bytes.fromhex(c['original_bytes'])==win.at(1,targets[0x5a]-W32,32)
  ptrs[name]=bytes.fromhex(c['compact_bytes'])
 return dict(system=system,sha=[h(kr),h(raw),h(wr)],patches=patches,relocs=relocs,ptrs=ptrs,targets=targets,regs=(V+ga,D+da,V+pa,TAB+ta),tab=win.at(to,ta,8*102),names=names,base=base,mm=mm)
def setup(b,variant):
 u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);base=b['base'];mm=b['mm']
 for start,size in [(GDT,0x1000),(V,0x30000),(D,0x10000),(W32,0x10000),(TAB,0x10000),(THREAD,0x40000),(BASE16,0x10000),(DATA&-4096,0x1000),(RET&-4096,0x1000),(base,(len(mm)+4095)&-4096)]:u.mem_map(start,size)
 u.mem_write(base,mm)
 for addr,data in b['patches']:u.mem_write(addr,data)
 for addr,x in b['relocs']:W(u,addr,x)
 if variant!='original':u.mem_write(b['targets'][0x5a],b['ptrs'][variant])
 gate,dispatcher,prov,tab=b['regs']
 W(u,b['ptrs']['vm'],VM);W(u,VM-0x24,THREAD);W(u,THREAD+0x4c,KSP)
 W(u,b['ptrs']['thread'],THREAD);W(u,b['ptrs']['pending'],0);W(u,THREAD+0x14,VM)
 W(u,VM,0);u.mem_write(VM-0x6b,bytes([255]))
 W(u,PMTABLE+4*(CB-512),dispatcher,0x11223344);W(u,prov+4*0x2a,tab)
 u.mem_write(tab,b['tab'])
 for ordinal,t in b['targets'].items():W(u,tab+8*(ordinal+1),t)
 for off,acc in [(8,0x9b),(0x30,0x93),(0x38,0xfb),(0x48,0xf3),(0x50,0xfb),(0x78,0x93)]:u.mem_write(GDT+off,desc(0,0xfffff,acc,0xc0))
 u.mem_write(GDT+0x58,desc(BASE16,0xffff,0xf3,0))
 u.reg_write(UC_X86_REG_GDTR,(0,GDT,0xff,0));u.reg_write(UC_X86_REG_CS,8)
 for r in [UC_X86_REG_SS,UC_X86_REG_DS,UC_X86_REG_ES]:u.reg_write(r,0x30)
 return u
def run(b,op,v,other,cmp,variant='original',small=False,flags=0xad7,hook=None,arm=None):
 u=setup(b,variant);base=b['base'];gate,dispatcher,prov,tab=b['regs'];trace=[]
 def step(u,a,n,d):trace.append(a)
 u.hook_add(U.UC_HOOK_CODE,step)
 args={'Increment':[DATA],'Decrement':[DATA],'CompareExchange':[DATA,other,cmp],'ExchangeAdd':[DATA,other],'Exchange':[DATA,other]}[op]
 ordn={'Increment':89,'Decrement':89,'CompareExchange':90,'ExchangeAdd':91,'Exchange':None}[op]
 W(u,USP,RET,*args);W(u,DATA,v)
 for r,val in zip(REG,reg0):u.reg_write(r,val)
 u.reg_write(EFLAGS,flags)
 def go(start,end,n=160):
  try:u.emu_start(start,end,count=n)
  except U.UcError as ex:raise RuntimeError((b['system'],op,hex(u.reg_read(EIP)),list(map(hex,R(u))),list(map(hex,trace[-8:])),str(ex)))
  assert u.reg_read(EIP)==end,(hex(u.reg_read(EIP)),hex(end))
 go(base+b['names']['Interlocked'+op],base+0x13db if ordn else RET)
 worker_flags=0;frame=None;worker_state=None;pf=[]
 if ordn:
  assert u.reg_read(REG[0])==0x2a0000+ordn and rd(u,DATA)==v
  # Far PM callback transition model. Preserve actual client arguments and near return from KERNEL32.
  sp=u.reg_read(ESP);continuation=rd(u,sp);assert bytes(u.mem_read(continuation,1))==b'\xc2'
  clientflags=u.reg_read(EFLAGS);W(u,sp-8,base+0x13e2,0x53)
  ss=0x5b if small else 0x4b;save_sp=(0xdead0000 | ((sp-8)&65535)) if small else sp-8
  W(u,F+36,CB+2,0x3b,clientflags,save_sp,ss)
  u.reg_write(ESP,F+36);u.reg_write(EFLAGS,clientflags&~0x200)
  target=b['targets'][ordn]
  if arm:arm(u,b,target,trace)
  go(gate,target)
  assert (dispatcher+0x12 in trace)==small
  assert rd(u,THREAD+0x4c)==F and rd(u,F+0x24)==continuation and rd(u,F+0x28)&65535==0x53
  assert rd(u,F+0x30)==(USP-BASE16 if small else USP)
  assert u.reg_read(UC_X86_REG_DS)==0x30 and u.reg_read(EFLAGS)&0x600==0x200
  assert rd(u,u.reg_read(ESP)+4)==F and rd(u,u.reg_read(ESP)+8)==VM
  before=bytes(u.mem_read(F,72))
  if hook:pf=hook(u,b,target,trace)
  go(u.reg_read(EIP),b['ptrs']['ret'])
  after=bytes(u.mem_read(F,72));assert before[:28]+before[32:]==after[:28]+after[32:]
  assert u.reg_read(ESP)==KSP
  worker_state=R(u);worker_flags=u.reg_read(EFLAGS);frame=h(after)
  # Execute the fast, zero-pending branch. The two relocated 3D slots are
  # disk-state CMPs here, with a separate dynamic-code caveat.
  go(b['ptrs']['ret'],b['ptrs']['iret'])
  assert u.reg_read(ESP)==F+36 and rd(u,THREAD+0x4c)==KSP
  assert not u.reg_read(EFLAGS)&0x200
  assert rd(u,F+0x2c)==clientflags|0x3000
  go(b['ptrs']['iret'],continuation)
  assert u.reg_read(UC_X86_REG_CS)==0x53 and u.reg_read(UC_X86_REG_SS)==ss
  stackmask=0xffff if small else 0xffffffff
  assert u.reg_read(ESP)&stackmask==USP&stackmask
  restored_esp=u.reg_read(ESP)
  go(continuation,RET)
 final=R(u);assert final[3]==reg0[3] and final[5:]==reg0[5:] and final[4]==(restored_esp if ordn else USP)+4*(1+len(args))
 return dict(ret=final[0],mem=rd(u,DATA),GPR=final,flags=u.reg_read(EFLAGS),worker=worker_state,worker_flags=worker_flags,frame=frame,events=pf),trace
if __name__=='__main__':
 for i in range(3):
  b=bind(i)
  for small in [False,True]:
   print(b['system'],small,run(b,'CompareExchange',3,0xffff,3,small=small)[0])
