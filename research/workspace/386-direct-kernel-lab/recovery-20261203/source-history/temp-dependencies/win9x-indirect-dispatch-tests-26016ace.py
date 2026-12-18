from pathlib import Path
import json,struct,sys
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/indirect-review';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import unicorn
from unicorn.x86_const import *
r=json.loads((O/'NE-table-pass.json').read_text());out=[]
for row in r:
 b=Path(row['source']).read_bytes();h=int.from_bytes(b[60:64],'little');t=h+int.from_bytes(b[h+0x22:h+0x24],'little');off,size,fl,alloc=struct.unpack_from('<4H',b,t);off<<=int.from_bytes(b[h+0x32:h+0x34],'little');buf=b[off:off+size]
 assert buf[0x2a:0x31]==bytes.fromhex('83fb0c770fd1e3');assert any(t['table_start']=='0x10'and t['entries']==13 for t in row['bounded_tables'])
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_16);u.mem_map(0x10000,65536);u.mem_write(0x10000,buf);u.mem_map(0x30000,65536);expected=0
 def hook(uc,address,size,user):
  if address==0x10000+expected:uc.emu_stop()
 u.hook_add(unicorn.UC_HOOK_CODE,hook)
 for index in range(14):
  expected=int.from_bytes(buf[0x10+index*2:0x12+index*2],'little')if index<=12 else 0x3e
  u.reg_write(UC_X86_REG_CS,0x1000);u.reg_write(UC_X86_REG_SS,0x3000);u.reg_write(UC_X86_REG_DS,0x3000);u.reg_write(UC_X86_REG_SP,0x8000);u.reg_write(UC_X86_REG_BX,index);u.reg_write(UC_X86_REG_EFLAGS,0x202);u.emu_start(0x1002a,0xfffff,count=30)
  assert u.reg_read(UC_X86_REG_IP)==expected and u.reg_read(UC_X86_REG_CS)==0x1000
  assert u.reg_read(UC_X86_REG_SP)==(0x7ffc if index<=12 else 0x8000)
 out.append({'system':row['system'],'file':row['file'],'sha256':row['sha256'],'dispatch_rva':'segment1:0x37','table_start':'0x10','valid_indices':'0..12','valid_landings_tested':13,'out_of_range_index_tested':13,'out_of_range_target':'0x3e','passed':14})
(O/'NE-dispatch-tests.json').write_text(json.dumps({'cases':out,'passed':42,'scope':'Original bounded near-call dispatch in isolated real-mode segmentation fixtures; not a complete Windows NE loader.'},indent=2));print('WIN87EM bounded dispatch cases passed',42)
