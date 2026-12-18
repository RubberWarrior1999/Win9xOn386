"""Resolve each version's PARITY data cells from its actual init fixups.
The first failed preflight assumed Me's object layout for FE/SE; retain it.
"""
from pathlib import Path
import hashlib,json,datetime
N=Path(__file__).resolve().parents[1];parent=N/'source/audit_native_nmi_chain.py';s=parent.read_text()
a=s.index(' first_test=');z=s.index(' cases=[]',a)
old=s[a:z]
new=''' # Init writes machine information after serviceBB and saves the previous
 # NMI handler after service16. Their own fixups define this version's cells.
 machine_object,machine_offset=le.target(3,8)
 chain_object,chain_offset=le.target(3,20)
 assert machine_object==o and chain_object==o
 assert le.at(3,6,2)==bytes.fromhex('891d') and le.at(3,18,2)==bytes.fromhex('8935')
 machine_cell=0x100000+machine_offset;chain_cell=0x100000+chain_offset
 first_test=next(i for i in MD.disasm(bytes(b[a:]),a) if i.mnemonic=='test' and len(i.operands)==2 and i.operands[0].type==C.x86.X86_OP_MEM and i.operands[0].mem.disp==machine_cell and i.operands[1].type==C.x86.X86_OP_IMM and i.operands[1].imm==0x40000)
 assert first_test.address==a+0x1b
'''
s=s[:a]+new+s[z:]
assert s.count('if pc==0x1000f5:')==1;s=s.replace('if pc==0x1000f5:','if pc==0x100000+a+0x92:')
s=s.replace("'handler_bytes_SHA256':sha(le.buffers[o][a:]),'cases':cases,",
 "'handler_bytes_SHA256':sha(le.buffers[o][a:a+0xb3]),'machine_info_cell':(machine_object,machine_offset),'previous_handler_cell':(chain_object,chain_offset),'cases':cases,")
negative={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'classification':'isolated host-harness layout assumption, no Windows execution failure',
 'source_SHA256':hashlib.sha256(parent.read_bytes()).hexdigest(),
 'failure':'StopIteration: expected Me global TEST operand not found in FE',
 'incorrect_source_fragment':old,
 'actual_layouts':{'FE_SE':{'control':0,'handler':11,'saved_NMI_cell':272,'machine_info_cell':276},
 'Me':{'control':88,'handler':99,'saved_NMI_cell':80,'machine_info_cell':84}},
 'correction':'derive each global from that version initialization relocation; use handler-relative fatal stop',
 'VM_or_image_started':False,'data_or_references_written':False}
(N/'NMI-PARITY-layout-preflight-negative.json').write_text(json.dumps(negative,indent=2),encoding='utf-8')
exec(compile(s,'native-NMI-evidence-layout-derived-r2','exec'),{'__file__':str(__file__),'__name__':'native_NMI_layout_r2'})
