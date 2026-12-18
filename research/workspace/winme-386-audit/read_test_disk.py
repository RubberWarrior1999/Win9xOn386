from pathlib import Path
import struct,json,sys,re
root=Path(__file__).resolve().parent
label=sys.argv[1] if len(sys.argv)>1 else 'setup-386'
assert re.fullmatch('[a-z0-9-]+',label)
p=root/'vm'/label/'disk.img'
with p.open('rb') as f:
 mbr=f.read(512);start=struct.unpack_from('<I',mbr,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nfat=b[16];entries=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
 rootsec=start+res+nfat*spf;datasector=rootsec+(entries*32+bps-1)//bps
 f.seek((start+res)*bps);fat=f.read(spf*bps);f.seek(rootsec*bps);directory=f.read(entries*32)
 listing=[]
 for off in range(0,len(directory),32):
  e=directory[off:off+32]
  if e[0] in [0,229] or e[11]==15:continue
  name=e[:8].decode('cp437').strip()+'.'+e[8:11].decode('cp437').strip();listing.append({'name':name,'attribute':e[11],'size':struct.unpack_from('<I',e,28)[0]})
  if name=='BOOTLOG.TXT':
   size=struct.unpack_from('<I',e,28)[0];cluster=struct.unpack_from('<H',e,26)[0];out=bytearray();seen=set()
   while 2<=cluster<65520 and cluster not in seen:
    seen.add(cluster);f.seek((datasector+(cluster-2)*spc)*bps);out+=f.read(spc*bps);cluster=struct.unpack_from('<H',fat,cluster*2)[0]
   text=out[:size].decode('cp437');print(text);(root/'reports'/label/'bootlog.txt').write_text(text)
 print(json.dumps(listing,indent=2));(root/'reports'/label/'disk-root.json').write_text(json.dumps(listing,indent=2))
