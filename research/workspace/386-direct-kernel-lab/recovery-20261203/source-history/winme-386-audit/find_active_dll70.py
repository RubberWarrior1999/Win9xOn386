from pathlib import Path
import struct,sys,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile,capstone
root=Path(__file__).resolve().parent;out=root/'reports/install-386-v2/boot-failure/post-setup-gray-live70'
pc=int(sys.argv[1],0)if len(sys.argv)>1 else int(json.loads((out/'snapshot.json').read_text())['registers']['pc'],16)
with(root/'vm70/Me - 386 - boot diagnosis/disk.img').open('rb')as f:
 m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
 rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;f.seek((start+res)*bps);fat=f.read(spf*bps)
 def chain(c,limit=0x1000000):
  r=b'';seen=set()
  while 2<=c<65520 and c not in seen and len(r)<limit:
   seen.add(c);f.seek((dsec+(c-2)*spc)*bps);r+=f.read(spc*bps);c=struct.unpack_from('<H',fat,c*2)[0]
  return r
 def walk(data,path,depth):
  for at in range(0,len(data),32):
   e=data[at:at+32]
   if len(e)<32 or not e[0]:break
   if e[0]==229 or e[11]==15 or e[11]&8:continue
   n=e[:8].decode('cp437').strip();x=e[8:11].decode('cp437').strip();name=n+('.'+x if x else '')
   if name in ['.','..']:continue
   c=struct.unpack_from('<H',e,26)[0]
   if e[11]&16:
    if depth<10:walk(chain(c),path+'/'+name,depth+1)
    continue
   if not name.endswith(('.DLL','.EXE','.OCX','.DRV')):continue
   h=chain(c,8192)
   if h[:2]!=b'MZ' or len(h)<64:continue
   p=struct.unpack_from('<I',h,60)[0]
   if p+120>len(h) or h[p:p+4]!=b'PE\0\0':continue
   base,size=struct.unpack_from('<I',h,p+24+28)[0],struct.unpack_from('<I',h,p+24+56)[0]
   if not base<=pc<base+size:continue
   binary=chain(c)[:struct.unpack_from('<I',e,28)[0]];pe=pefile.PE(data=binary)
   off=pe.get_offset_from_rva(pc-base);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
   print(path+'/'+name,hex(base),hex(pc-base),[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(binary[off:off+96],pc)])
   dest=out/'active-dlls'/name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(binary)
 f.seek(rsec*bps);walk(f.read(nr*32),'',0)
