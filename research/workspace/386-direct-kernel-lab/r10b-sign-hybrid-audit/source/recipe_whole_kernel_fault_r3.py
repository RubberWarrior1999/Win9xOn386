from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/recipe_whole_kernel_fault.py').read_text().replace('recipe-superopt/whole-kernel-fault','recipe-superopt/whole-kernel-fault-r3')
for a,b in [('0x101208','0x69208'),('0x101003','0x69003'),('0x103070','0x6a070'),('0x103074','0x6a074'),('0x103800','0x6b000'),('0x103802','0x6b002'),('0x103000','0x6a000'),('0x101000','0x69000'),('0x100000','0x68000')]:s=s.replace(a,b)
needle="f'call {0x10100+variant*0x40}']"
assert needle in s
extra=",'pushfd','pushad','lea esi,[esp+0x70000]',f'mov edi,{MAIL+0x6800+variant*0x100}','mov ecx,36','rep movsb','popad','popfd','pushad','mov esi,0x82000',f'mov edi,{MAIL+0x6000+variant*0x100}','mov ecx,128','rep movsb','popad']"
s=s.replace(needle,needle[:-1]+extra,1)
needle="    assert frames[0][11]==frames[1][11],'Saved canonical EFLAGS differ'"
extra="""
    for variant in [0,1]:
        expected=b''.join(struct.pack('<I',0x01020304+j*0x10101) for j in range(32,0,-1))
        assert read(0x66000+variant*0x100,128)==expected,'Fault-recovered variant output differs'
        snap=struct.unpack('<9I',read(0x66800+variant*0x100,36))
        assert snap[:8]==(0x82080,0x80000,0x1337fffe,0x1fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x01030405)
        assert snap[8]&0x8d5==0x45
"""
assert needle in s;s=s.replace(needle,needle+extra,1)
exec(compile(s,'low-memory-pager-full-per-variant-checks','exec'),dict(__file__=__file__,__name__='__main__'))
