"""Supply the flat protected-mode GDT which the real boot loader installs."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_nic4360_pit_memory.py').read_text()
needle=' u.emu_start(0x50000,0,count=2_000_000)';assert s.count(needle)==1
setup=""" u.mem_write(0x7da0,bytes(8)+bytes.fromhex('ffff0000009acf00ffff00000092cf00'))
 u.reg_write(UC_X86_REG_GDTR,(0,0x7da0,23,0));u.reg_write(UC_X86_REG_CR0,u.reg_read(UC_X86_REG_CR0)|1)
 u.reg_write(UC_X86_REG_CS,8)
 for segment in [UC_X86_REG_SS,UC_X86_REG_DS,UC_X86_REG_ES,UC_X86_REG_FS,UC_X86_REG_GS]:u.reg_write(segment,16)
"""
s=s.replace(needle,setup+needle)
s=s.replace('NIC4360-PIT-in-memory-qualification.json','NIC4360-PIT-in-memory-qualification-r2.json')
exec(compile(s,'RAM-NIC-bank-with-loader-equivalent-GDT','exec'),{'__file__':str(__file__),'__name__':'NIC_RAM_r2'})
