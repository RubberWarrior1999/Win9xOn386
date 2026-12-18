"""Resolve native Me NDIS.SYS export registration and NIC object constructor."""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE,modules
import pefile,capstone as C,z3 as Z
ndis=next((P/'full-audit/stock/me').glob('*/ndis.vxd'));le=LE(ndis.read_bytes())
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
assert le.target(6,0x3cf)==(5,0x16b0) and le.target(6,0x3ca)==(5,0xf80)
assert le.target(6,0x3d4)==(3,0x10) and le.at(3,0x10,6)==bytes.fromhex('cd200c802700')
assert le.at(5,0xf80,9)==b'NDIS.SYS\0'
# Literal PUSH arguments in native registration determine all three arrays.
assert le.target(6,0x3af)==(5,0x1fd8) and le.target(6,0x3b4)==(5,0x1978) and le.target(6,0x3b9)==(5,0x1b98)
count=0x110;exports=[]
for i in range(count):
 name_target=le.target(5,0x1b98+4*i);assert name_target and name_target[0]==5
 start=name_target[1];end=le.buffers[5].index(0,start);name=le.buffers[5][start:end].decode('ascii')
 ordinal=struct.unpack('<H',le.at(5,0x1978+2*i,2))[0];assert ordinal<count
 function=le.target(5,0x1fd8+4*ordinal);assert function
 exports.append({'name':name,'name_index':i,'ordinal_index':ordinal,'export_ordinal':ordinal+1,'function':function})
assert len({e['name'] for e in exports})==count and len({e['ordinal_index'] for e in exports})==count
alloc=next(e for e in exports if e['name']=='NdisAllocateMemoryWithTag');assert alloc['function']==(1,0x48e0)
def decode(o,a,n):
 out=[];p=a
 while p<a+n:
  if le.at(o,p,2)==b'\xcd\x20':
   v=struct.unpack('<I',le.at(o,p+2,4))[0]
   out.append({'object':o,'offset':hex(p),'bytes':le.at(o,p,6).hex(),'service_DWORD':hex(v),'tail':bool(v&0x8000)})
   p+=6
   if v&0x8000:break
   continue
  i=next(md.disasm(le.at(o,p,15),p));out.append({'object':o,'offset':hex(p),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str})
  p+=i.size
  if i.mnemonic=='ret':break
 return out
wrapper=decode(1,0x48e0,48);assert wrapper[5]['asm']=='call 0x7d70'
tail=decode(1,0x7d70,6);assert len(tail)==1 and tail[0]['service_DWORD']=='0x181a7' and tail[0]['tail']
vmm_report=json.loads((N/'core-LE/me-VMM.json').read_text());vraw=Path(vmm_report['source']).read_bytes();vle=LE(vraw,dict(modules(vraw))['VMM'])
ddb=vle.ddb_info();vtarget=vle.target(ddb['service_table'][0],ddb['service_table'][1]+4*0x1a7);assert vtarget==(1,0x11326)
nic=next((P/'full-audit/stock/me').glob('*/nic1394.sys'));pe=pefile.PE(str(nic))
allocator_import=next(i for d in pe.DIRECTORY_ENTRY_IMPORT for i in d.imports if i.name==b'NdisAllocateMemoryWithTag')
assert allocator_import.address==0x1ab24
assert pe.get_data(0x4259,13)==bytes.fromhex('56683801000050ff1524ab0100')
assert pe.get_data(0x428e,9)==bytes.fromhex('6a4c33c0598bfef3ab')
assert pe.get_data(0x429a,6)==bytes.fromhex('c7064e313364')
assert pe.get_data(0x4335,3)==bytes.fromhex('8d7e1c')
base=Z.BitVec('allocation_base',32);address=base+Z.BitVecVal(8+0x1c,32)
s=Z.Solver();s.add(Z.ULE(base,Z.BitVecVal(0xffffffff-0x138,32)),
 Z.Or(Z.ULT(address,base),Z.UGE(address+Z.BitVecVal(3,32),base+Z.BitVecVal(0x138,32))))
assert s.check()==Z.unsat;q=N/'NIC4360-allocation-bounds.smt2';q.write_text(s.to_smt2(),encoding='utf-8',newline='\n')
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'NDIS_source':str(ndis),'NDIS_SHA256':hashlib.sha256(ndis.read_bytes()).hexdigest(),
 'normal_DDB_services':le.ddb_info()['service_count'],'synthetic_PE_module':'NDIS.SYS','synthetic_PE_exports':exports,
 'native_registration':{'object':6,'range':['0x3ad','0x3d8'],'callee_thunk':[3,0x10],'NTKERN_tail_service':'0027:000C',
  'count':count,'functions':[5,0x1fd8],'names':[5,0x1b98],'ordinal_indices':[5,0x1978]},
 'allocator_export':alloc,'allocator_wrapper':wrapper,'allocator_tail':tail,
 'actual_Me_VMM_allocator_service':{'ordinal':'0x1a7','target':vtarget,'flags_argument4_from_wrapper':0,
  'residency_and_ownership_of_underlying_heap_still_requires_implementation_or_live_proof':True},
 'NIC_source':str(nic),'NIC_SHA256':hashlib.sha256(nic.read_bytes()).hexdigest(),
 'constructor':{'RVA':'0x4236','call_RVA':'0x4260','allocated_bytes':'0x138','private_header_bytes':8,
  'object_bytes':'0x130','object_base':'allocation+8','tag':'N13d','zeroed_DWORDs':'0x4c',
  'signature_write_RVA':'0x429a','output_context_store_RVA':'0x42a7','target':'object+1Ch=allocation+24h',
  'target_DWORD_inside_allocation_UNSAT':{'query':q.name,'SHA256':hashlib.sha256(q.read_bytes()).hexdigest()},
  'callback_table_create_pointer_field_RVA':'0x38e9','callback_table_delete_pointer_field_RVA':'0x38f0'},
 'documentation_reference':'https://learn.microsoft.com/en-us/previous-versions/windows/hardware/network/ff550767(v=vs.85)',
 'reference_scope':'NDIS5.x documentation specifies resident system memory; actual Me wrapper/service independently resolved, underlying residency and lifetime not inferred solely from NT documentation',
 'not_a_memory_lifetime_or_allocation_residency_certificate':True,'admitted':False,'Windows_or_ISO_modified':False}
(N/'NIC4360-NDIS-provenance.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'actual_NDIS_SYS_exports':count,'native_allocator_chain':'NDIS1:48E0 ->1:7D70 ->VMM1A7 ->1:11326','bounds':'unsat','admitted':False}))
