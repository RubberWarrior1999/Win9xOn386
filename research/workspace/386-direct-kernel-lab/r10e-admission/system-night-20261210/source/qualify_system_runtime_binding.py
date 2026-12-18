"""New binder controls: explicit CR3, stale signed copies and code identity.
Synthetic RAM is never saved or mistaken for a Windows execution measurement.
"""
from pathlib import Path
import sys,json,struct,datetime,hashlib
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from system_profile_runtime import LinearReader,bind_parent,bind_kernel32,bind_vwin32,record_interpretation
build=json.loads((N/'guest-system-r1/build.json').read_text());uid=bytes.fromhex(build['UID'])
class RAM:
 def __init__(self):self.data=bytearray(32*1024*1024);self.next=0x400000;self.reads=[]
 def read_phys(self,a,n):self.reads.append((a,n));return bytes(self.data[a:a+n])
 def alloc(self):p=self.next;self.next+=4096;assert self.next<len(self.data);return p
 def dword(self,a,v):struct.pack_into('<I',self.data,a,v)
 def map(self,cr3,va,pa=None,user=True):
  off=cr3+4*(va>>22);pde=struct.unpack_from('<I',self.data,off)[0]
  if not pde&1:pt=self.alloc();self.dword(off,pt|7)
  else:pt=pde&0xfffff000
  index=pt+4*((va>>12)&1023);old=struct.unpack_from('<I',self.data,index)[0]
  if pa is None:pa=(old&0xfffff000) if old&1 else self.alloc()
  self.dword(index,pa|(7 if user else 3));return pa
 def put(self,cr3,va,b):
  pos=0
  while pos<len(b):
   pa=self.map(cr3,va);n=min(len(b)-pos,4096-(va&4095));self.data[pa+(va&4095):pa+(va&4095)+n]=b[pos:pos+n]
   pos+=n;va+=n
r=RAM();reader=LinearReader(r);A=0x10000;B=0x20000;C=0x30000;S=build['symbols']['_S'];IDENT=build['symbols']['_identity']
mail=bytearray(4096);mail[:8]=b'W9XPR10\0';mail[0x3c0:0x3d0]=uid
for i,v in [(2,1),(3,2),(5,1),(7,0x12345678),(301,1234),(302,5678),(303,0x81500000)]:struct.pack_into('<I',mail,4*i,v)
for cr3 in [A,B]:r.put(cr3,IDENT,uid)
r.map(A,S,0x200000);r.map(B,S,0x201000);r.data[0x200000:0x201000]=mail;r.data[0x201000:0x202000]=mail
records=[{'id':31,'cr3':A},{'id':31,'cr3':B}]
bound=bind_parent(reader,records,uid,0x200000,bytes(mail),build)
assert bound['accepted']['CR3']==A and len(bound['rejected'])==1
assert not any(C<=a<C+4096 for a,n in r.reads),'wrong/current CR3 was used'
kernel=json.loads((N/'Me11-KERNEL32-live-byte-contract.json').read_text());base=kernel['preferred_image_base']
r.put(A,base+kernel['start_RVA'],bytes.fromhex(kernel['bytes']))
exports=[0x4310,0x4339,0x4360,0x436d,0x43a2]
for i,v in enumerate(exports):struct.pack_into('<I',mail,4*(350+i),base+v)
struct.pack_into('<I',mail,340*4,base)
for i,rv in [(0,0x4326),(1,0x4343),(3,0x4389),(4,0x43ac)]:
 code,_=reader.read(A,base+exports[i],10);slot=struct.unpack_from('<I',code,6)[0]
 struct.pack_into('<I',mail,4*(360+i),slot);struct.pack_into('<I',mail,4*(370+i),base+rv);r.put(A,slot,struct.pack('<I',base+rv))
r.data[0x200000:0x201000]=mail
kbound=bind_kernel32(reader,A,bytes(mail));assert len(kbound['targets'])==13
stock=next(v for v in json.loads((N/'Win32-Interlocked-worker-contracts.json').read_text())['modules'] if v['system']=='me')
obj1=0xc0100000;table=0xc0200000;ddb=obj1+720
blob=bytearray.fromhex('000000005a042a00040a00005657494e3332202000001014000000000000000000000000000000000000000000000000000000003600000000000000')
struct.pack_into('<I',blob,0x18,obj1+1164);struct.pack_into('<I',blob,0x38,table)
r.put(A,ddb,blob);r.put(A,table,struct.pack('<2I',101,0))
for w in stock['workers']:
 ordinal=int(w['ordinal'],16);addr=obj1+w['target'][1]
 r.put(A,table+8*(ordinal+1),struct.pack('<2I',addr,w['DWORD_parameters']))
 r.put(A,addr,bytes.fromhex(''.join(i['bytes'] for i in w['instructions'])))
# A residual/file-cache DDB-looking copy has the same relocated pointer bytes.
# It must fail because its physical address is not the resident linear alias.
r.data[0x220000:0x22003c]=blob
vbound=bind_vwin32(reader,A);assert vbound['accepted']['DDB_linear']==ddb
assert any('resident DDB' in q['reason'] for q in vbound['rejected'])
tests=[{'name':'parent explicit CR3 accepted; identical stale signed copy rejected','pass':True},
 {'name':'current/foreign CR3 not read','pass':True},
 {'name':'exact KERNEL32 region and dispatch slots accepted','pass':True},
 {'name':'live VWIN32 accepted and physical DDB cache copy rejected','pass':True}]
def rejects(name,func):
 try:func()
 except (AssertionError,ValueError) as ex:tests.append({'name':name,'pass':True,'rejection':str(ex)[:400]})
 else:raise AssertionError(('bad case accepted',name))
altered=bytearray(mail);struct.pack_into('<I',altered,340*4,base+65536)
rejects('uncertified fixed-base DLL relocation',lambda:bind_kernel32(reader,A,bytes(altered)))
pa,_=reader.translate(A,base+0x4310);r.data[pa]^=1
rejects('changed live KERNEL32 instruction',lambda:bind_kernel32(reader,A,bytes(mail)));r.data[pa]^=1
pa,_=reader.translate(A,obj1+stock['workers'][0]['target'][1]);r.data[pa]^=1
rejects('changed live worker body',lambda:bind_vwin32(reader,A));r.data[pa]^=1
rejects('stale mailbox physical alias',lambda:bind_parent(reader,[{'id':31,'cr3':B}],uid,0x200000,bytes(mail),build))
rejects('unmapped user virtual address',lambda:reader.read(A,0x70000000,4))
rejects('out-of-RAM physical access',lambda:reader.physical(32*1024*1024-1,4))
cross=bytes(range(32));r.put(A,0x500ff8,cross);assert reader.read(A,0x500ff8,32)[0]==cross
tests.append({'name':'cross-page noncontiguous physical read','pass':True})
r.dword(A+4*(0x60000000>>22),0x83)
rejects('large-page bit rejected by 386 walker contract',lambda:reader.read(A,0x60000000,4))
row={'before':[0]*64,'cr3':A,'fs_base':0x81500000,'returned':1,'return_ms':20,'entry_ms':7};row['before'][7]=0x202
interp=record_interpretation(row);assert interp['IF'] and interp['guest_elapsed_ms_inclusive']==13 and not interp['exclusive_CPU_cycles_known']
tests.append({'name':'IF view correct and inclusive elapsed time not exclusive cycles','pass':True})
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'controls':tests,
 'normal_targets':len(kbound['targets'])+len(vbound['accepted']['targets']),
 'synthetic_RAM_bytes':len(r.data),'RAM_saved':False,'new_VM_or_image':False,
 'Windows_execution_or_timing_claim':False,'new_binary_admission':False}
(N/'system-runtime-binding-qualification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'controls':len(tests),'targets':result['normal_targets'],'all_passed':True}))
