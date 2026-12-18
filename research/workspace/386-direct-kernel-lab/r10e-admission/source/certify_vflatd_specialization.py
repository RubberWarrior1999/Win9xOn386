"""Rebuild the observed 64K VFLATD handler from its installed stock object.

No claim of global alias/concurrency closure or of unobserved configurations.
"""
from common import *
import struct
base=0xc00758c8-0x144;obj=zlib.decompress((O/'vflatd/object-1.zlib').read_bytes())
paths=json.loads((D/'bank-contract/runtime-banked-handler-paths.json').read_text())['paths']
source=bytearray(obj[0x144:0x191]);rows=[]
for p in paths:
 trace=p['executed_path'];run=[];pc=0xc00758c8
 for r in trace:
  at=int(r['EIP'],16)
  if at!=pc:break
  code=bytes.fromhex(r['bytes']);run.append(r);pc+=len(code)
  if code==b'\xcf':break
 assert run and run[-1]['bytes']=='cf'
 actual=b''.join(bytes.fromhex(r['bytes']) for r in run)
 # Constructor object2 writes shift/range, GDT byte addresses, then removes13B
 # at object1:0168 via REP MOVSD and inserts the caller's bank IO before018B.
 b=bytearray(source)
 def setbytes(at,data):b[at-0x144:at-0x144+len(data)]=data
 sub=next(r for r in run if r['instruction'].startswith('sub eax,'));subimm=int.from_bytes(bytes.fromhex(sub['bytes'])[1:],'little')
 cmp=next(r for r in run if r['instruction'].startswith('cmp eax,'));bound=int.from_bytes(bytes.fromhex(cmp['bytes'])[1:],'little')
 mov=next(r for r in run if r['instruction'].startswith('mov edx, 0x'));aperture=int.from_bytes(bytes.fromhex(mov['bytes'])[1:],'little')
 stores=[r for r in run if r['instruction'].startswith('mov ') and 'ss:[' in r['instruction']]
 assert len(stores)==3
 targets=[int.from_bytes(bytes.fromhex(r['bytes'])[-4:],'little') for r in stores]
 assert targets[0]==base+0x14c and targets[2]==targets[1]+3
 setbytes(0x14a,b'\x10');setbytes(0x14c,struct.pack('<I',subimm));setbytes(0x153,struct.pack('<I',bound));setbytes(0x15b,struct.pack('<I',aperture));setbytes(0x164,struct.pack('<I',targets[0]));setbytes(0x178,struct.pack('<I',targets[1]));setbytes(0x17f,struct.pack('<I',targets[2]))
 del b[0x168-0x144:0x175-0x144]
 # Caller-provided code recorded in the actual trace; independently inspect its
 # semantics. This is a binding of that observed caller, not all driver inputs.
 insertion=bytes.fromhex('508ae0c0e404b00966bace0366ef58')
 at=0x18b-13-0x144;b[at:at]=insertion
 assert bytes(b)==actual,(p['PF_error'],bytes(b).hex(),actual.hex())
 rows.append({'PF_error':p['PF_error'],'handler_start':hex(base+0x144),'handler_end_exclusive':hex(pc),'reconstructed_bytes':b.hex(),'byte_exact_runtime_match':True,'bank_window_shift':16,'range_upper_exclusive':bound,'mutable_SUB_current_value':subimm,'mutable_SUB_linear':hex(base+0x14c),'aperture_high':aperture,'descriptor_base_byte_writes':[hex(x) for x in targets[1:]],'caller_IO_bytes':insertion.hex(),'removed_template_bytes':13,'inserted_caller_bytes':len(insertion)})
write('vflatd/specialization-certificate.json',{'installed_object_bound_by':'VMM32-VFLATD-ownership.json','constructor_evidence':{'object2_range_and_shift_writes':['0x1D0','0x2BA','0x2C9','0x2D1'],'descriptor_address_writes':['0x2EE','0x2F7','0x300'],'IDT14_install':'0x306..0x350, PUSHFD/CLI/SIDT and restore flags','64K_template_compaction':'0x386..0x3A3,copy28bytes from0175 to0168','caller_code_insertion':'0x3C0..0x3FB,move6byte epilogue then copy caller bytes'},'paths':rows,'certified_scope':'The installed FE VMM32 VFLATD object and the three retained actual bank-update paths; GPR/ARflags restoration evidence from R10d remains separately scoped to25897 events.','not_certified':['all possible caller supplied IO routines','all VMM service failure paths','global aliases/reentry/concurrency','unobserved devices and bank sizes'],'protected_regions':[{'object':1,'start':0x144,'end':0x191,'reason':'mutable generation template'},{'linear_start':hex(base+0x14c),'bytes':4,'reason':'mutable bank state within SUB immediate'}],'bank16_counterexample_retained':True,'changes_to_guest':False})
update('vflatd','scoped_certified','vflatd/specialization-certificate.json',closed='Exact installed VFLATD ownership and observed64K specialization byte-for-byte reconstructed.',remaining='Other caller IO, VMM failures, aliases and concurrency are not implied by this scoped certificate.')
checkpoint('VMM32-ownership-and-observed-specialization-closed');print('VFLATD installed ownership and3observed specialization paths exact.',flush=True)
