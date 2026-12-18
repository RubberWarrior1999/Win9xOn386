"""Actual BF13: register bit indices span DWORDs; preserve the full footprint."""
from pathlib import Path
import sys,json,struct,datetime,hashlib
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210';P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE,modules
import unicorn as U
from unicorn.x86_const import *
r=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(r['source']).read_bytes();le=LE(raw,dict(modules(raw))['VMM'])
code=le.at(1,0xbf13,15);assert code.hex()=='8b4c24088b442404490fb308c20800'
rows=[]
for index in [0,1,15,16,31,32,33,63,64,127,128,255]:
 for word in [0,0xffffffff,0xa5a5a5a5]:
  u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);u.mem_map(0x100000,4096);u.mem_write(0x100000,code);u.mem_map(0x3000000,4096);u.mem_map(0x4000000,4096)
  sp=0x3000800;stop=0x100100;bitmap=0x4000100;before=struct.pack('<I',word)*8
  u.mem_write(bitmap,before);u.mem_write(sp,struct.pack('<3I',stop,bitmap,index+1));u.reg_write(UC_X86_REG_ESP,sp);u.reg_write(UC_X86_REG_EFLAGS,0x602)
  u.reg_write(UC_X86_REG_EDX,0x13579bdf);access=[]
  def hook(uc,kind,address,size,value,unused):access.append(dict(address=address,bytes=size))
  u.hook_add(U.UC_HOOK_MEM_WRITE,hook,begin=bitmap,end=bitmap+31)
  def halt(uc,a,n,unused):
   if a==stop:uc.emu_stop()
  u.hook_add(U.UC_HOOK_CODE,halt);u.emu_start(0x100000,0,count=20)
  expected=bytearray(before);offset=(index>>5)*4;old=struct.unpack_from('<I',expected,offset)[0]
  struct.pack_into('<I',expected,offset,old&~(1<<(index&31)))
  assert bytes(u.mem_read(bitmap,32))==bytes(expected)
  assert u.reg_read(UC_X86_REG_EAX)==bitmap and u.reg_read(UC_X86_REG_ECX)==index and u.reg_read(UC_X86_REG_ESP)==sp+12
  assert u.reg_read(UC_X86_REG_EDX)==0x13579bdf and u.reg_read(UC_X86_REG_EFLAGS)&0x600==0x600
  assert u.reg_read(UC_X86_REG_EFLAGS)&1==(old>>(index&31))&1
  assert access==[dict(address=bitmap+offset,bytes=4)]
  rows.append(dict(bit_index=index,initial_word=hex(word),write=access[0],old_bit_CF=(old>>(index&31))&1,other_bitmap_words_preserved=True))
# Intentional address-hole negative; no permission repair and no Windows claim.
u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);u.mem_map(0x100000,4096);u.mem_write(0x100000,code);u.mem_map(0x3000000,4096);u.mem_map(0x4000000,4096)
bitmap=0x4000ffd;sp=0x3000800;u.mem_write(bitmap,b'\xff'*3);u.mem_write(sp,struct.pack('<3I',0x100100,bitmap,1));u.reg_write(UC_X86_REG_ESP,sp);faults=[]
def invalid(uc,access,address,size,value,user):faults.append(dict(access=access,address=hex(address),bytes=size,PC=hex(uc.reg_read(UC_X86_REG_EIP))));return False
u.hook_add(U.UC_HOOK_MEM_INVALID,invalid)
try:u.emu_start(0x100000,0,count=20);raise AssertionError('Cross-page DWORD hole not detected')
except U.UcError:assert faults and u.reg_read(UC_X86_REG_EIP)==0x100009 and bytes(u.mem_read(bitmap,3))==b'\xff'*3
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),passed=len(rows),controls=rows,cross_page_negative=faults,
 source_module_SHA256=r['source_sha256'],body_bytes=code.hex(),
 scope='Unicorn actual instruction width and CF behavior on owned buffers; no Windows allocator, native timing or IRQ/DMA proof',
 BTR_memory_access_is_full_DWORD=True,admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-bitmap-bitstring-edge-controls.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(passed=len(rows),address_hole_negative_preserved=True)))
