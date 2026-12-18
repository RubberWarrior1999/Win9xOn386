"""Small Win32 PE graphics workload; phase handshake gives independent counts."""
from pathlib import Path
import sys,struct,json,hashlib
P=Path(r'C:\Users\user\Downloads/386-direct-kernel-lab');O=P/'r10-performance-integration';sys.path.insert(0,str(P.parent/'nt4-386-audit/tools/python'));import keystone
def main():
 ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);BASE=0x400000;IDATA=0x3000;DATA=0x4000;d=BASE+DATA
 imports={'KERNEL32.dll':['Sleep','GetTickCount','VirtualLock'],'ADVAPI32.dll':['RegCreateKeyExA','RegQueryValueExA','RegSetValueExA','RegFlushKey','RegCloseKey'],'USER32.dll':['ExitWindowsEx','GetDC','ReleaseDC','SetCursorPos','ShowCursor'],'GDI32.dll':['PatBlt','BitBlt','TextOutA','GetPixel','CreateCompatibleDC','DeleteDC','CreateDIBSection','SelectObject','DeleteObject','CreateFontA','GetTextMetricsA']};ib=bytearray(2048);cursor=(len(imports)+1)*20;iats={}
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
 ib=ib[:cursor];call=lambda n:'call dword ptr ['+hex(iats[n])+']';db=bytearray(0x4000);db[:8]=b'W9XPR10\0';struct.pack_into('<I',db,8,1);text=b'Win9x Perf 1234567890';db[512:512+len(text)]=text;db[576:582]=b'Arial\0';struct.pack_into('<IiiHHIIIIII',db,0x1000,40,32,32,1,32,0,0,0,0,0,0)
 # Header: magic,version,phase,command,done,API_errors,cookie; phase records
 # at +64: start ticks,end ticks,operation count,finished,errors,pixel.
 hdc=d+256;memdc=d+260;bits=d+264;bmp=d+268;oldbmp=d+272;font=d+276;oldfont=d+280
 for at,textdata in [(1024,b'Display\\Settings\0'),(1100,b'DPILogicalX\0'),(1120,b'DPILogicalY\0'),(1140,b'DPIPhysicalX\0'),(1160,b'DPIPhysicalY\0'),(1200,b'W9P_R10_Prepared\0'),(1240,b'96\0')]:db[at:at+len(textdata)]=textdata
 struct.pack_into('<I',db,1260,1)
 code=['cld',f'push {len(db)}',f'push {d}',call('VirtualLock'),call('GetTickCount'),'xor eax,0x109898fe',f'mov [{d+28}],eax','push 10000',call('Sleep'),'push 0',call('GetDC'),f'mov [{hdc}],eax','test eax,eax','jnz screen_ok',f'inc dword ptr [{d+24}]','screen_ok:',f'push dword ptr [{hdc}]',call('CreateCompatibleDC'),f'mov [{memdc}],eax']
 key=d+300;typ=d+308;length=d+312;value=d+316
 pre=['push 0',f'push {key}','push 0','push 0xf003f','push 0','push 0','push 0',f'push {d+1024}','push 0x80000005',call('RegCreateKeyExA'),'test eax,eax','jz registry_open',f'inc dword ptr [{d+24}]','jmp registry_done','registry_open:',f'mov dword ptr [{length}],4',f'push {length}',f'push {value}',f'push {typ}','push 0',f'push {d+1200}',f'push dword ptr [{key}]',call('RegQueryValueExA'),'test eax,eax','jnz registry_prepare',f'cmp dword ptr [{value}],1','je registry_close','registry_prepare:']
 for k,at in enumerate([1100,1120,1140,1160]):
  pre+=['push 3',f'push {d+1240}','push 1','push 0',f'push {d+at}',f'push dword ptr [{key}]',call('RegSetValueExA'),'test eax,eax',f'jz registry_set_ok_{k}',f'inc dword ptr [{d+24}]',f'registry_set_ok_{k}:']
 pre+=['push 4',f'push {d+1260}','push 4','push 0',f'push {d+1200}',f'push dword ptr [{key}]',call('RegSetValueExA'),f'push dword ptr [{key}]',call('RegFlushKey'),'test eax,eax','jz registry_flushed',f'inc dword ptr [{d+24}]','registry_flushed:',f'push dword ptr [{key}]',call('RegCloseKey'),f'mov dword ptr [{d+12}],99','push 0','push 2',call('ExitWindowsEx'),'await_reboot:','push 100',call('Sleep'),'jmp await_reboot','registry_close:',f'push dword ptr [{key}]',call('RegCloseKey'),'registry_done:']
 insert=code.index('push 10000');code[insert:insert]=pre
 for phase in [1,5,6]:
  rec=d+64+(phase-1)*24;wait='wait_'+str(phase);loop='work_'+str(phase)
  code +=[f'mov dword ptr [{d+12}],{phase}',wait+':',f'cmp dword ptr [{d+16}],{phase}',f'je begin_{phase}','push 20',call('Sleep'),f'jmp {wait}',f'begin_{phase}:',call('GetTickCount'),f'mov [{rec}],eax',f'mov eax,[{d+24}]',f'mov [{rec+16}],eax']
  if phase==1:
   count=20;code +=[f'mov ebx,{count}',loop+':','push 0x42','push 64','push 128','push 80','push 80',f'push dword ptr [{hdc}]',call('PatBlt'),'test eax,eax',f'jnz pat_ok_{phase}',f'inc dword ptr [{d+24}]',f'pat_ok_{phase}:','push 0x660046','push 80','push 80',f'push dword ptr [{hdc}]','push 64','push 128','push 100','push 100',f'push dword ptr [{hdc}]',call('BitBlt'),'test eax,eax',f'jnz bit_ok_{phase}',f'inc dword ptr [{d+24}]',f'bit_ok_{phase}:',f'push {len(text)}',f'push {d+512}','push 160','push 40',f'push dword ptr [{hdc}]',call('TextOutA'),'dec ebx',f'jnz {loop}',f'mov dword ptr [{rec+8}],{count*3}']
  elif phase in[2,3,4]:
   bpp={2:24,3:32,4:8}[phase];count=8;code +=[f'mov word ptr [{d+0x1000+14}],{bpp}',f'mov dword ptr [{d+0x1000+32}],{256 if bpp==8 else 0}',f'mov edi,{d+0x1000+40}','xor ecx,ecx',f'palette_{phase}:','mov eax,ecx','imul eax,eax,0x10101','stosd','inc ecx','cmp ecx,256',f'jb palette_{phase}','push 0','push 0',f'push {bits}','push 0',f'push {d+0x1000}',f'push dword ptr [{hdc}]',call('CreateDIBSection'),f'mov [{bmp}],eax','test eax,eax',f'jnz dib_ok_{phase}',f'inc dword ptr [{d+24}]',f'jmp dib_skip_{phase}',f'dib_ok_{phase}:','push eax',f'push dword ptr [{memdc}]',call('SelectObject'),f'mov [{oldbmp}],eax',f'mov edi,[{bits}]','mov eax,0x00ff00ff',f'mov ecx,{bpp*32}','rep stosd',f'mov ebx,{count}',loop+':','push 0xcc0020','push 0','push 0',f'push dword ptr [{memdc}]','push 32','push 32','push 32','push 32',f'push dword ptr [{hdc}]',call('BitBlt'),'test eax,eax',f'jnz dib_bit_ok_{phase}',f'inc dword ptr [{d+24}]',f'dib_bit_ok_{phase}:','dec ebx',f'jnz {loop}',f'push dword ptr [{oldbmp}]',f'push dword ptr [{memdc}]',call('SelectObject'),f'push dword ptr [{bmp}]',call('DeleteObject'),f'dib_skip_{phase}:',f'mov dword ptr [{rec+8}],{count}']
  elif phase==5:
   count=12;code +=[f'mov ebx,{count}',loop+':',f'push {d+576}','push 0','push 0','push 0','push 0','push 0','push 0','push 0','push 0','push 400','push 0','push 0','push 0','mov eax,ebx','and eax,15','add eax,8','neg eax','push eax',call('CreateFontA'),f'mov [{font}],eax','test eax,eax','jnz font_ok',f'inc dword ptr [{d+24}]','jmp font_skip','font_ok:','push eax',f'push dword ptr [{hdc}]',call('SelectObject'),f'mov [{oldfont}],eax',f'push {len(text)}',f'push {d+512}','push 200','push 40',f'push dword ptr [{hdc}]',call('TextOutA'),f'push {d+768}',f'push dword ptr [{hdc}]',call('GetTextMetricsA'),f'push dword ptr [{oldfont}]',f'push dword ptr [{hdc}]',call('SelectObject'),f'push dword ptr [{font}]',call('DeleteObject'),'font_skip:','dec ebx',f'jnz {loop}',f'mov dword ptr [{rec+8}],{count}']
  else:
   count=60;code +=['push 1',call('ShowCursor'),f'mov ebx,{count}',loop+':','mov eax,ebx','and eax,255','add eax,16','push eax','mov eax,ebx','and eax,511','add eax,8','push eax',call('SetCursorPos'),'dec ebx',f'jnz {loop}',f'mov dword ptr [{rec+8}],{count}']
  code +=[call('GetTickCount'),f'mov [{rec+4}],eax',f'mov dword ptr [{rec+12}],1',f'mov eax,[{d+24}]',f'sub eax,[{rec+16}]',f'mov [{rec+16}],eax','push 32','push 32',f'push dword ptr [{hdc}]',call('GetPixel'),f'mov [{rec+20}],eax',f'mov dword ptr [{d+20}],{phase}']
 code +=[f'mov dword ptr [{d+12}],7','forever:','push 100',call('Sleep'),'jmp forever'];machine=bytes(ks.asm(';\n'.join(code),addr=BASE+0x1000)[0]);assert len(machine)<0x2000;align=lambda n:(n+511)&~511;headers=bytearray(0x400);headers[:2]=b'MZ';struct.pack_into('<I',headers,60,0x80);headers[0x80:0x84]=b'PE\0\0';struct.pack_into('<HHIIIHH',headers,0x84,0x14c,3,0,0,0,224,0x010f);opt=0x98;struct.pack_into('<HBB9I',headers,opt,0x10b,6,0,align(len(machine)),align(len(ib))+len(db),0,0x1000,0x1000,DATA,BASE,0x1000,512);struct.pack_into('<6H',headers,opt+40,4,0,0,0,4,0);struct.pack_into('<4I',headers,opt+52,0,0x8000,0x400,0);struct.pack_into('<HH6I',headers,opt+68,2,0,0x100000,0x1000,0x100000,0x1000,0,16);struct.pack_into('<II',headers,opt+104,IDATA,(len(imports)+1)*20);payload=bytearray();rawat=0x400
 for n,(name,rva,raw,attrs)in enumerate([(b'.text',0x1000,machine,0x60000020),(b'.idata',IDATA,bytes(ib),0xc0000040),(b'.data',DATA,bytes(db),0xc0000040)]):
  size=align(len(raw));struct.pack_into('<8s6I2HI',headers,0x178+n*40,name,len(raw),rva,size,rawat,0,0,0,0,attrs);payload+=raw.ljust(size,b'\0');rawat+=size
 guest=O/'guest-r5';guest.mkdir(exist_ok=True);dest=guest/'BENCH.EXE';dest.write_bytes(headers+payload);(guest/'assembly.txt').write_text(';\n'.join(code),encoding='utf-8');(guest/'build.json').write_text(json.dumps({'path':str(dest),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'code_bytes':len(machine),'imports':imports,'phases':{'1':'500 each screen PatBlt, BitBlt, TextOutA','2':'400 DIB24 BitBlt','3':'400 DIB32 BitBlt','4':'400 DIB8 BitBlt','5':'96 CreateFontA/TextOutA/GetTextMetricsA','6':'600 SetCursorPos'},'measurement':'Host entry counters; phase GetTickCount and API error counts are separate controls. Not a representative application mix.'},indent=2),encoding='utf-8');print('Built Windows graphics profile workload',len(machine),'code bytes',flush=True)
if __name__=='__main__':main()
