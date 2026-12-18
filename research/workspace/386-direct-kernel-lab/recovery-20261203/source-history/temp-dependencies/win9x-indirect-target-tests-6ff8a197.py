from pathlib import Path
import collections,json,struct,textwrap
source=Path(__file__).with_name('win9x-indirect-le.py');ns={};exec(source.read_text().split('for row in rows:')[0],ns);globals().update(ns)
from unicorn import UC_HOOK_CODE,UC_HOOK_MEM_READ
from unicorn.x86_const import *
body=textwrap.dedent(source.read_text().split(' try:\n')[1].split('  def valid')[0]);row=next(r for r in rows if r['name']=='scsiport.pdr'and r['system']=='me');scope={**ns,'row':row};exec(body,scope)
buf=scope['buffers'][1];assert scope['fix'][(1,0x1178)]==(1,0x11e1);assert buf[0x1176:0x1178]==b'\x8d\x3d';assert buf[0x117c:0x1183]==bytes.fromhex('b906000000f2ae')
table=buf[0x11e1:0x11e7];assert table==bytes.fromhex('0b020914130f')and buf[0x11e7]==0xcc
u=lab.Uc(lab.UC_ARCH_X86,lab.UC_MODE_32);u.mem_map(0,(len(buf)+4095)&~4095);u.mem_write(0,buf);u.mem_write(0x1178,struct.pack('<I',0x11e1));u.mem_map(0x200000,4096);u.mem_map(0x300000,4096);read=set()
def code(uc,address,size,user):assert not 0x11e1<=address<0x11e8,'Table fetched as instructions'
def mem(uc,access,address,size,value,user):
 if 0x11e1<=address<0x11e8:read.add(address)
u.hook_add(UC_HOOK_CODE,code);u.hook_add(UC_HOOK_MEM_READ,mem)
for value in range(256):
 u.reg_write(UC_X86_REG_EDI,0x200000);u.reg_write(UC_X86_REG_ESP,0x300800);u.reg_write(UC_X86_REG_EFLAGS,0x202);u.mem_write(0x200003,bytes([value]));u.emu_start(0x1171,0x1184,count=100)
 assert bool(u.reg_read(UC_X86_REG_EFLAGS)&0x40)==(value in table)
 assert u.reg_read(UC_X86_REG_EDI)==0x200000 and u.reg_read(UC_X86_REG_ESP)==0x300800
assert read==set(range(0x11e1,0x11e7))
scsi={'system':'me','file':'SCSIPORT.PDR','sha256':row['sha256'],'candidate':'object1:0x11e6 BSWAP ESP','classification':'last byte 0x0f of a six-byte command table followed by 0xcc padding','table_start':'0x11e1','table_hex':table.hex(),'pointer_fixup_source':'0x1178','reader':'LEA EDI,table / MOV ECX,6 / REPNE SCASB','input_byte_cases':256,'all_results_match_membership':True,'padding_read':False,'candidate_fetched_as_instruction':False}

# Verify KERNEL32 exports landing through their actual pointer slots in ring 3.
cpu_source=Path(__file__).with_name('win9x-user-cpl3-tests.py');cpuns={'__file__':str(cpu_source)};exec(cpu_source.read_text().split('controls=[]')[0],cpuns);CPU=cpuns['CPU'];helpers=json.loads((P/'user-cas-review/CAS-helpers.json').read_text());raw=json.loads((P/'user-cas-review/raw-user-CMPXCHG.json').read_text());kernel=[]
for system in ['98fe','98se','me']:
 row=next(r for r in raw if r['system']==system and r['file']=='kernel32.dll');p=lab.pefile.PE(row['source']);base=p.OPTIONAL_HEADER.ImageBase;export=next(e.address for e in p.DIRECTORY_ENTRY_EXPORT.symbols if e.name==b'InterlockedCompareExchange')
 ins=list(lab.MD.disasm(p.get_data(export,10),export));assert ins[0].mnemonic=='mov'and ins[1].mnemonic=='jmp'and ins[1].operands[0].type==lab.capstone.x86.X86_OP_MEM
 ptr=ins[1].operands[0].mem.disp&0xffffffff;initial=int.from_bytes(p.get_data(ptr-base,4),'little');native=base+int(next(h['entry']for h in helpers if h['system']==system and h['file']=='kernel32.dll'),0);out=[]
 for label,target in [('on-disk pointer',initial),('CAS helper pointer',native)]:
  c=CPU(p.get_memory_mapped_image(),base=base);u=c.u;u.mem_write(ptr,struct.pack('<I',target));u.reg_write(UC_X86_REG_ESP,0x208000);u.mem_write(0x208000,struct.pack('<4I',0x50000000,0x200000,0x12345678,0x76543210));u.reg_write(UC_X86_REG_EFLAGS,0x202)
  u.emu_start(base+export,target,count=10);assert not c.events and u.reg_read(UC_X86_REG_EIP)==target and u.reg_read(UC_X86_REG_ECX)==0x200000 and u.reg_read(UC_X86_REG_CS)&3==3
  out.append({'pointer_state':label,'landed_VA':hex(target),'landed_RVA':hex(target-base),'CPL':3,'IOPL':0})
 kernel.append({'system':system,'file':'KERNEL32.DLL','sha256':row['sha256'],'export_RVA':hex(export),'pointer_slot_RVA':hex(ptr-base),'landings':out,'scope':'Tests export-to-helper transfer only; does not execute the Windows kernel service fallback or its full exception dispatcher.'})
result={'SCSIPORT_command_table':scsi,'KERNEL32_indirect_landings':kernel,'total_input_cases':262,'full_guest_boots':0}
(O/'indirect-target-tests.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
