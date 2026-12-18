"""Original provider bytes with explicit selection and VxD-dispatch contracts."""
from pathlib import Path
import sys,json,hashlib,struct
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210';P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE
import unicorn as U
from unicorn.x86_const import *
meta=json.loads((N/'core-LE/me-vcache_vxd.json').read_text());raw=Path(meta['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==meta['source_sha256']
le=LE(raw);bases={o['object']:0x1800000+(o['object']-1)*0x10000 for o in le.objects};BASE=bases[1];CODE=bytearray(le.buffers[1])
for f in le.records:
 if f['source'][0]!=1 or f['source_type'] not in [7,8]:continue
 assert f['target'] and f['additive'] is None
 value=bases[f['target'][0]]+f['target'][1];at=f['source'][1]
 if f['source_type']==8:value-=BASE+at+4
 struct.pack_into('<I',CODE,at,value&0xffffffff)
class Provider:
 def __init__(self,u,scenario):
  self.u=u;self.scenario=scenario;self.events=[];self.selections=0;self.dispatches=0
  u.mem_map(BASE,0x2000);u.mem_write(BASE,bytes(CODE))
  self.initial_total=0 if scenario=='provider_zero' else 20
  self.put(BASE+0xc8c,self.initial_total)
  for a in [0xc28,0xc30,0xc90]:self.put(BASE+a,0)
  u.hook_add(U.UC_HOOK_CODE,self.hook)
 def get(self,a):return struct.unpack('<I',self.u.mem_read(a,4))[0]
 def put(self,a,v):self.u.mem_write(a,struct.pack('<I',v&0xffffffff))
 def dispatch(self,uc,return_pc):
  self.dispatches+=1;sp=uc.reg_read(UC_X86_REG_ESP)-4;self.put(sp,return_pc)
  uc.reg_write(UC_X86_REG_ESP,sp);uc.reg_write(UC_X86_REG_EIP,BASE+0x1267)
  self.events.append(dict(cut='abstract VxD near-call dispatcher',target='VCACHE048B:0012'))
 def hook(self,uc,pc,size,user):
  if pc==BASE+0x1577:
   self.selections+=1
   value=0x59f000 if self.scenario=='provider_below_range' else 0x6a0000 if self.scenario=='provider_above_range' else 0x5a0000+self.selections*4096
   self.events.append(dict(cut='cache selector1577',chosen_ECX=hex(value),CF=0))
   p=uc.reg_read(UC_X86_REG_ESP);uc.reg_write(UC_X86_REG_ECX,value);uc.reg_write(UC_X86_REG_EFLAGS,uc.reg_read(UC_X86_REG_EFLAGS)&~1)
   uc.reg_write(UC_X86_REG_EIP,self.get(p));uc.reg_write(UC_X86_REG_ESP,p+4)
  elif pc==BASE+0x12d4:raise AssertionError('Fallback callback was not requested by this fixture; do not silently stub a new path')
  elif pc==BASE+0x14a8:
   assert uc.reg_read(UC_X86_REG_ECX)==0xffffffff and self.get(BASE+0xc30)&1
   self.events.append(dict(real_helper='14A8',cache_total_before=self.get(BASE+0xc8c)))
 def summary(self):return dict(dispatches=self.dispatches,selections=self.selections,cache_total=self.get(BASE+0xc8c),busy=self.get(BASE+0xc30),events=self.events)
