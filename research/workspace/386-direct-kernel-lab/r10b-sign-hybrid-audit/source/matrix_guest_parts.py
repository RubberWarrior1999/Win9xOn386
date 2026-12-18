"""Deterministic32x32 DIBSection cross-format workload, with per-run disk report."""
import struct
FORMATS=[('mono1',1,0),('indexed4',4,0),('indexed8',8,0),('RGB555',16,0),('RGB565',16,3),('RGB24',24,0),('RGB32',32,0)]
def initialize(db,d):
    for index,(name,bpp,compression) in enumerate(FORMATS):
        at=0x4000+index*0x480;size=((32*bpp+31)//32)*4*32;colors=(1<<bpp) if bpp<=8 else 0
        struct.pack_into('<IiiHHIIIIII',db,at,40,32,-32,1,bpp,compression,size,0,0,colors,colors)
        if colors:
            for i in range(colors):
                v=i*255//(colors-1);struct.pack_into('<I',db,at+40+4*i,v*0x10101)
        if compression:struct.pack_into('<3I',db,at+40,0xf800,0x07e0,0x001f)
    db[0x67e0:0x67e8]=b'R10MTRX\0';struct.pack_into('<II',db,0x67f8,49,32)
    db[0x7300:0x7310]=b'C:\\R10MATRX.BIN\0'
def code(d,call,hdc,rec4):
    m=d+0x7000;records=d+0x6800;bmis=d+0x4000
    # scratch: srcDC,dstDC,srcBMP,dstBMP,srcBits,dstBits,srcBMI,dstBMI,
    # srcIndex,dstIndex,recordPointer,startErrors,fileHandle,bytesWritten.
    sdc,tdc,sbm,tbm,sbits,tbits,sbmi,tbmi,si,ti,rptr,errors,fh,written=[m+4*i for i in range(14)]
    out=['push ebp','push ebx','push esi','push edi',f'mov dword ptr [{si}],0','mx_source:',f'mov dword ptr [{ti}],0','mx_pair:']
    for offset in [sdc,tdc,sbm,tbm,sbits,tbits]:out+=[f'mov dword ptr [{offset}],0']
    out +=[f'mov eax,[{si}]','imul eax,eax,7',f'add eax,[{ti}]','shl eax,5',f'add eax,{records}',f'mov [{rptr}],eax','mov ebp,eax',f'mov eax,[{si}]','mov [ebp],eax',f'mov eax,[{ti}]','mov [ebp+4],eax',f'mov eax,[{d+24}]',f'mov [{errors}],eax',f'mov eax,[{si}]','imul eax,eax,0x480',f'add eax,{bmis}',f'mov [{sbmi}],eax',f'mov eax,[{ti}]','imul eax,eax,0x480',f'add eax,{bmis}',f'mov [{tbmi}],eax']
    for target,dc,bmi,bits in [('src',sdc,sbmi,sbits),('dst',tdc,tbmi,tbits)]:
        bmp=sbm if target=='src' else tbm
        out +=[f'push dword ptr [{hdc}]',call('CreateCompatibleDC'),f'mov [{dc}],eax','test eax,eax',f'jnz mx_{target}_dc_ok',f'inc dword ptr [{d+24}]','jmp mx_cleanup',f'mx_{target}_dc_ok:','push 0','push 0',f'push {bits}','push 0',f'push dword ptr [{bmi}]',f'push dword ptr [{dc}]',call('CreateDIBSection'),f'mov [{bmp}],eax','test eax,eax',f'jnz mx_{target}_bitmap_ok',f'inc dword ptr [{d+24}]','jmp mx_cleanup',f'mx_{target}_bitmap_ok:','push eax',f'push dword ptr [{dc}]',call('SelectObject'),'test eax,eax',f'jnz mx_{target}_selected',f'inc dword ptr [{d+24}]','jmp mx_cleanup',f'mx_{target}_selected:',f'mov edx,[{bmi}]','mov ecx,[edx+20]','shr ecx,2',f'mov edi,[{bits}]',f'mov eax,{0x5aa5f00f if target=="src" else 0}','rep stosd']
    out +=['push 0xcc0020','push 0','push 0',f'push dword ptr [{sdc}]','push 32','push 32','push 0','push 0',f'push dword ptr [{tdc}]',call('BitBlt'),'mov [ebp+8],eax','test eax,eax','jnz mx_bit_ok',f'inc dword ptr [{d+24}]','mx_bit_ok:',call('GdiFlush'),
      'push 0xcc0020','push -32','push -32','push 32','push 32',f'push dword ptr [{sdc}]','push 32','push 32','push 0','push 0',f'push dword ptr [{tdc}]',call('StretchBlt'),'mov [ebp+12],eax','test eax,eax','jnz mx_stretch_ok',f'inc dword ptr [{d+24}]','mx_stretch_ok:',call('GdiFlush'),
      'push 0','push 0',f'push dword ptr [{tdc}]',call('GetPixel'),'mov [ebp+16],eax','push 16','push 16',f'push dword ptr [{tdc}]',call('GetPixel'),'mov [ebp+20],eax',
      f'mov edx,[{tbmi}]','mov esi,0xffffffff','cmp word ptr [edx+14],32','jne mx_not32','mov esi,0x00ffffff','jmp mx_mask_done','mx_not32:','cmp word ptr [edx+14],16','jne mx_mask_done','cmp dword ptr [edx+16],0','jne mx_mask_done','mov esi,0x7fff7fff','mx_mask_done:','mov ecx,[edx+20]','shr ecx,2',f'mov edx,[{tbits}]','mov ebx,0x811c9dc5','mx_hash:','mov eax,[edx]','and eax,esi','xor ebx,eax','imul ebx,ebx,16777619','add edx,4','dec ecx','jnz mx_hash','mov [ebp+24],ebx','mx_cleanup:']
    for address,api in [(sdc,'DeleteDC'),(tdc,'DeleteDC'),(sbm,'DeleteObject'),(tbm,'DeleteObject')]:
        out +=[f'mov eax,[{address}]','test eax,eax',f'jz mx_skip_{address}','push eax',call(api),f'mx_skip_{address}:']
    out +=[f'mov eax,[{d+24}]',f'sub eax,[{errors}]','mov [ebp+28],eax',f'inc dword ptr [{ti}]',f'cmp dword ptr [{ti}],7','jb mx_pair',f'inc dword ptr [{si}]',f'cmp dword ptr [{si}],7','jb mx_source',
      f'mov esi,{d+0x3c0}',f'mov edi,{d+0x67e8}','mov ecx,16','rep movsb',
      'push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {d+0x7300}',call('CreateFileA'),f'mov [{fh}],eax','cmp eax,-1','jne mx_file_ok',f'inc dword ptr [{d+24}]','jmp mx_report_done','mx_file_ok:',
      'push 0',f'push {written}','push 1600',f'push {d+0x67e0}','push eax',call('WriteFile'),'test eax,eax','jnz mx_write_ok',f'inc dword ptr [{d+24}]','mx_write_ok:',f'cmp dword ptr [{written}],1600','je mx_file_complete',f'inc dword ptr [{d+24}]','mx_file_complete:',f'push dword ptr [{fh}]',call('FlushFileBuffers'),'test eax,eax','jnz mx_file_flushed',f'inc dword ptr [{d+24}]','mx_file_flushed:',f'push dword ptr [{fh}]',call('CloseHandle'),'mx_report_done:',
      f'mov dword ptr [{d+0x380}],49',f'mov dword ptr [{rec4+8}],106','pop edi','pop esi','pop ebx','pop ebp']
    return out
