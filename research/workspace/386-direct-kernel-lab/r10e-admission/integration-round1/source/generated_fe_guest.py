"""Small Win32 PE graphics workload; phase handshake gives independent counts."""
from pathlib import Path
import sys,struct,json,hashlib
P=Path(r'C:\Users\user\Downloads/386-direct-kernel-lab');O=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10e-admission/integration-round1');sys.path.insert(0,str(P.parent/'nt4-386-audit/tools/python'));import keystone
import matrix_guest_corrected as MATRIX
import expanded_graphics_pixels as EXT
def main():
 ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);BASE=0x400000;IDATA=0x10000;DATA=0x12000;d=BASE+DATA
 imports={'KERNEL32.dll':['FlushFileBuffers','GetSystemInfo','Sleep','GetTickCount','VirtualLock','GetFileAttributesA','CreateFileA','CloseHandle','WinExec','GetLastError','WriteFile'],'SETUPAPI.dll':['SetupDiGetClassDevsA','SetupDiEnumDeviceInfo','SetupDiSetDeviceRegistryPropertyA','SetupDiGetDeviceInstallParamsA','SetupDiSetDeviceInstallParamsA','SetupDiBuildDriverInfoList','SetupDiSelectBestCompatDrv','SetupDiCallClassInstaller','SetupDiDestroyDeviceInfoList'],'ADVAPI32.dll':['RegCreateKeyExA','RegSetValueExA','RegFlushKey','RegCloseKey'],'USER32.dll':['EnumDisplaySettingsA','ChangeDisplaySettingsA','ExitWindowsEx','FindWindowA','FindWindowExA','SendMessageA','SetWindowPos','GetDC','ReleaseDC','SetCursorPos','ShowCursor'],'GDI32.dll':['GdiFlush','StretchBlt','GetDeviceCaps','PatBlt','BitBlt','TextOutA','GetPixel','CreateCompatibleDC','DeleteDC','CreateDIBSection','SetDIBitsToDevice','SelectObject','DeleteObject','CreateFontA','GetTextMetricsA']};imports.pop('SETUPAPI.dll');imports.pop('ADVAPI32.dll');imports['GDI32.dll']+=EXT.APIS;imports['USER32.dll']+=EXT.USER_APIS;imports['KERNEL32.dll']+=['GetModuleHandleA'];imports['USER32.dll']+=['RegisterClassA','UnregisterClassA','DefWindowProcA','CreateCursor','CreateIconIndirect','DestroyCursor','SetCursor','PeekMessageA','DispatchMessageA'];imports['GDI32.dll']+=['CreateBitmap'];ib=bytearray(8192);cursor=(len(imports)+1)*20;iats={}
 def put(value):
  nonlocal cursor
  at=cursor;ib[at:at+len(value)]=value;cursor+=len(value);return IDATA+at
 for n,(dll,names)in enumerate(imports.items()):
  dllname=put(dll.encode()+b'\0');hints=[]
  for name in names:
   if cursor&1:put(b'\0')
   hints.append(put(b'\0\0'+name.encode()+b'\0'))
  ilt=put(b''.join(struct.pack('<I',x)for x in hints)+bytes(4));iat=put(b''.join(struct.pack('<I',x)for x in hints)+bytes(4));struct.pack_into('<5I',ib,n*20,ilt,0,0,dllname,iat)
  for j,name in enumerate(names):iats[name]=BASE+iat+j*4
 ib=ib[:cursor];call=lambda n:'call dword ptr ['+hex(iats[n])+']';db=bytearray(0x20000);db[:8]=b'W9XPR10\0';struct.pack_into('<I',db,8,1);text=b'Win9x Perf 1234567890';db[512:512+len(text)]=text;db[576:582]=b'Arial\0';struct.pack_into('<IiiHHIIIIII',db,0x1000,40,32,32,1,32,0,0,0,0,0,0)
 MATRIX.initialize(db,d)
 EXT.initialize(db,d)
 # Header: magic,version,phase,command,done,API_errors,cookie; phase records
 # at +64: start ticks,end ticks,operation count,finished,errors,pixel.
 hdc=d+256;memdc=d+260;bits=d+264;bmp=d+268;oldbmp=d+272;font=d+276;oldfont=d+280
 code=['cld',f'push {len(db)}',f'push {d}',call('VirtualLock'),f'mov [{d+0x3e4}],eax',f'mov eax,[{d+960}]','xor eax,2654435769',f'mov [{d+976}],eax',f'mov eax,[{d+964}]','xor eax,2782315505',f'mov [{d+980}],eax',f'mov eax,[{d+968}]','xor eax,324508639',f'mov [{d+984}],eax',f'mov eax,[{d+972}]','xor eax,3221344269',f'mov [{d+988}],eax',call('GetTickCount'),'xor eax,0x109898fe',f'mov [{d+28}],eax','push 10000',call('Sleep'),'push 0',call('GetDC'),f'mov [{hdc}],eax','test eax,eax','jnz screen_ok',f'inc dword ptr [{d+24}]','screen_ok:',f'push dword ptr [{hdc}]',call('CreateCompatibleDC'),f'mov [{memdc}],eax']

 cursor_data=0x600
 def string(value):
  nonlocal_dummy=None
  global_unused=0
  return value
 strings={};data_at=0x600
 def cstring(value):
  nonlocal data_at
  if value in strings:return strings[value]
  raw=value.encode('ascii')+bytes([0]);at=data_at;db[at:at+len(raw)]=raw;data_at+=len(raw);assert data_at<0x1000;strings[value]=d+at;return d+at
 marker=cstring(r'C:\R10B.VGA');notepad=cstring(r'notepad.exe C:\R10B.TXT');mine=cstring('winmine.exe');notetitle=cstring('R10B - Notepad');minetitle=cstring('Minesweeper');editclass=cstring('Edit');key=d+300
 pre=[f'push {marker}',call('GetFileAttributesA'),'cmp eax,-1','jne driver_configured']

 code +=[f'push {d+0x3500}',call('GetSystemInfo'),f'mov eax,[{d+0x3500+24}]',f'mov [{d+48}],eax',f'movzx eax,word ptr [{d+0x3500+32}]',f'mov [{d+52}],eax',f'movzx eax,word ptr [{d+0x3500+34}]',f'mov [{d+56}],eax']
 for cap,at in [(12,32),(8,36),(10,40),(14,44)]:code +=[f'push {cap}',f'push dword ptr [{hdc}]',call('GetDeviceCaps'),f'mov [{d+at}],eax']

 for phase in range(1,13):
  rec=d+64+(phase-1)*24 if phase<=8 else d+0xa00+(phase-9)*24;wait='wait_'+str(phase);loop='work_'+str(phase)
  code +=[f'mov dword ptr [{d+12}],{phase}',wait+':',f'inc dword ptr [{d+0x3e0}]',f'cmp dword ptr [{d+16}],{phase}',f'je begin_{phase}','push 20',call('Sleep'),f'jmp {wait}',f'begin_{phase}:',f'mov dword ptr [{d+0x3a0}],{phase<<24}',call('GetTickCount'),f'mov [{rec}],eax',f'mov eax,[{d+24}]',f'mov [{rec+16}],eax']
  if phase==1:
   count=20;code +=[f'mov ebx,{count}',loop+':','push 0x42','push 64','push 128','push 80','push 80',f'push dword ptr [{hdc}]',call('PatBlt'),'test eax,eax',f'jnz pat_ok_{phase}',f'inc dword ptr [{d+24}]',f'pat_ok_{phase}:','push 0x660046','push 80','push 80',f'push dword ptr [{hdc}]','push 64','push 128','push 100','push 100',f'push dword ptr [{hdc}]',call('BitBlt'),'test eax,eax',f'jnz bit_ok_{phase}',f'inc dword ptr [{d+24}]',f'bit_ok_{phase}:',f'push {len(text)}',f'push {d+512}','push 160','push 40',f'push dword ptr [{hdc}]',call('TextOutA'),'dec ebx',f'jnz {loop}',f'mov dword ptr [{rec+8}],{count*3}']
  elif phase in[2,3,4]:
   bpp={2:24,3:16,4:8}[phase];count=8;code +=[f'mov word ptr [{d+0x1000+14}],{bpp}',f'mov dword ptr [{d+0x1000+32}],{256 if bpp==8 else 0}',f'mov edi,{d+0x1000+40}','xor ecx,ecx',f'palette_{phase}:','mov eax,ecx','imul eax,eax,0x10101','stosd','inc ecx','cmp ecx,256',f'jb palette_{phase}',f'mov edi,{d+0x2000}','mov eax,0x00ff00ff',f'mov ecx,{bpp*32}','rep stosd',f'mov ebx,{count}',loop+':','push 0',f'push {d+0x1000}',f'push {d+0x2000}','push 32','push 0','push 0','push 0','push 32','push 32','push 32','push 32',f'push dword ptr [{hdc}]',call('SetDIBitsToDevice'),'test eax,eax',f'jnz dib_bit_ok_{phase}',f'inc dword ptr [{d+24}]',f'dib_bit_ok_{phase}:','dec ebx',f'jnz {loop}',f'mov dword ptr [{rec+8}],{count}']
   if phase==4:code+=MATRIX.code(d,call,hdc,rec)
  elif phase==5:
   count=12;code +=[f'mov ebx,{count}',loop+':',f'push {d+576}','push 0','push 0','push 0','push 0','push 0','push 0','push 0','push 0','push 400','push 0','push 0','push 0','mov eax,ebx','and eax,15','add eax,8','neg eax','push eax',call('CreateFontA'),f'mov [{font}],eax','test eax,eax','jnz font_ok',f'inc dword ptr [{d+24}]','jmp font_skip','font_ok:','push eax',f'push dword ptr [{hdc}]',call('SelectObject'),f'mov [{oldfont}],eax',f'push {len(text)}',f'push {d+512}','push 200','push 40',f'push dword ptr [{hdc}]',call('TextOutA'),f'push {d+768}',f'push dword ptr [{hdc}]',call('GetTextMetricsA'),f'push dword ptr [{oldfont}]',f'push dword ptr [{hdc}]',call('SelectObject'),f'push dword ptr [{font}]',call('DeleteObject'),'font_skip:','dec ebx',f'jnz {loop}',f'mov dword ptr [{rec+8}],{count}']

  elif phase==6:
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
      code +=[f'mov dword ptr [{d+0x3a0}],{(6<<24)|(k*72+repeat*9+points.index((x,y))+1)}']
      code +=[f'push dword ptr [{slot+8}]',call('SetCursor'),f'push {y}',f'push {x}',call('SetCursorPos'),'test eax,eax',f'jz cursor_move_failed_{suffix}',f'inc dword ptr [{slot+40}]',f'jmp cursor_move_accounted_{suffix}',f'cursor_move_failed_{suffix}:',f'inc dword ptr [{slot+44}]',f'cursor_move_accounted_{suffix}:','push 1','push 0','push 0','push 0',f'push {msg}',call('PeekMessageA'),'test eax,eax',f'jz cursor_nopump_{suffix}',f'inc dword ptr [{slot+48}]',f'push {msg}',call('DispatchMessageA'),f'cursor_nopump_{suffix}:',call('GdiFlush')]
    code +=[f'push dword ptr [{slot+20}]',call('DestroyWindow'),f'push dword ptr [{instance}]',f'push {cls}',call('UnregisterClassA'),f'push dword ptr [{slot+8}]',call('DestroyCursor'),f'cursor_done_{k}:']
   filename=d+0xe900;cursorfile=b'C:\\R10ECUR.BIN\0';db[0xe900:0xe900+len(cursorfile)]=cursorfile
   code +=['cld',f'mov esi,{log}',f'mov edi,{d+0x400}','mov ecx,192','rep movsb','push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {filename}',call('CreateFileA'),f'mov [{d+0xe4f0}],eax','push 0',f'push {d+0xe4f4}','push 192',f'push {log}','push eax',call('WriteFile'),f'push dword ptr [{d+0xe4f0}]',call('FlushFileBuffers'),f'push dword ptr [{d+0xe4f0}]',call('CloseHandle'),f'mov eax,[{log+40}]',f'add eax,[{log+64+40}]',f'add eax,[{log+128+40}]',f'mov [{rec+8}],eax']

  elif phase==7:
   count=20;code+=['push 1',f'push {notepad}',call('WinExec'),'push 2000',call('Sleep'),f'push {notetitle}','push 0',call('FindWindowA'),f'mov [{font}],eax','test eax,eax','jnz note_found',f'inc dword ptr [{d+24}]','jmp note_done','note_found:','push 0',f'push {editclass}','push 0','push eax',call('FindWindowExA'),f'mov [{oldfont}],eax',f'mov ebx,{count}',loop+':','push 0','push 220','push 400','push 40','mov eax,ebx','and eax,31','add eax,20','push eax','push 0',f'push dword ptr [{font}]',call('SetWindowPos'),'push 12','push 0','push 0xb6',f'push dword ptr [{oldfont}]',call('SendMessageA'),'push 30',call('Sleep'),'dec ebx',f'jnz {loop}','push 0','push 0','push 0x10',f'push dword ptr [{font}]',call('SendMessageA'),'note_done:',f'mov dword ptr [{rec+8}],{count}']
  elif phase==8:
   count=12;code+=['push 1',f'push {mine}',call('WinExec'),'push 2000',call('Sleep'),f'push {minetitle}','push 0',call('FindWindowA'),f'mov [{font}],eax','test eax,eax','jnz mine_found',f'inc dword ptr [{d+24}]','jmp mine_done','mine_found:',f'mov ebx,{count}',loop+':','push 0x480010','push 1','push 0x201',f'push dword ptr [{font}]',call('SendMessageA'),'push 0x480010','push 0','push 0x202',f'push dword ptr [{font}]',call('SendMessageA'),'push 40',call('Sleep'),'dec ebx',f'jnz {loop}','push 0','push 0','push 0x10',f'push dword ptr [{font}]',call('SendMessageA'),'mine_done:',f'mov dword ptr [{rec+8}],{count}']

  elif phase>=9:
   code+=EXT.phase(phase,d,call,hdc,rec)

  code +=[call('GetTickCount'),f'mov [{rec+4}],eax',f'mov dword ptr [{rec+12}],1',f'mov eax,[{d+24}]',f'sub eax,[{rec+16}]',f'mov [{rec+16}],eax','push 32','push 32',f'push dword ptr [{hdc}]',call('GetPixel'),f'mov [{rec+20}],eax',f'mov dword ptr [{d+20}],{phase}']
 code +=[f'mov dword ptr [{d+12}],13','forever:',f'inc dword ptr [{d+0x3e0}]',f'cmp dword ptr [{d+16}],13','je native_shutdown','push 100',call('Sleep'),'jmp forever'];code+=['native_shutdown:',f'mov dword ptr [{d+16}],0',f'mov dword ptr [{d+12}],14','push 0','push 1',call('ExitWindowsEx'),f'mov [{d+0xba4}],eax',call('GetLastError'),f'mov [{d+0xba8}],eax','shutdown_wait:','push 100',call('Sleep'),'jmp shutdown_wait'];code+=EXT.helpers(d,call,hdc);(O/'guest-expanded-pixels').mkdir(exist_ok=True);(O/'guest-expanded-pixels/assembly-attempt.txt').write_text('\n'.join(code),encoding='utf-8');machine=bytes(ks.asm(';\n'.join(code),addr=BASE+0x1000)[0]);assert len(machine)<0xf000;align=lambda n:(n+511)&~511;headers=bytearray(0x400);headers[:2]=b'MZ';struct.pack_into('<I',headers,60,0x80);headers[0x80:0x84]=b'PE\0\0';struct.pack_into('<HHIIIHH',headers,0x84,0x14c,3,0,0,0,224,0x010f);opt=0x98;struct.pack_into('<HBB9I',headers,opt,0x10b,6,0,align(len(machine)),align(len(ib))+len(db),0,0x1000,0x1000,DATA,BASE,0x1000,512);struct.pack_into('<6H',headers,opt+40,4,0,0,0,4,0);struct.pack_into('<4I',headers,opt+52,0,0x32000,0x400,0);struct.pack_into('<HH6I',headers,opt+68,2,0,0x100000,0x1000,0x100000,0x1000,0,16);struct.pack_into('<II',headers,opt+104,IDATA,(len(imports)+1)*20);payload=bytearray();rawat=0x400
 for n,(name,rva,raw,attrs)in enumerate([(b'.text',0x1000,machine,0x60000020),(b'.idata',IDATA,bytes(ib),0xc0000040),(b'.data',DATA,bytes(db),0xc0000040)]):
  size=align(len(raw));struct.pack_into('<8s6I2HI',headers,0x178+n*40,name,len(raw),rva,size,rawat,0,0,0,0,attrs);payload+=raw.ljust(size,b'\0');rawat+=size
 guest=O/'guest-expanded-pixels';guest.mkdir(exist_ok=True);dest=guest/'BENCH.EXE';dest.write_bytes(headers+payload);(guest/'assembly.txt').write_text(';\n'.join(code),encoding='utf-8');(guest/'build.json').write_text(json.dumps({'path':str(dest),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'code_bytes':len(machine),'imports':imports,'phases':{'1':'500 each screen PatBlt, BitBlt, TextOutA','2':'400 DIB24 BitBlt','3':'400 DIB32 BitBlt','4':'400 DIB8 BitBlt','5':'96 CreateFontA/TextOutA/GetTextMetricsA','6':'600 SetCursorPos'},'measurement':'Host entry counters; phase GetTickCount and API error counts are separate controls. Not a representative application mix.'},indent=2),encoding='utf-8');print('Built Windows graphics profile workload',len(machine),'code bytes',flush=True)
if __name__=='__main__':main()
