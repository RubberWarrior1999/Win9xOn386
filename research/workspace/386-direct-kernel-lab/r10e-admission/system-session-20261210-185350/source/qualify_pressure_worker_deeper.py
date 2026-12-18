"""Execute E35B and10228 rather than a Boolean reclaim stub. No live RAM writes.

VCache048B:0012 and BF13 remain explicit synthetic contracts. C22D executes
only its non-managed-PTE branch. This is not actual Windows reclamation.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210';P=E.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE,modules
import unicorn as U
from unicorn.x86_const import *
meta=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(meta['source']).read_bytes()
assert hashlib.sha256(raw).hexdigest()==meta['source_sha256'];le=LE(raw,dict(modules(raw))['VMM'])
assert le.at(1,0x1024f,6)==bytes.fromhex('cd2012008b04')
base=0x100000;bases={o['object']:o['object']*base for o in le.objects}
code=bytearray(le.buffers[1])
for f in le.records:
 if f['source'][0]!=1 or f['source_type'] not in [7,8]:continue
 assert f['target'] and f['additive'] is None
 at=f['source'][1];value=bases[f['target'][0]]+f['target'][1]
 if f['source_type']==8:value-=base+at+4
 struct.pack_into('<I',code,at,value&0xffffffff)
scenarios=[('success',n) for n in range(4)]+[(name,n) for name in ['availability_empty','provider_zero','provider_below_range','provider_above_range','partial_then_empty'] for n in [1,2]]
rows=[]
for scenario,count in scenarios:
 u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);u.mem_map(base,(len(code)+4095)&~4095);u.mem_write(base,bytes(code))
 u.mem_map(0x3000000,0x10000);u.mem_map(0xff800000,0x10000)
 sp=0x3008000;stop=0x3001000;events=[];trace=[]
 def put(a,v):u.mem_write(a,struct.pack('<I',v&0xffffffff))
 def get(a):return struct.unpack('<I',u.mem_read(a,4))[0]
 put(sp,stop);put(sp+4,count);put(sp+8,0x12345678)
 initial_available=0 if scenario=='availability_empty' else 2 if scenario=='partial_then_empty' else 20
 initial_counter=2;put(base+0x6684,initial_counter);put(base+0x6698,initial_available)
 put(base+0x6b2c,0);put(base+0x6690,1 if scenario=='partial_then_empty' else 0)
 put(base+0x6694,0x100);put(base+0x7250,0x5a0);put(base+0x724c,0x13579bdf);put(base+0x66a0,8);put(base+0x6688,0x76543210)
 originals={UC_X86_REG_ESI:0x11223344,UC_X86_REG_EDI:0x55667788,UC_X86_REG_EBX:0x99aabbcc,UC_X86_REG_EBP:0x3009000}
 for reg,value in originals.items():u.reg_write(reg,value)
 u.reg_write(UC_X86_REG_ESP,sp);u.reg_write(UC_X86_REG_EFLAGS,0x646)
 provider_calls=0;free_calls=[];pte_writes=[]
 def hook(uc,a,n,unused):
  nonlocal_box=None
  global provider_calls
  if len(trace)<256:trace.append(a-base)
  if a==stop:uc.emu_stop();return
  if a==base+0x1024f:
   provider_calls+=1
   value=0 if scenario=='provider_zero' else 0x59f000 if scenario=='provider_below_range' else 0x6a0000 if scenario=='provider_above_range' else 0x5a0000+provider_calls*4096
   events.append(dict(cut='VCache048B:0012',synthetic_return=hex(value)))
   uc.reg_write(UC_X86_REG_EAX,value);uc.reg_write(UC_X86_REG_ECX,0x12345678);uc.reg_write(UC_X86_REG_EDX,0x87654321)
   uc.reg_write(UC_X86_REG_EIP,a+6)
  elif a==base+0xbf13:
   p=uc.reg_read(UC_X86_REG_ESP);args=[get(p+4),get(p+8)];assert args==[0x13579bdf,provider_calls+1]
   free_calls.append(args);events.append(dict(cut='BF13',arguments=args))
   uc.reg_write(UC_X86_REG_EAX,0xabcdef01);uc.reg_write(UC_X86_REG_EIP,get(p));uc.reg_write(UC_X86_REG_ESP,p+12)
  elif a==base+0xc22d:
   p=uc.reg_read(UC_X86_REG_ESP);args=[get(p+4),get(p+8)]
   expected=0xff800000+((0x5a0000+provider_calls*4096)>>12)*4
   assert args==[expected,8] and get(expected)==0
   pte_writes.append(expected)
 u.hook_add(U.UC_HOOK_CODE,hook)
 try:u.emu_start(base+0xe35b,0,count=2000)
 except Exception as ex:
  (S/'pressure-worker-deeper-instrument-negative.json').open('x').write(json.dumps(dict(scenario=scenario,count=count,error=repr(ex),trace=[hex(x) for x in trace]),indent=2));raise
 assert u.reg_read(UC_X86_REG_EIP)==stop
 assert u.reg_read(UC_X86_REG_ESP)==sp+8 and get(sp+8)==0x12345678
 assert all(u.reg_read(k)==v for k,v in originals.items())
 assert u.reg_read(UC_X86_REG_EFLAGS)&0x600==0x600
 successes=len(free_calls)
 if scenario=='success':expected_successes=count;expected_return=0x5a0000+count*4096 if count else 0
 elif scenario=='partial_then_empty':expected_successes=1;expected_return=0x5a1000 if count==1 else 0
 else:expected_successes=0;expected_return=0
 assert successes==expected_successes and u.reg_read(UC_X86_REG_EAX)==expected_return
 expected_counter=0xffffffff if scenario.startswith('provider_') else initial_counter
 assert get(base+0x6684)==expected_counter
 assert get(base+0x6698)==initial_available-successes
 assert all(get(a)==8 for a in pte_writes)
 rows.append(dict(scenario=scenario,request_count=count,returned_EAX=hex(expected_return),provider_calls=provider_calls,
  successful_page_bookkeeping_calls=successes,counter_6684=hex(get(base+0x6684)),available_6698=get(base+0x6698),
  PTE_word_updates=[hex(a) for a in pte_writes],events=events,ABI_and_stack_preserved=True,IF_DF_preserved=True))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=str(meta['source']),source_SHA256=meta['source_sha256'],
 passed=len(rows),controls=rows,real_bodies=['1:E35B','1:10228','1:C22D non-managed-PTE branch'],
 removed_abstraction='E35B and10228 are no longer replaced by a scalar0/1 result in these new controls',
 findings=['Partial completion may update bookkeeping and PTE words but return0 after a later failure',
 'The VCache failure/out-of-range path clears6684 in10228; E35B subsequently decrements it toFFFFFFFF in this fixture',
 'Success returns a page linear address, not Boolean1; caller must test zero rather than assume exact1'],
 remaining_cuts=['VCache048B:0012 provider response is synthetic','BF13 internal helper effects abstracted except ABI',
 'Only C22D PTE&0A00h!=0200h path executed; no claim that actual VCache output takes this path',
 'Mapped ordinary Unicorn RAM, not Windows page-table repair, residency, COW or concurrent recovery'],
 admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-pressure-worker-deeper-controls.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(passed=len(rows),admitted=False)))
