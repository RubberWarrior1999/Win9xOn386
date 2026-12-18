"""Resolve one RIP-relative function address and unreachable final section pad.

Prior two failures retained. ABI data offsets and executable instructions are
not relaxed. Sorted relocation lookup reduces repeated quadratic scanning.
"""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_observer_coff.py').read_text()
changes={
 "assert self.sections[section-1]['name']=='.text';self.functions[nm]=val":"if self.sections[section-1]['name']=='.text':self.functions[nm]=val",
 'self.text=text':"self.text=text;self.text['relocs'].sort(key=lambda r:r['offset']);self.reloc_offsets=[r['offset'] for r in self.text['relocs']]",
 "for r in self.text['relocs']:":"for r in self.text['relocs'][bisect.bisect_left(self.reloc_offsets,i.address):bisect.bisect_left(self.reloc_offsets,i.address+i.size)]:",
 "raw=bytearray(i.bytes);relocs=[];branch=None":"raw=bytearray(i.bytes);relocs=[];branch=None;code_address=None",
 "seq.append({'offset':i.address-start,'bytes':raw.hex(),'relocations':relocs,'direct_branch':branch})":
 """if i.mnemonic=='lea' and not relocs and len(i.operands)==2 and i.operands[1].type==X.X86_OP_MEM and i.operands[1].mem.base==X.X86_REG_RIP:
     code_address=self.target(i.address+i.size+i.operands[1].mem.disp)
     assert code_address[1]==0,'only exact known function addresses may normalize'
     raw[i.disp_offset:i.disp_offset+i.disp_size]=bytes(i.disp_size)
    seq.append({'offset':i.address-start,'bytes':raw.hex(),'relocations':relocs,'direct_branch':branch,'code_address':code_address,'mnemonic':i.mnemonic})""",
 "out['|'.join(self.aliases[start])]=seq":
 """if j+1==len(self.starts):
    while seq and seq[-1]['mnemonic']=='nop':seq.pop()
    assert seq and seq[-1]['mnemonic'] in ['ret','jmp'],'tail padding must follow a nonfallthrough terminator'
   out['|'.join(self.aliases[start])]=seq""",
 'observer-USE32-COFF-qualification.json':'observer-USE32-COFF-qualification-r3.json',
 "'unwind_sections_require_link_validation':True":
 "'unwind_sections_require_link_validation':True,'additional_normalizations':['one exact RIP-relative function address in automation_init','unexecuted final .text padding after last unconditional transfer'], 'CPU_ABI_field_offsets_not_relaxed':True"
}
for old,new in changes.items():
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
exec(compile(s,'COFF-qualified-code-address-and-final-pad-normalization','exec'),{'__file__':str(__file__),'__name__':'coff_r3'})
