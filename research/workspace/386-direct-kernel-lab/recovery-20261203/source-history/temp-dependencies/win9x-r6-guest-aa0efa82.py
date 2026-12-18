from pathlib import Path
import sys,struct,json,hashlib
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r6/bench';O.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(R/'nt4-386-audit/tools/python'));import keystone
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
BASE=0x400000;IDATA=0x3000;DATA=0x4000
imports={'KERNEL32.dll':['Sleep','GetTickCount','CreateFileA','WriteFile','FlushFileBuffers','CloseHandle','ExitProcess'],'USER32.dll':['GetDC','ReleaseDC'],'GDI32.dll':['PatBlt','BitBlt','TextOutA','GetPixel']}
ib=bytearray(512);cursor=(len(imports)+1)*20;iats={}
def put(b):
 global cursor
 at=cursor
 if at+len(b)>len(ib):ib.extend(b'\0'*(at+len(b)-len(ib)))
 ib[at:at+len(b)]=b;cursor+=len(b);return IDATA+at
for n,(dll,names)in enumerate(imports.items()):
 dllname=put(dll.encode()+b'\0');hints=[]
 for name in names:
  if cursor&1:put(b'\0')
  hints.append(put(b'\0\0'+name.encode()+b'\0'))
 ilt=put(b''.join(struct.pack('<I',v)for v in hints)+b'\0'*4);iat=put(b''.join(struct.pack('<I',v)for v in hints)+b'\0'*4)
 for j,name in enumerate(names):iats[name]=BASE+iat+j*4
 struct.pack_into('<5I',ib,n*20,ilt,0,0,dllname,iat)
ib=ib[:cursor];d=BASE+DATA
call=lambda n:'call dword ptr ['+hex(iats[n])+']'
text=b'Am386 DX40 arithmetic / GDI test';db=bytearray(512);db[:8]=b'W9XBEN6\0';struct.pack_into('<I',db,8,1);db[256:256+len(text)]=text;db[320:333]=b'C:\\RESULT.BIN\0'
# Header: magic,version,complete, nine (operation,iterations,elapsed_ms,pixel) records.
code=['push 20000',call('Sleep'),'push 0',call('GetDC'),f'mov dword ptr [{d+200}],eax']
for trial in range(3):
 for kind,iters in enumerate([2000,2000,2000]):
  j=trial*3+kind;slot=d+16+j*16;loop=f'loop_{j}'
  code += [f'mov dword ptr [{slot}],{kind}',f'mov dword ptr [{slot+4}],{iters}',call('GetTickCount'),'mov esi,eax',f'mov ebx,{iters}',loop+':']
  if kind==0:
   code += ['push 0x42','push 64','push 128','push 80','push 80',f'push dword ptr [{d+200}]',call('PatBlt')]
  elif kind==1:
   code += ['push 0x660046','push 80','push 80',f'push dword ptr [{d+200}]','push 64','push 128','push 100','push 100',f'push dword ptr [{d+200}]',call('BitBlt')]
  else:code += [f'push {len(text)}',f'push {d+256}','push 160','push 40',f'push dword ptr [{d+200}]',call('TextOutA')]
  code += ['dec ebx',f'jnz {loop}',call('GetTickCount'),'sub eax,esi',f'mov dword ptr [{slot+8}],eax','push 80','push 80',f'push dword ptr [{d+200}]',call('GetPixel'),f'mov dword ptr [{slot+12}],eax']
code += [f'mov dword ptr [{d+12}],1',f'push dword ptr [{d+200}]','push 0',call('ReleaseDC'),'push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {d+320}',call('CreateFileA'),'mov ebx,eax','push 0',f'push {d+204}','push 160',f'push {d}','push ebx',call('WriteFile'),'push ebx',call('FlushFileBuffers'),'push ebx',call('CloseHandle'),'finished:','push 1000',call('Sleep'),'jmp finished']
machine=bytes(ks.asm(';\n'.join(code),addr=BASE+0x1000)[0]);assert len(machine)<0x2000
align=lambda n,a:(n+a-1)//a*a
headers=bytearray(0x400);headers[:2]=b'MZ';struct.pack_into('<I',headers,60,0x80);headers[0x80:0x84]=b'PE\0\0';struct.pack_into('<HHIIIHH',headers,0x84,0x14c,3,0,0,0,224,0x010f)
opt=0x98;struct.pack_into('<HBB9I',headers,opt,0x10b,6,0,align(len(machine),512),align(len(ib),512)+512,0,0x1000,0x1000,DATA,BASE,0x1000,512)
struct.pack_into('<6H',headers,opt+40,4,0,0,0,4,0);struct.pack_into('<4I',headers,opt+52,0,0x5000,0x400,0);struct.pack_into('<HH6I',headers,opt+68,2,0,0x100000,0x1000,0x100000,0x1000,0,16)
struct.pack_into('<II',headers,opt+104,IDATA,(len(imports)+1)*20)
rawat=0x400;payload=bytearray()
for n,(name,rva,b,attr)in enumerate([(b'.text',0x1000,machine,0x60000020),(b'.idata',IDATA,bytes(ib),0xc0000040),(b'.data',DATA,bytes(db),0xc0000040)]):
 size=align(len(b),512);off=0x178+n*40;struct.pack_into('<8s6I2HI',headers,off,name,len(b),rva,size,rawat,0,0,0,0,attr);payload+=b.ljust(size,b'\0');rawat+=size
dest=O/'BENCH.EXE';dest.write_bytes(headers+payload);(O/'guest-benchmark.json').write_text(json.dumps({'path':str(dest),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'imports':imports,'code_bytes':len(machine),'workload':'3 repetitions each: 2000 screen PatBlt(128x64 BLACKNESS), 2000 screen BitBlt(128x64 SRCINVERT), 2000 TextOutA. Guest GetTickCount elapsed; output C:\\RESULT.BIN. Offscreen host.','no_RDTSC':True},indent=2));print(str(dest),len(machine))
