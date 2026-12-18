"""Execute the real post-fault-in PageCommit branch, with explicit PageLock stub.
This closes local lock-counter control flow, not allocation/lifetime/residency.
"""
from pathlib import Path
import sys,json,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
from le_readonly_v3 import LE,modules
import unicorn as U
from unicorn.x86_const import *
r=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(r['source']).read_bytes();le=LE(raw,dict(modules(raw))['VMM'])
bases={o['object']:0x100000*o['object'] for o in le.objects}
assert le.target(7,0x15e2)==(1,0x62d0) and le.target(7,0x15f2)==(1,0xd288)
rows=[]
for flags in [0x20060080,0x20060008,0x20060000]:
 for oldlock in [0,1,0xffffff80,0xffffff88]:
  for lock_ok in [0,1]:
   u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32)
   for o in [1,7]:
    data=bytearray(le.buffers[o]);u.mem_map(bases[o],(len(data)+4095)&~4095)
    for f in le.records:
     if f['source'][0]!=o or f['source_type'] not in [7,8]:continue
     assert f['target'] and f['additive'] is None
     a=f['source'][1];v=bases[f['target'][0]]+f['target'][1]
     if f['source_type']==8:v-=bases[o]+a+4
     struct.pack_into('<I',data,a,v&0xffffffff)
    u.mem_write(bases[o],bytes(data))
   u.mem_map(0x3000000,0x20000);u.mem_map(0x4000000,0x3000)
   bp=0x301f000;frame=0x4000000;pte=0x4001000
   def put(a,v):u.mem_write(a,struct.pack('<I',v))
   def get(a):return struct.unpack('<I',u.mem_read(a,4))[0]
   put(bp+8,0xc1000);put(bp+0x10,pte);put(bp+0x14,0x4002000);put(bp+0x18,flags)
   put(frame+8,oldlock);put(bases[1]+0x62d0,0x188)
   u.reg_write(UC_X86_REG_EBP,bp);u.reg_write(UC_X86_REG_ESP,bp-0x80);u.reg_write(UC_X86_REG_EAX,frame)
   calls=[];stops=[]
   def code(uc,a,size,data):
    if a==bases[1]+0xd288:
     sp=uc.reg_read(UC_X86_REG_ESP);ret=get(sp);arg=get(sp+4);assert arg==pte
     calls.append({'PageLock_argument':hex(arg),'synthetic_return':lock_ok})
     uc.reg_write(UC_X86_REG_EAX,lock_ok);uc.reg_write(UC_X86_REG_ESP,sp+8);uc.reg_write(UC_X86_REG_EIP,ret)
    elif a in [bases[7]+0x160e,bases[7]+0x1694]:stops.append(a-bases[7]);uc.emu_stop()
   u.hook_add(U.UC_HOOK_CODE,code);u.emu_start(bases[7]+0x15c2,0,count=100)
   needs_lock=bool(flags&0x188) and oldlock==0
   assert len(calls)==int(needs_lock)
   if needs_lock and not lock_ok:
    assert stops==[0x1694] and get(frame+8)==0
   else:
    assert stops==[0x160e]
    expected=(0xffffff88 if flags&8 else 1) if needs_lock else oldlock
    assert get(frame+8)==expected
   rows.append({'flags':hex(flags),'initial_physical_frame_lock_field':hex(oldlock),'PageLock_stub_result':lock_ok,
    'calls':calls,'stop_RVA':hex(stops[0]),'final_physical_frame_lock_field':hex(get(frame+8)),
    'page_number_incremented_after_successful_fault_in':get(bp+8)==0xc1001,'passed':True})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stock_SHA256':r['source_sha256'],
 'object':7,'range':'0x15c2..0x160e, failure 0x1694','passed':len(rows),'controls':rows,
 'preconditions':['Successful frame-in result supplied at EAX; actual frame allocator not executed','Published native lock mask assumed 0x188',
 'PageLock service is an explicit synthetic success/failure; no actual page residency inferred'],
 'local_result':'For exact heap0 commit flags 0x20060080, zero lock field requests PageLock; only success increments the physical-frame lock field. Existing nonzero fields bypass increment. Failure takes cleanup.',
 'remaining':['Prove initialization of native masks in every reachable configuration','Actual PageLock/frame allocator and fault recovery',
 'No later unlock/free/reallocate while NIC object is live','Live page permissions, aliases, object ownership and callback concurrency'],
 'integration_approved':False,'Windows_disks_ISOs_modified':False}
p=N/'VMM-PageCommit-lock-branch-controls.json';assert not p.exists();p.write_text(json.dumps(out,indent=2));print(json.dumps({'passed':len(rows),'native_residency_proof':False}))
