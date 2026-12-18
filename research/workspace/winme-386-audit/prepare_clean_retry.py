"""Create a new blank disk; preserve the failed installation unchanged."""
from pathlib import Path
import struct, shutil, sys, re
sys.path.insert(0, r'C:\Users\user\Downloads\win98se-386-audit')
from fat_image import FATImage
root = Path(__file__).resolve().parent
old = root / 'vm/install-386-v1'
vm = root / 'vm/install-386-v2'
assert not vm.exists(), 'Do not overwrite a previous retry'
vm.mkdir()
shutil.copytree(old / 'nvr', vm / 'nvr')
cfg = '\n'.join(line for line in (old / '86box.cfg').read_text().splitlines() if not line.startswith('uuid =')) + '\n'
(vm / '86box.cfg').write_text(cfg)
with (root / 'vm/setup-386/disk.img').open('rb') as src:
    initial = src.read(512)
    start = struct.unpack_from('<I', initial, 454)[0]
    src.seek(start * 512)
    vbr = src.read(512)
patched = (root / 'reports/install-386-v1/recovery-mbr-patched.bin').read_bytes()
assert initial[446:] == patched[446:]
with (vm / 'disk.img').open('wb') as dest:
    dest.truncate(528482304)
    dest.seek(0)
    dest.write(patched)
    dest.seek(start * 512)
    dest.write(vbr)
    for i in range(vbr[16]):
        dest.seek((start + struct.unpack_from('<H', vbr, 14)[0] + i * struct.unpack_from('<H', vbr, 22)[0]) * 512)
        dest.write(bytes.fromhex('f8ffffff'))
floppy = FATImage((old / 'boot.img').read_bytes())
inf = floppy.read('MSBATCH.INF').decode('ascii')
inf = re.sub(r'(?im)^Express=1\s*$', 'Express=0', inf)
inf = re.sub(r'(?ims)^\[NameAndOrg\]\r?\n.*?(?=^\[|\Z)', '[NameAndOrg]\r\nName=""\r\nOrg=""\r\nDisplay=1\r\n', inf)
assert '386 Test' not in inf and 'Org="Lab"' not in inf
assert 'ProductKey=' not in inf
inf = inf.replace('[Setup]\r\n', '[Setup]\r\nProductKey="[REDACTED-PRODUCT-KEY]"\r\n')
floppy.write('MSBATCH.INF', inf.encode('ascii'))
(vm / 'boot.img').write_bytes(floppy.d)
(root / 'reports/install-386-v2').mkdir()
print('Prepared a blank disk and local setup answer file:', vm)
