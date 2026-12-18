import matrix_guest_parts as original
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
