"""Actual stock Me PageAllocate flag normalization and PageCommit arguments.
Synthetic successful PageReserve is explicit; no native pages are allocated.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
from le_readonly_v3 import LE,modules
import unicorn as U
from unicorn.x86_const import *
import z3 as Z
r=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(r['source']).read_bytes();le=LE(raw,dict(modules(raw))['VMM']);bases={o['object']:0x100000*o['object'] for o in le.objects}
assert le.target(11,0xbaa)==(1,0x3cbc) and le.target(11,0xbe1)==(1,0x3cc0)
assert le.target(1,0x3cbc)==(11,0x1d6) and le.target(1,0x3cc0)==(7,0x1411)
assert le.target(11,0xbd1)==(7,0x13c2)
rows=[]
for flags in [0x20000080,0x20000088,0x20000180]:
 for allocated in [0xc1000000,0xc1234000,0xc2000000]:
  u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32)
  for o in [1,7,11]:
   data=bytearray(le.buffers[o]);u.mem_map(bases[o],(len(data)+4095)&~4095)
   for f in le.records:
    if f['source'][0]!=o or f['source_type'] not in [7,8]:continue
    assert f['target'] and f['additive'] is None
    a=f['source'][1];v=bases[f['target'][0]]+f['target'][1]
    if f['source_type']==8:v-=bases[o]+a+4
    struct.pack_into('<I',data,a,v&0xffffffff)
   u.mem_write(bases[o],bytes(data))
  # Only the allocation service is stubbed; the flags helper executes stock bytes.
  u.mem_write(bases[11]+0x1d6,b'\xb8'+struct.pack('<I',allocated)+b'\xc3')
  u.mem_map(0x3000000,0x20000);stack=0x301f000
  args=[1,1,0,0,0,0x100000,0,flags]
  u.mem_write(stack,struct.pack('<9I',0xdeadbeef,*args));u.reg_write(UC_X86_REG_ESP,stack);u.reg_write(UC_X86_REG_EFLAGS,0x202)
  u.emu_start(bases[11]+0xb2f,bases[11]+0xbdf,count=1000)
  actual=struct.unpack('<5I',u.mem_read(u.reg_read(UC_X86_REG_ESP),20))
  expected=0x20060008 if flags==0x20000088 else 0x20060080
  assert actual[-1]==expected
  rows.append({'input_flags':hex(flags),'synthetic_PageReserve_result':hex(allocated),'PageCommit_args_before_CALL':[hex(x) for x in actual],
   'bit80_preserved':bool(actual[-1]&0x80),'expected_for_exact_heap0_input':flags==0x20000080})
# Exact algebra of the normalization block, including the conflicting FIXED bit.
f=Z.BitVec('input_flags',32);x=f&0x188
normalized=Z.If((x&(x-1))==0,f,Z.If((f&8)!=0,f&0xfffffe7f,f&0xfffffeff))
commit=(normalized&0x20000188)|0x60000
queries=[]
for name,assumption,predicate,want in [('heap0-exact-lock',f==0x20000080,(commit&0x80)==0,'unsat'),
 ('lock-bit-alone-is-insufficient',(f&0x80)!=0,(commit&0x80)==0,'sat')]:
 s=Z.Solver();s.add(assumption,predicate);answer=str(s.check());assert answer==want
 q=N/('PageAllocate-'+name+'.smt2');q.write_text(s.to_smt2(),encoding='utf-8',newline='\n');queries.append({'query':q.name,'SHA256':hashlib.sha256(q.read_bytes()).hexdigest(),'result':answer,'model':str(s.model()) if answer=='sat' else None})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stock_SHA256':r['source_sha256'],'object':11,'PageAllocate_start':'0xb2f','stop_before_PageCommit_CALL':'0xbdf',
 'passed':len(rows),'controls':rows,'queries':queries,'PageReserve_stub_is_not_real_allocator_or_residency_proof':True,
 'exact_heap0_flag_propagation_closed':True,'global_bit80_propagation_explicitly_rejected':True,
 'remaining':['Actual PageCommit lock/protection behavior','All heap refill paths and possible unlock/free lifecycle','Live descriptor and installed code binding','NIC ownership, aliases, entries and fault recovery'],
 'Windows_disk_or_ISO_modified':False,'integration_approved':False}
dest=N/'VMM-PageAllocate-commit-flag-provenance.json';assert not dest.exists();dest.write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'passed':len(rows),'SMT':['unsat','sat'],'native_residency_proof':False}))
