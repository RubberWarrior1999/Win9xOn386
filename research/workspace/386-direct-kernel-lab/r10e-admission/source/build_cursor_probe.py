"""Legitimate cursor edge/clipping workloads, not calls into internal DIBENG offsets."""
from common import *
import sys
sys.path.insert(0,str(B/'source'));sys.path.insert(1,str(D/'source'))
s=(D/'source/generated_pixel_builder.py').read_text().replace('r10d-session','r10e-admission').replace('guest-expanded-pixels','guest-cursor')
needle="ib=bytearray(8192)";assert needle in s;s=s.replace(needle,"imports['KERNEL32.dll']+=['GetModuleHandleA'];imports['USER32.dll']+=['RegisterClassA','UnregisterClassA','DefWindowProcA','CreateCursor','CreateIconIndirect','DestroyCursor','SetCursor','PeekMessageA','DispatchMessageA'];imports['GDI32.dll']+=['CreateBitmap'];"+needle,1)
s=s.replace('for phase in range(1,13):','for phase in range(1,2):')
needle='  if phase==1:';assert needle in s
new=r'''
  if phase==1:
   wc=d+0xe400;icon=d+0xe440;msg=d+0xe480;log=d+0xe500;instance=d+0xe4e0
   code +=['push 0',call('GetModuleHandleA'),f'mov [{instance}],eax',f'mov [{wc+16}],eax']
   points=[(0,0),(1,1),(31,0),(0,31),(63,63),(639,0),(0,479),(639,479),(320,240)]
   for k,(width,height,coloured) in enumerate([(32,32,False),(32,32,True),(64,64,False)]):
    am=0xc000+k*0x400;xm=am+0x200;stride=(width+7)//8;db[am:am+stride*height]=b'\xff'*(stride*height)
    for y in range(height):
     for x in [y,width-1-y]:
      db[am+y*stride+x//8]&=~(0x80>>(x&7));db[xm+y*stride+x//8]|=0x80>>(x&7)
    cls=d+0xe800+k*32;name=('R10ECursor'+str(k)).encode()+b'\0';db[0xe800+k*32:0xe800+k*32+len(name)]=name
    for y in range(32):
     for x in range(32):struct.pack_into('<I',db,0xd000+4*(y*32+x),0xff0000 if (x^y)&1 else 0xff00)
    slot=log+k*64;code +=[f'mov dword ptr [{slot}],{width}',f'mov dword ptr [{slot+4}],{int(coloured)}']
    if coloured:
     code +=[f'push {d+0xd000}','push 32','push 1','push 32','push 32',call('CreateBitmap'),f'mov [{icon+16}],eax',f'mov [{slot+28}],eax',f'push {d+am}','push 1','push 1','push 32','push 32',call('CreateBitmap'),f'mov [{icon+12}],eax',f'mov [{slot+24}],eax',f'mov dword ptr [{icon}],0',f'mov dword ptr [{icon+4}],31',f'mov dword ptr [{icon+8}],31',f'push {icon}',call('CreateIconIndirect'),f'mov [{slot+8}],eax',f'push dword ptr [{icon+12}]',call('DeleteObject'),f'push dword ptr [{icon+16}]',call('DeleteObject')]
    else:code +=[f'push {d+xm}',f'push {d+am}',f'push {height}',f'push {width}','push 31','push 31',f'push dword ptr [{instance}]',call('CreateCursor'),f'mov [{slot+8}],eax']
    code +=[call('GetLastError'),f'mov [{slot+12}],eax',f'cmp dword ptr [{slot+8}],0',f'je cursor_done_{k}',f'mov eax,[{iats["DefWindowProcA"]}]',f'mov [{wc+4}],eax',f'mov eax,[{slot+8}]',f'mov [{wc+24}],eax','push 4',call('GetStockObject'),f'mov [{wc+28}],eax',f'mov dword ptr [{wc+36}],{cls}',f'push {wc}',call('RegisterClassA'),f'mov [{slot+16}],eax',call('GetLastError'),f'mov [{slot+32}],eax','push 0',f'push dword ptr [{instance}]','push 0','push 0','push 480','push 640','push 0','push 0','push 0x90000000',f'push {cls}',f'push {cls}','push 8',call('CreateWindowExA'),f'mov [{slot+20}],eax',call('GetLastError'),f'mov [{slot+36}],eax','push 1',call('ShowCursor'),f'mov [{slot+56}],eax']
    for repeat in range(8):
     for x,y in points:
      suffix=f'{k}_{repeat}_{x}_{y}'
      code +=[f'push dword ptr [{slot+8}]',call('SetCursor'),f'push {y}',f'push {x}',call('SetCursorPos'),'test eax,eax',f'jz cursor_move_failed_{suffix}',f'inc dword ptr [{slot+40}]',f'jmp cursor_move_accounted_{suffix}',f'cursor_move_failed_{suffix}:',f'inc dword ptr [{slot+44}]',f'cursor_move_accounted_{suffix}:','push 1','push 0','push 0','push 0',f'push {msg}',call('PeekMessageA'),'test eax,eax',f'jz cursor_nopump_{suffix}',f'inc dword ptr [{slot+48}]',f'push {msg}',call('DispatchMessageA'),f'cursor_nopump_{suffix}:',call('GdiFlush')]
    code +=[f'push dword ptr [{slot+20}]',call('DestroyWindow'),f'push dword ptr [{instance}]',f'push {cls}',call('UnregisterClassA'),f'push dword ptr [{slot+8}]',call('DestroyCursor'),f'cursor_done_{k}:']
   filename=d+0xe900;cursorfile=b'C:\\R10ECUR.BIN\0';db[0xe900:0xe900+len(cursorfile)]=cursorfile
   code +=['cld',f'mov esi,{log}',f'mov edi,{d+0x400}','mov ecx,192','rep movsb','push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {filename}',call('CreateFileA'),f'mov [{d+0xe4f0}],eax','push 0',f'push {d+0xe4f4}','push 192',f'push {log}','push eax',call('WriteFile'),f'push dword ptr [{d+0xe4f0}]',call('FlushFileBuffers'),f'push dword ptr [{d+0xe4f0}]',call('CloseHandle'),f'mov eax,[{log+40}]',f'add eax,[{log+64+40}]',f'add eax,[{log+128+40}]',f'mov [{rec+8}],eax']
  elif phase==99:
'''
s=s.replace(needle,new,1).replace("f'mov dword ptr [{d+12}],13'","f'mov dword ptr [{d+12}],2'")
dest=O/'source/generated_cursor_probe.py';dest.write_text(s,encoding='utf-8');exec(compile(s,str(dest),'exec'),{'__name__':'__main__','__file__':str(dest)})
