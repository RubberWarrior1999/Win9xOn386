from pathlib import Path
import shutil,struct
root=Path(__file__).resolve().parent;src=root/'vm/setup-386';vm=root/'vm/setup-386-v1'
assert not vm.exists(),'Do not overwrite an existing retry VM'
vm.mkdir(parents=True);shutil.copy2(src/'boot.img',vm/'boot.img');shutil.copytree(src/'nvr',vm/'nvr');shutil.copyfile(src/'disk.img',vm/'disk.img')
# Clear only the FATs and root directory of this newly copied disposable disk.
with (vm/'disk.img').open('r+b') as f:
 mbr=f.read(512);start=struct.unpack_from('<I',mbr,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];res=struct.unpack_from('<H',b,14)[0];spf=struct.unpack_from('<H',b,22)[0];nfat=b[16];entries=struct.unpack_from('<H',b,17)[0]
 for i in range(nfat):f.seek((start+res+i*spf)*bps);f.write(b'\xf8\xff\xff\xff'+bytes(spf*bps-4))
 f.seek((start+res+nfat*spf)*bps);f.write(bytes(entries*32))
cfg=(src/'86box.cfg').read_text().replace('Windows Me (101 - Retail Full).iso','Windows Me - 386 installer experimental.iso')
cfg='\n'.join(x for x in cfg.splitlines() if not x.startswith('uuid ='))+'\n'
(vm/'86box.cfg').write_text(cfg)
print(vm)
