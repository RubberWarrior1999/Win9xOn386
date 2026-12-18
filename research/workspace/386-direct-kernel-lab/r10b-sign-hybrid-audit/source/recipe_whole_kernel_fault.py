"""Private Ring0 demand-page recovery fixture for BOTH complete raster kernels.

This intentionally managed test page is unrelated to the Windows801EAFF0 fault.
No Windows page table or handler is modified.
"""
from pathlib import Path
O=Path(__file__).resolve().parent.parent
source=(O/'source/recipe_whole_kernel_timing.py').read_text()
source=source.replace("recipe-superopt/whole-kernel-timing","recipe-superopt/whole-kernel-fault")
injection=r'''
MAIL=0x60000;HANDLER=0x58000
FAULT_SETUP=['mov edi,0x100000','xor eax,eax','mov ecx,1024','rep stosd','mov edi,0x101000','mov eax,3','mov ecx,1024','fault_fill_pt:','stosd','add eax,0x1000','dec ecx','jnz fault_fill_pt','mov dword ptr [0x100000],0x101003','mov dword ptr [0x103070],0x00088000','mov dword ptr [0x103074],0x00058e00','mov word ptr [0x103800],0x7f','mov dword ptr [0x103802],0x103000','lidt [0x103800]',f'mov dword ptr [{MAIL+0x4000}],0','mov eax,0x100000','mov cr3,eax','mov eax,cr0','or eax,0x80000000','mov cr0,eax']
for variant in [0,1]:
    FAULT_SETUP += ['mov dword ptr [0x101208],0x82002','mov eax,cr3','mov cr3,eax','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov ebx,0x1234ffff','mov esi,0x80080','mov edi,0x82000','mov ebp,0x1337fffe','mov eax,0x89abcdef','push 2','popfd','mov dword ptr ss:[0],32',f'call {0x10100+variant*0x40}']
FAULT_HANDLER=['pushad','mov eax,cr2','and eax,0xfffff000','cmp eax,0x82000','jne unexpected_fault',f'mov ebx,[{MAIL+0x4000}]','cmp ebx,2','jae unexpected_fault','shl ebx,6',f'add ebx,{MAIL+0x4010}','lea esi,[esp+0x70000]','mov edi,ebx','mov ecx,48','rep movsb','mov eax,cr2','mov [ebx+48],eax','mov eax,cr3','mov [ebx+52],eax','mov eax,[0x101208]','mov [ebx+56],eax','mov dword ptr [0x101208],0x82003','mov eax,cr3','mov cr3,eax',f'inc dword ptr [{MAIL+0x4000}]','popad','add esp,4','iretd','unexpected_fault:',f'mov dword ptr [{MAIL+4}],3','cli','hlt','jmp unexpected_fault']
needle="'mov esp,0x20000','mov al,0xff'"
assert needle in s
s=s.replace(needle,"'mov esp,0x20000']+FAULT_SETUP+['mov al,0xff'",1)
needle='payload=image.ljust'
s=s.replace(needle,"machinecode=machinecode.ljust(0x8000,b'\\0')+bytes(K32.asm('; '.join(FAULT_HANDLER),addr=0x58000)[0]);assert len(machinecode)<MAIL-MAIN;payload=image.ljust",1)
ordinary_verify=verify_kernel
def verify_kernel(client):
    result=ordinary_verify(client)
    def read(a,n):return bytes.fromhex(client.command(f'memr {a} {n} bus 1')['data'])
    assert int.from_bytes(read(0x64000,4),'little')==2,'Expected one repaired page fault per kernel'
    import struct
    frames=[struct.unpack('<15I',read(0x64010+64*i,60)) for i in range(2)]
    assert frames[0][:8]==frames[1][:8],'Pre-fault GPRs differ'
    for i,f in enumerate(frames):
        assert f[8]==2 and f[9]==0x939 and f[10]&65535==[24,32][i] and f[12]==0x82000 and f[13]==0x100000 and f[14]==0x82002,f
    assert frames[0][11]==frames[1][11],'Saved canonical EFLAGS differ'
    result['private_page_fault_recovery']={'Ring':0,'count':2,'before_store_GPRs_equal':True,'saved_EFLAGS_equal':True,'frames':frames,'same_CR2_error_and_PTE_contract':True,'both_complete_raster_outputs_valid_after_retry':True,'paging_enabled':True,'not_a_Windows_COW_or_Ring3_test':True,'Windows_PTEs_modified':False}
    return result
'''
needle="ns={'__file__':__file__"
assert needle in source
source=source.replace(needle,injection+'\n'+needle,1)
source=source.replace("'verify_kernel':verify_kernel}","'verify_kernel':verify_kernel,'FAULT_SETUP':FAULT_SETUP,'FAULT_HANDLER':FAULT_HANDLER}",1)
exec(compile(source,'whole-raster-private-demand-page-fixture','exec'),dict(__name__='__main__',__file__=__file__))
