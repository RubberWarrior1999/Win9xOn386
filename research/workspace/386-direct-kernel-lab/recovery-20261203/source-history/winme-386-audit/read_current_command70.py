"""Evaluate observed KERNEL32.GetCommandLineA loads from a read-only RAM capture."""
from pathlib import Path
import struct,sys,re
root=Path(__file__).resolve().parent;out=root/'reports/install-386-v2/boot-failure'/(sys.argv[1]if len(sys.argv)>1 else 'task-list-live70');ram=(out/'ram.bin').read_bytes()
u=lambda p:struct.unpack_from('<I',ram,p)[0]
def read(pd,va,n):
 r=b''
 while n:
  de=u(pd+(va>>22)*4)
  if not de&1 or(de&0xfffff000)>=len(ram):return r
  te=u((de&0xfffff000)+((va>>12)&1023)*4)
  if not te&1 or(te&0xfffff000)>=len(ram):return r
  p=(te&0xfffff000)+(va&4095);take=min(n,4096-(va&4095));r+=ram[p:p+take];va+=take;n-=take
 return r
def d(pd,va):
 b=read(pd,va,4);return struct.unpack('<I',b)[0]if len(b)==4 else 0
seen=set();pointers=set();pds=0
process_names=[b'rundll32',b'explorer.exe',b'scandskw',b'regfix',b'stmgr.exe']
for pd in range(0,len(ram),4096):
 if read(pd,0xbff60000,2)!=b'MZ'and read(pd,0xbff74d68,5)!=bytes.fromhex('a1f4bcfbbf'):continue
 pds+=1
 ptr=d(pd,0xbffbbcf4);pdb=d(pd,ptr)
 if not pdb:continue
 cmd=d(pd,pdb+0xc0)
 if not cmd:cmd=d(pd,d(pd,pdb+0x40)+8)
 pointers.add((hex(ptr),hex(pdb),hex(d(pd,pdb)),hex(cmd)))
 b=read(pd,cmd,512).split(b'\0')[0]
 if len(b)<3 or not all(32<=x<127 for x in b):continue
 executable=re.search(br'(?:[A-Za-z]:\\[^"\r\n]*?\\)?([A-Za-z0-9_~.-]+\.exe)',b,re.I)
 if executable:
  print('Current executable',executable.group(1).decode())
  fields=read(pd,cmd,512)
  modules=re.findall(br'[A-Za-z0-9_~.-]+\.(?:dll|inf|cab)',fields,re.I)
  if modules:print('Current startup modules',[m.decode()for m in modules])
 if not any(x in b.lower()for x in process_names):continue
 if b not in seen:
  print('PD',hex(pd),'PDB',hex(pdb),'command',b.decode());seen.add(b)
  if b'rundll32'in b.lower():
   extra=read(pd,cmd,512).split(b'\0')[1:]
   print('Split Java argument fields',[v.decode('cp1252',errors='replace')for v in extra if v and all(32<=x<127 for x in v)and any(w in v.lower()for w in [b'java',b'cab',b'pkgmgr'])])
print('Mapped page directories',pds,'pointer chains',pointers)
if '--current-only'in sys.argv:sys.exit(0)
pd=next(p for p in range(0,len(ram),4096)if read(p,0xbff60000,2)==b'MZ'or read(p,0xbff74d68,5)==bytes.fromhex('a1f4bcfbbf'))
for at in range(0,len(ram)-0xd0,4):
 head=u(at)
 if head&65535 not in (5,6)or head>>16>512:continue
 pointers_to_try=[u(at+0xc0),d(pd,u(at+0x40)+8)]
 for ptr in pointers_to_try:
  if not 0x400000<=ptr<0xc0000000:continue
  b=read(pd,ptr,512).split(b'\0')[0]
  if len(b)<3 or not all(32<=x<127 for x in b):continue
  if not any(x in b.lower()for x in process_names):continue
  if b not in seen:
   print('Candidate PDB physical',hex(at),'header',hex(head),'command',b.decode());seen.add(b)
   if b'rundll32'in b.lower():
    extra=read(pd,ptr,512).split(b'\0')[1:]
    print('Split startup fields',[v.decode('cp1252',errors='replace')for v in extra if v and all(32<=x<127 for x in v)and any(w in v.lower()for w in [b'.dll',b'.cab',b'pkgmgr',b'scandsk'])])
