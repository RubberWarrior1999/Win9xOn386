from pathlib import Path
import struct
root=Path(__file__).resolve().parent
with(root/'vm70/Me - 386 - boot diagnosis/disk.img').open('rb')as f:
 m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
 total=struct.unpack_from('<H',b,19)[0]or struct.unpack_from('<I',b,32)[0];rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps
 count=(total-(dsec-start))//spc;f.seek((start+res)*bps);fat=f.read(spf*bps)
 free=sum(struct.unpack_from('<H',fat,c*2)[0]==0 for c in range(2,count+2))
 print('Guest volume MiB',round(total*bps/1048576,2),'free MiB',round(free*spc*bps/1048576,2))
 def chain(c):
  r=b'';seen=set()
  while 2<=c<65520 and c not in seen:
   seen.add(c);f.seek((dsec+(c-2)*spc)*bps);r+=f.read(spc*bps);c=struct.unpack_from('<H',fat,c*2)[0]
  return r
 def walk(data,path,depth):
  for at in range(0,len(data),32):
   e=data[at:at+32]
   if len(e)<32 or not e[0]:break
   if e[0]==229 or e[11]==15 or e[11]&8:continue
   n=e[:8].decode('cp437').strip();x=e[8:11].decode('cp437').strip();name=n+('.'+x if x else '')
   if name in ['.','..']:continue
   c=struct.unpack_from('<H',e,26)[0];size=struct.unpack_from('<I',e,28)[0]
   if e[11]&16:
    if depth<10:walk(chain(c),path+'/'+name,depth+1)
   elif 'CATROOT'in path or name in ['WIN386.SWP','SYSTEM.DAT','USER.DAT','SFPLOG.TXT']:
    print(path+'/'+name,'bytes',size,'FAT last modified',hex(struct.unpack_from('<I',e,22)[0]))
 f.seek(rsec*bps);walk(f.read(nr*32),'',0)
