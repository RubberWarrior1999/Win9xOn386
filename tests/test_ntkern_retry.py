"""Component controls for the Me native CAS routine, using a tiny RAM fixture.

No Windows component is included. The native branch bytes come from the public
hash-bound component recipe. Unicorn models RAM/interference here, not Windows recovery.
"""
from pathlib import Path
import json,struct,unittest

ROOT=Path(__file__).resolve().parents[1]
RECIPE=json.loads((ROOT/'patches/r6e/me-ntkern-vxd-c2defa5d250d.json').read_text())
def output_slice(start,stop):
 result=bytearray();pos=0
 for op in RECIPE['operations']:
  n=op['copy'][1] if 'copy' in op else len(bytes.fromhex(op['data']));a=max(start,pos);b=min(stop,pos+n)
  if a<b:
   if 'data' not in op:raise AssertionError('Expected literal component bytes at native branch')
   result.extend(bytes.fromhex(op['data'])[a-pos:b-pos])
  pos+=n
 return bytes(result)
REPLACEMENT=output_slice(0x16866,0x1686d)
try:
 import unicorn as U
 from unicorn import x86_const as X
except ImportError:
 U=None

class LayoutTests(unittest.TestCase):
 def test_current_index_and_size(self):
  index=json.loads((ROOT/'patches/r6e/index.json').read_text())
  entry=next(x for x in index['recipes'] if x['id']==RECIPE['id'])
  self.assertEqual(entry['output_sha256'],RECIPE['output_sha256'])
  self.assertEqual(RECIPE['input_bytes'],RECIPE['output_bytes'])
  self.assertEqual(RECIPE['output_sha256'],'c2defa5d250def9b72032c322b58f7e35eb83c482db2b249fdb49cdb23bee956')
 def test_destinations(self):
  self.assertEqual(REPLACEMENT[:2],b'\x75\xfa')
  self.assertEqual(0xf866+2+struct.unpack('b',REPLACEMENT[1:2])[0],0xf862)
  self.assertEqual(REPLACEMENT[2],0xe9)
  self.assertEqual(0xf868+5+struct.unpack('<i',REPLACEMENT[3:])[0],0xee24)
  self.assertLessEqual(0xf866+len(REPLACEMENT),0xf870)

@unittest.skipIf(U is None,'Install requirements-test.txt for the CPU regression')
class NativeRetryTests(unittest.TestCase):
 def run_case(self,variant,retries,base,initial,desired,flags):
  u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);u.mem_map(base,0x40000)
  cell=base+0x20001;stack=base+0x30004;done=base+0x1000
  entry=base+0xee1c;native=base+0xf860
  original=bytes.fromhex('8b01f00fb11175fac3')
  if variant=='original':u.mem_write(entry,original);start=entry
  else:
   u.mem_write(entry,bytes.fromhex('e9bf0900009075fac3'))
   tail=REPLACEMENT
   u.mem_write(native,bytes.fromhex('8b01f00fb111')+tail);start=native
  u.mem_write(cell,struct.pack('<I',initial));u.mem_write(stack,struct.pack('<I',done))
  regs=[X.UC_X86_REG_EAX,X.UC_X86_REG_EBX,X.UC_X86_REG_ECX,X.UC_X86_REG_EDX,X.UC_X86_REG_ESI,X.UC_X86_REG_EDI,X.UC_X86_REG_EBP,X.UC_X86_REG_ESP]
  for reg,value in zip(regs,[0x12345678,0x23456789,cell,desired,0x3456789a,0x456789ab,0x56789abc,stack]):u.reg_write(reg,value)
  u.reg_write(X.UC_X86_REG_EFLAGS,flags);remaining=retries;bad=False;ret=[]
  cas=entry+2 if variant=='original' else native+2
  def hook(machine,pc,size,data):
   nonlocal remaining,bad
   if pc==cas and remaining:
    current=struct.unpack('<I',machine.mem_read(cell,4))[0]
    machine.mem_write(cell,struct.pack('<I',(current+1)&0xffffffff));remaining-=1
   if pc==entry+8:ret.append(pc-base)
  u.hook_add(U.UC_HOOK_CODE,hook);u.emu_start(start,done,count=4096)
  return dict(regs=tuple(u.reg_read(r) for r in regs),flags=u.reg_read(X.UC_X86_REG_EFLAGS),memory=bytes(u.mem_read(cell,4)),bad=bad,remaining=remaining,ret=ret,pc=u.reg_read(X.UC_X86_REG_EIP))
 def test_native_matches_original_under_interference(self):
  for base in [0x100000,0xc1000000]:
   for retries in [0,1,7,31,127]:
    for initial in [0,0xffffffff,0x80000000]:
     for flags in [2,0x202,0xed7]:
      with self.subTest(base=base,retries=retries,initial=initial,flags=flags):
       a=self.run_case('original',retries,base,initial,0x5aa55aa5,flags)
       b=self.run_case('fixed',retries,base,initial,0x5aa55aa5,flags)
       self.assertEqual(a,b);self.assertEqual(b['ret'],[0xee24]);self.assertFalse(b['bad']);self.assertEqual(b['remaining'],0)

if __name__=='__main__':unittest.main()
