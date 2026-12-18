from pathlib import Path
import json,struct,sys,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'completion-review'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));from unicorn import Uc,UC_ARCH_X86,UC_MODE_16
from unicorn.x86_const import *
inv=json.loads((P/'full-audit/instruction-candidates.json').read_text());results=[]
for system in ['98fe','98se','me']:
 row=next(x for x in inv if x['system']==system and x['name'].upper()=='WIN87EM.DLL');b=Path(row['path']).read_bytes();h=int.from_bytes(b[60:64],'little');t=h+int.from_bytes(b[h+0x22:h+0x24],'little');sh=int.from_bytes(b[h+0x32:h+0x34],'little');off,size,_,_=struct.unpack_from('<4H',b,t);buf=b[off<<sh:][:size or 65536]
 assert buf[0x9cf:0x9d1]==b'\x0f\xb1';u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x10000);u.mem_write(0,buf);count=0
 for start,table in [(0xfc3,0x9c0),(0xfcf,0x9d0)]:
  for ch in range(256):
   for bh in [0,1,0x7f,0x80,0xff]:
    u.reg_write(UC_X86_REG_CS,0);u.reg_write(UC_X86_REG_BX,(bh<<8)|0x55);u.reg_write(UC_X86_REG_CX,(ch<<8)|0xa5);u.reg_write(UC_X86_REG_EFLAGS,0x202)
    u.emu_start(start,0xffff,count=4);idx=(ch>>1)&0xe;target=int.from_bytes(buf[table+idx:table+idx+2],'little')
    assert u.reg_read(UC_X86_REG_IP)==target and u.reg_read(UC_X86_REG_BX)==idx
    count+=1
 results.append({'system':system,'file':row['name'],'source':row['path'],'sha256':row['sha256'],'false_CAS_offset':'0x9cf','table_ranges':[['0x9c0','0x9d0'],['0x9d0','0x9e0']],'reader_starts':['0xfc3','0xfcf'],'actual_16bit_jump_fixture_inputs':count,'interpretation':'0F is high byte of table word 0x0ffd; B1 is low byte of next table word 0x21b1; both are consumed as 16-bit jump destinations','scope':'Actual original MOV/SHR/AND/CS-indirect-JMP instructions, stopped immediately after dispatch; no handler or full Windows guest run.'})
(O/'WIN87EM-table-tests.json').write_text(json.dumps({'inputs':sum(x['actual_16bit_jump_fixture_inputs']for x in results),'cases':results},indent=2));print('WIN87EM table dispatch inputs',sum(x['actual_16bit_jump_fixture_inputs']for x in results))
