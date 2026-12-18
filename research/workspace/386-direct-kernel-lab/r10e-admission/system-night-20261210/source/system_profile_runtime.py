"""Read-only runtime binding helpers. Importing this module never opens a VM.

Every translation uses the explicitly certified CR3, never the emulator's
currently scheduled process. Physical/code cache copies are rejected by their
live linear mapping, DDB pointers, service table and exact worker bytes.
"""
from pathlib import Path
import struct,json,hashlib
N=Path(__file__).resolve().parents[1]
def u32(b,a=0):return struct.unpack_from('<I',b,a)[0]

class LinearReader:
 def __init__(self,backend,ram_bytes=32*1024*1024):self.b=backend;self.ram=ram_bytes
 def physical(self,a,n):
  assert 0<=a and 0<n<=65536 and a+n<=self.ram,('physical RAM bounds',a,n)
  b=self.b.read_phys(a,n);assert len(b)==n;return b
 def translate(self,cr3,va):
  assert cr3&0xfff==0 and 0<=va<=0xffffffff
  pd=cr3+4*(va>>22);pde=u32(self.physical(pd,4))
  if not pde&1:raise ValueError(('PDE absent',hex(va),hex(pde)))
  if pde&0x80:raise ValueError('PSE outside this 386 page-walk contract')
  pt=(pde&0xfffff000)+4*((va>>12)&1023);pte=u32(self.physical(pt,4))
  if not pte&1:raise ValueError(('PTE absent',hex(va),hex(pte)))
  pa=(pte&0xfffff000)+(va&4095);assert pa<self.ram
  return pa,{'linear':va,'PDE_address':pd,'PDE':pde,'PTE_address':pt,'PTE':pte,'physical':pa}
 def read(self,cr3,va,n):
  assert 0<n<=65536 and 0<=va and va+n<=0x100000000
  data=bytearray();walk=[]
  while n:
   pa,w=self.translate(cr3,va);take=min(n,4096-(va&4095));data.extend(self.physical(pa,take));w['bytes']=take;walk.append(w)
   va+=take;n-=take
  return bytes(data),walk

def bind_parent(reader,records,uid,mail_physical,mail_raw,build):
 assert len(uid)==16 and mail_raw[0x3c0:0x3d0]==uid
 candidates=[];rejected=[]
 for cr3 in sorted({r['cr3']&0xfffff000 for r in records if r['id']==31}):
  try:
   identity,iw=reader.read(cr3,build['symbols']['_identity'],16);assert identity==uid
   physical,sw=reader.translate(cr3,build['symbols']['_S']);assert physical==mail_physical
   actual,_=reader.read(cr3,build['symbols']['_S'],4096)
   assert actual==mail_raw,'paused VM mailbox changed during binding'
   candidates.append({'CR3':cr3,'identity_walk':iw,'mailbox_walk':sw,
     'mailbox_physical':physical,'PID':u32(mail_raw,301*4),'TID':u32(mail_raw,302*4),
     'FS_self_pointer':u32(mail_raw,303*4),'UID':uid.hex()})
  except (AssertionError,ValueError) as ex:rejected.append({'CR3':cr3,'reason':str(ex)})
 assert len(candidates)==1,('parent binding ambiguous or absent',candidates,rejected)
 return {'accepted':candidates[0],'rejected':rejected,'current_CR3_not_used':True}

def bind_kernel32(reader,cr3,mail_raw):
 base=u32(mail_raw,340*4);assert base and base&0xfff==0
 contract=json.loads((N/'Me11-KERNEL32-live-byte-contract.json').read_text())
 if contract['fixed_base_required']:assert base==contract['preferred_image_base'],'fixed-base KERNEL32 moved without a certified relocation contract'
 expected_code=bytearray.fromhex(contract['bytes']);delta=base-contract['preferred_image_base']
 for at in contract['HIGHLOW_offsets_in_region']:
  struct.pack_into('<I',expected_code,at,(u32(expected_code,at)+delta)&0xffffffff)
 live_code,code_walk=reader.read(cr3,base+contract['start_RVA'],contract['length'])
 assert live_code==expected_code,'resident Interlocked code differs from certified Me11 bytes'
 # These offsets are independently grounded by the actual five stock exports.
 expected=[('Increment',0x4310,1),('Decrement',0x4339,1),('Exchange',0x4360,2),('CompareExchange',0x436d,3),('ExchangeAdd',0x43a2,2)]
 targets=[];rows=[];ids=[0,1,2,3,5]
 for i,(name,rva,argc) in enumerate(expected):
  addr=u32(mail_raw,(350+i)*4);assert addr==base+rva,(name,hex(addr),hex(base+rva))
  code,walk=reader.read(cr3,addr,16);row={'name':name,'entry':addr,'code':code.hex(),'walk':walk,'argc':argc}
  targets.append({'id':ids[i],'address':addr,'argc':argc,'role':'public '+name})
  if i!=2:
   assert code[:6]==bytes.fromhex('8b4c2404ff25')
   slot=u32(code,6);assert slot==u32(mail_raw,(360+i)*4)
   value,vw=reader.read(cr3,slot,4);ptr=u32(value);assert ptr==u32(mail_raw,(370+i)*4)
   slow={0:0x4326,1:0x434d,3:0x4389,4:0x43b6}[i];fast={0:0x431a,1:0x4343,3:0x4377,4:0x43ac}[i]
   assert ptr in [base+slow,base+fast],('unrecognized dispatch target',name,hex(ptr))
   native,fw=reader.read(cr3,base+fast,24);fallback,sw=reader.read(cr3,base+slow,24)
   row.update(dispatch_slot=slot,dispatch_value=ptr,slot_walk=vw,
     route_on_disk_pointer=('native-entry' if ptr==base+fast else 'stock-slow-entry'),
     native_entry_bytes=native.hex(),slow_entry_bytes=fallback.hex(),native_walk=fw,slow_walk=sw,
     caution='native entry may contain the existing short-JMP fallback; pointer alone does not prove the operation route')
   k={0:0,1:1,3:2,4:3}[i]
   targets.extend([{'id':8+k,'address':base+fast,'argc':argc,'role':'native-entry '+name},
                   {'id':16+k,'address':base+slow,'argc':argc,'role':'stock-slow-entry '+name}])
  rows.append(row)
 return {'image_base':base,'functions':rows,'targets':targets,'exact_region_walk':code_walk,
  'exact_region_SHA256':hashlib.sha256(live_code).hexdigest(),
  'binding':'GetProcAddress plus exact relocated code-region and slot bytes; explicit parent CR3'}

def bind_vwin32(reader,cr3):
 contract=json.loads((N/'Win32-Interlocked-worker-contracts.json').read_text())
 stock=next(r for r in contract['modules'] if r['system']=='me')
 candidates=[];rejected=[];signature=b'VWIN32  '
 for at in range(0x100000,reader.ram,65536):
  data=reader.physical(at,min(65536,reader.ram-at));pos=data.find(signature)
  while pos>=0:
   pa=at+pos-12
   try:
    assert pa>=0
    raw=reader.physical(pa,60)
    assert raw[4:8]==bytes.fromhex('5a042a00') and u32(raw,0x34)==54
    control=u32(raw,0x18);obj1=control-1164;ddb=obj1+720
    mapped,dw=reader.translate(cr3,ddb);assert mapped==pa,'not the resident DDB linear alias'
    live,_=reader.read(cr3,ddb,60);assert live==raw
    table=u32(raw,0x38);assert table>=0x80000000
    head,hw=reader.read(cr3,table,8);assert u32(head)==101
    workers=[];targets=[]
    for k,w in enumerate(stock['workers']):
     ordinal=int(w['ordinal'],16);cell=table+8*(ordinal+1);entry,tw=reader.read(cr3,cell,8)
     func,argc=struct.unpack('<2I',entry);assert argc==w['DWORD_parameters']
     expected=bytes.fromhex(''.join(i['bytes'] for i in w['instructions']))
     assert func==obj1+w['target'][1]
     body,bw=reader.read(cr3,func,len(expected));assert body==expected
     workers.append({'ordinal':ordinal,'table_cell':cell,'function':func,'public_argc':argc,
                     'worker_hidden_argc':argc+2,'bytes':body.hex(),'table_walk':tw,'body_walk':bw})
     targets.append({'id':24+k,'address':func,'argc':argc+2,'role':'VWIN32 Win32 '+hex(ordinal)})
    candidates.append({'DDB_physical':pa,'DDB_linear':ddb,'object1_base':obj1,'DDB_bytes':raw.hex(),
      'DDB_walk':dw,'Win32_table':table,'table_header_bytes':head.hex(),'header_walk':hw,'workers':workers,'targets':targets})
   except (AssertionError,ValueError) as ex:
    if len(rejected)<32:rejected.append({'physical_signature':at+pos,'reason':str(ex)})
   pos=data.find(signature,pos+1)
 assert len(candidates)==1,('resident VWIN32 ambiguous or absent',candidates,rejected)
 return {'accepted':candidates[0],'rejected':rejected,'scope':'live DDB/table/three worker bodies; no NMI writer or paging-lifetime proof inferred'}

def arm(rpc,targets):
 assert len({r['id'] for r in targets})==len(targets)
 assert all(r['id']!=4 and 0<=r['id']<64 and 0<=r['argc']<=10 for r in targets)
 for r in targets:rpc(f"eapi target {r['id']} {r['address']} {r['argc']} -1 -1 -1")

def record_interpretation(row):
 v=row['before'];flags=v[7]
 return {'CPL':v[0]&3,'IF':bool(flags&0x200),'DF':bool(flags&0x400),'CR3':row['cr3'],
  'FS_base':row['fs_base'],'returned':bool(row['returned']),
  'guest_elapsed_ms_inclusive':row['return_ms']-row['entry_ms'] if row['returned'] else None,
  'exclusive_CPU_cycles_known':False,'duration_contains_possible_preemption_interrupts_and_nested_work':True}
