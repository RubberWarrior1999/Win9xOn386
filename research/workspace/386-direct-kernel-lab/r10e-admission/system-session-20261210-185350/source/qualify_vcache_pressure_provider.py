"""Execute actual VCACHE048B:0012 and its native accounting helper.

1577 and12D4 cache selection remain explicit synthetic results. Nested entry
uses an abstract saved-context dispatcher, not an injected Windows IRQ/NMI.
"""
from pathlib import Path
import sys,json,struct,hashlib,datetime
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210';P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE
import unicorn as U
from unicorn.x86_const import *
meta=json.loads((N/'core-LE/me-vcache_vxd.json').read_text());raw=Path(meta['source']).read_bytes()
assert hashlib.sha256(raw).hexdigest()==meta['source_sha256'];le=LE(raw);d=meta['DDB'];assert d['device_ID']=='0x48b'
assert le.target(d['service_table'][0],d['service_table'][1]+4*0x12)==(1,0x1267)
bases={o['object']:0x1800000+(o['object']-1)*0x10000 for o in le.objects};base=bases[1];code=bytearray(le.buffers[1])
for f in le.records:
 if f['source'][0]!=1 or f['source_type'] not in [7,8]:continue
 assert f['target'] and f['additive'] is None
 value=bases[f['target'][0]]+f['target'][1];at=f['source'][1]
 if f['source_type']==8:value-=base+at+4
 struct.pack_into('<I',code,at,value&0xffffffff)
names=['threshold_zero','threshold_equal','busy','fast_success','fallback_failure','fallback_success','busy_other_bits',
       'invariant_violation_reserved_exceeds_total','fallback_failure_nested','fallback_success_nested']
rows=[]
for name in names:
 for control in [0,0x200,0x400,0x600]:
  u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);u.mem_map(base,0x2000);u.mem_write(base,bytes(code));u.mem_map(0x3000000,0x10000)
  def put(a,v):u.mem_write(a,struct.pack('<I',v&0xffffffff))
  def get(a):return struct.unpack('<I',u.mem_read(a,4))[0]
  sp=0x3008000;stop=0x3001000;put(sp,stop);put(sp+4,0x12345678)
  total=0 if name=='invariant_violation_reserved_exceeds_total' else 20
  reserved=20 if name=='threshold_zero' else 15 if name=='threshold_equal' else 1 if name=='invariant_violation_reserved_exceeds_total' else 0
  threshold=5 if name=='threshold_equal' else 0;busy=1 if name=='busy' else 2 if name=='busy_other_bits' else 0
  for off,value in [(0xc8c,total),(0xc28,reserved),(0xc90,threshold),(0xc30,busy)]:put(base+off,value)
  regs={UC_X86_REG_EAX:0x11223344,UC_X86_REG_EBX:0x22334455,UC_X86_REG_EDX:0x33445566,UC_X86_REG_ESI:0x44556677,UC_X86_REG_EDI:0x55667788,UC_X86_REG_EBP:0x3009000}
  for k,v in regs.items():u.reg_write(k,v)
  flags=0x8d7|control;u.reg_write(UC_X86_REG_EFLAGS,flags);u.reg_write(UC_X86_REG_ESP,sp)
  calls=[];if_windows=[];nested=dict(requested=name.endswith('_nested'),done=False,pending=False,inside=False)
  def finish_call(uc,eax=None,ecx=None,esi=None,carry=0):
   p=uc.reg_read(UC_X86_REG_ESP)
   for k,v in [(UC_X86_REG_EAX,eax),(UC_X86_REG_ECX,ecx),(UC_X86_REG_ESI,esi)]:
    if v is not None:uc.reg_write(k,v)
   uc.reg_write(UC_X86_REG_EFLAGS,(uc.reg_read(UC_X86_REG_EFLAGS)&~1)|carry)
   uc.reg_write(UC_X86_REG_EIP,get(p));uc.reg_write(UC_X86_REG_ESP,p+4)
  def hook(uc,a,n,unused):
   if a==stop:uc.emu_stop();return
   if a==base+0x1577:
    calls.append('1577 selection cut');fallback=name.startswith('fallback')
    finish_call(uc,ecx=0 if fallback else 0x5a1000,carry=int(fallback))
   elif a==base+0x12d4:
    success='success' in name;calls.append('12D4 fallback cut')
    finish_call(uc,esi=0x5a1000 if success else 0,carry=0 if success else 1)
   elif a==base+0x15c7:
    if_windows.append(dict(IF=bool(uc.reg_read(UC_X86_REG_EFLAGS)&0x200),busy=get(base+0xc30)))
    if nested['requested'] and not nested['done']:
     nested.update(pending=True,context=uc.context_save(),stack=uc.reg_read(UC_X86_REG_ESP));uc.emu_stop()
  u.hook_add(U.UC_HOOK_CODE,hook);u.emu_start(base+0x1267,0,count=1000)
  if nested['pending']:
   old_total=get(base+0xc8c);old_busy=get(base+0xc30);old_calls=list(calls)
   assert old_busy&1 and u.reg_read(UC_X86_REG_EFLAGS)&0x200
   nested['done']=True;ns=nested['stack']-0x400;put(ns,stop);u.reg_write(UC_X86_REG_ESP,ns)
   u.emu_start(base+0x1267,0,count=1000)
   assert u.reg_read(UC_X86_REG_EAX)==0 and get(base+0xc30)==old_busy and get(base+0xc8c)==old_total and calls==old_calls
   nested['result']=dict(return_EAX=0,busy_unchanged=True,no_deeper_selection_called=True,abstract_dispatcher=True)
   u.context_restore(nested['context']);u.emu_start(u.reg_read(UC_X86_REG_EIP),0,count=1000)
  assert u.reg_read(UC_X86_REG_EIP)==stop and u.reg_read(UC_X86_REG_ESP)==sp+4 and get(sp+4)==0x12345678
  assert u.reg_read(UC_X86_REG_EFLAGS)==flags
  for k in [UC_X86_REG_EBX,UC_X86_REG_EDX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP]:assert u.reg_read(k)==regs[k]
  success=name in ['fast_success','fallback_success','busy_other_bits','invariant_violation_reserved_exceeds_total','fallback_success_nested']
  assert u.reg_read(UC_X86_REG_EAX)==(0x5a1000 if success else 0)
  assert get(base+0xc8c)==(total-int(success))&0xffffffff
  assert get(base+0xc30)==(1 if name=='busy' else 0)
  if name.startswith('fallback'):assert if_windows and all(w['IF'] and w['busy']&1 for w in if_windows)
  rows.append(dict(case=name,input_IF=bool(control&0x200),input_DF=bool(control&0x400),returned_EAX=hex(u.reg_read(UC_X86_REG_EAX)),
   all_input_FLAGS_restored=True,preserved_nonvolatile_and_EDX=True,cache_total=hex(get(base+0xc8c)),busy_word=hex(get(base+0xc30)),
   helper_cuts=calls,interrupt_enabled_windows=if_windows,nested_result=nested.get('result')))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=str(meta['source']),source_SHA256=meta['source_sha256'],passed=len(rows),controls=rows,
 actual_service=dict(device='048B',ordinal='0012',target=[1,'0x1267'],bytes=le.at(1,0x1267,0x43).hex()),
 actual_additional_helpers=['1:15BB','1:14A8'],
 findings=['The provider saves/restores caller FLAGS and initially CLI, but fallback15C4 executes STI before callback12D4.',
 'Busy bit remains set during the observed interrupt-enabled fallback; a synthetic nested entry returns0 without selecting another page.',
 'The14A8 helper decrements cache_total through ECX=-1, preserving EAX page result.',
 'Busy-other-bits fixture demonstrates full-word AND0, not merely BTR0 semantics.',
 'Reserved>total is a deliberate invariant-negative; unsigned wrap can pass the gate, not an observed Windows bug.'],
 remaining=['1577 and12D4 responses synthetic','Nested context dispatcher abstract, not Windows IRQ/NMI delivery',
 'No actual VCache ownership, page release, live provider binding or residency proven','Native PUSHFD/POPFD RF/VM behavior not covered by these ordinary FLAGS fixtures'],
 actual_Windows_execution=False,admitted=False,Windows_or_ISO_modified=False)
(S/'VCACHE-pressure-provider-machine-controls.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(passed=len(rows),actual_provider_executed=True,Windows_proof=False)))
