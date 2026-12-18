"""Separate diagnostic revision: record matrix pair/API stage; retain R2 results."""
from pathlib import Path
O=Path(__file__).resolve().parent.parent
parts='''import matrix_guest_parts as original
initialize=original.initialize
FORMATS=original.FORMATS
def code(d,call,hdc,rec4):
    seq=original.code(d,call,hdc,rec4);out=[]
    apis=['CreateCompatibleDC','CreateDIBSection','SelectObject','BitBlt','GdiFlush','StretchBlt','GetPixel','DeleteDC','DeleteObject','CreateFileA','WriteFile','FlushFileBuffers','CloseHandle']
    for ins in seq:
        out.append(ins)
        if ins=='mx_pair:':
            out += [f'mov eax,[{d+0x7020}]','imul eax,eax,7',f'add eax,[{d+0x7024}]',f'mov [{d+0x380}],eax',f'inc dword ptr [{d+0x3e0}]']
        for i,api in enumerate(apis,1):
            if ins==call(api):
                out.insert(len(out)-1,f'mov dword ptr [{d+0x384}],{i}')
                out.append(f'mov dword ptr [{d+0x384}],{i+100}')
    return out
'''
(O/'source/matrix_guest_progress.py').write_text(parts,encoding='utf-8')
s=(O/'source/build_matrix_guest.py').read_text().replace('import matrix_guest_parts as MATRIX','import matrix_guest_progress as MATRIX').replace("guest-matrix","guest-matrix-progress").replace('generated_matrix_builder.py','generated_matrix_progress_builder.py')
exec(compile(s,'build-progress-benchmark','exec'),dict(__file__=__file__,__name__='__main__'))
s=(O/'source/prepare_memory_controls.py').read_text()
before="[('dlc-original','cx486dlc','cl_gd5422_migrated_isa',stock),('dlc-modified','cx486dlc','cl_gd5422_migrated_isa',r3),('am386-modified','am386dx','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3)]"
after="[('original-am386','am386dx','cl_gd5422_migrated_isa',stock),('safe-am386','am386dx','cl_gd5422_migrated_isa',O/'build-template-safe-ne/native/98fe/dibeng.dll')]"
assert before in s
s=s.replace(before,after).replace("/'memory-differential'","/'recipe-progress'").replace("'memory-differential/preparation.json'","'recipe-progress/preparation.json'").replace("O/'guest-signed/BENCH.EXE'","O/'guest-matrix-progress/BENCH.EXE'")
exec(compile(s,'prepare-progress-controls','exec'),dict(__file__=__file__,__name__='__main__'))
c=(O/'source/recipe_controls.py').read_text().replace("/'recipe-controls'","/'recipe-progress'")
needle="                if h.done>=phase:finished=True;break"
replacement="""                if phase==4 and tick%5==0:
                    save(str(case.relative_to(O)/'matrix-progress.json'),{'tick':tick,'pair':struct.unpack_from('<I',data,0x380)[0],'API_stage':struct.unpack_from('<I',data,0x384)[0],'header':data.hex(),'regs':c.command('regs')})
                if h.done>=phase:finished=True;break"""
assert needle in c;c=c.replace(needle,replacement)
# Give a slow path more time, while all host calls remain short and interruptible.
c=c.replace('for tick in range(120):','for tick in range(360):')
needle="        recipes=rpc('w9j metadata');"
c=c.replace(needle,"        if mail is not None:(case/'mailbox-final.bin').write_bytes(b.read_phys(mail,SIZE))\n"+needle,1)
(O/'source/recipe_progress.py').write_text(c,encoding='utf-8')
print('Prepared two fresh hidden diagnostic trials; earlier trials retained',flush=True)
