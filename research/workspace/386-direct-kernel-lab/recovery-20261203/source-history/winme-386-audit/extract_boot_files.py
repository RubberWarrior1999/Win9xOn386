"""Read installed boot files from the experiment's FAT16 image."""
from pathlib import Path
import struct, json, hashlib
root = Path(__file__).resolve().parent
out = root / 'reports/install-386-v2/boot-failure/installed'
out.mkdir(exist_ok=True)
with (root/'vm/install-386-v2/disk.img').open('rb') as f:
    m=f.read(512); start=struct.unpack_from('<I',m,454)[0]; f.seek(start*512); b=f.read(512)
    bps=struct.unpack_from('<H',b,11)[0]; spc=b[13]; res=struct.unpack_from('<H',b,14)[0]; nf=b[16]; nr=struct.unpack_from('<H',b,17)[0]; spf=struct.unpack_from('<H',b,22)[0]
    rsec=start+res+nf*spf; dsec=rsec+(nr*32+bps-1)//bps
    f.seek((start+res)*bps); fat=f.read(spf*bps)
    def chain(c):
        data=bytearray(); seen=set()
        while 2<=c<65520 and c not in seen:
            seen.add(c); f.seek((dsec+(c-2)*spc)*bps); data+=f.read(spc*bps); c=struct.unpack_from('<H',fat,c*2)[0]
        return data
    def entries(data):
        ret=[]
        for off in range(0,len(data),32):
            e=data[off:off+32]
            if len(e)<32 or not e[0]: break
            if e[0]==229 or e[11]==15 or e[11]&8: continue
            n=e[:8].decode('cp437').strip(); x=e[8:11].decode('cp437').strip()
            ret.append({'name':n+('.'+x if x else ''),'attr':e[11],'cluster':struct.unpack_from('<H',e,26)[0],'size':struct.unpack_from('<I',e,28)[0]})
        return ret
    f.seek(rsec*bps); rootdir=entries(f.read(nr*32))
    listing={}; extracted=[]
    def walk(directory,path,depth):
        listing[path]=directory
        for e in directory:
            if e['name'] in ['.','..']: continue
            if e['attr']&16:
                if depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']: walk(entries(chain(e['cluster'])),path+'/'+e['name'],depth+1)
            elif e['name'] in ['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']:
                data=bytes(chain(e['cluster']))[:e['size']]
                dest=out / (path+'/'+e['name']).lstrip('/')
                dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(data)
                extracted.append({'path':path+'/'+e['name'],'size':len(data),'sha256':hashlib.sha256(data).hexdigest()})
    walk(rootdir,'',0)
    (out.parent/'installed-files.json').write_text(json.dumps({'listing':listing,'extracted':extracted},indent=2))
    print(json.dumps(extracted,indent=2))
