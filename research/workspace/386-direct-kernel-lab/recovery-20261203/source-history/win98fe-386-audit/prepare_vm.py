"""Prepare an isolated 386 VM for the patched Windows 98 FE installer."""
from pathlib import Path
import shutil, struct, sys, uuid
sys.path.insert(0, r'C:\Users\user\Downloads\win98se-386-audit')
from fat_image import FATImage

root = Path(__file__).resolve().parent
me = root.parent / 'winme-386-audit'
old = me / 'vm/install-386-v1'
vm = root / 'vm/Windows 98 FE - 386'
emu = root / 'emulator'
assert not vm.exists(), 'Preserve existing VM'
vm.mkdir(parents=True)
emu.mkdir(exist_ok=True)
shutil.copytree(me / 'vm/setup-386-v1/nvr', vm / 'nvr')
ident = str(uuid.uuid4())
cfg = '\n'.join(line for line in (old / '86box.cfg').read_text().splitlines() if not line.startswith('uuid =')) + '\n'
cfg = cfg.replace('Windows Me - 386 installer experimental.iso', 'Windows 98 FE - 386 installer experimental.iso')
cfg = cfg.replace('[General]\n', f'[General]\nuuid = {ident}\n')
(vm / '86box.cfg').write_text(cfg)
with (me / 'vm/setup-386/disk.img').open('rb') as src:
    initial = src.read(512)
    start = struct.unpack_from('<I', initial, 454)[0]
    src.seek(start * 512)
    vbr = src.read(512)
mbr = (me / 'reports/install-386-v1/recovery-mbr-patched.bin').read_bytes()
assert initial[446:] == mbr[446:]
with (vm / 'disk.img').open('wb') as dest:
    dest.truncate(528482304)
    dest.seek(0)
    dest.write(mbr)
    dest.seek(start * 512)
    dest.write(vbr)
    for i in range(vbr[16]):
        dest.seek((start + struct.unpack_from('<H', vbr, 14)[0] + i * struct.unpack_from('<H', vbr, 22)[0]) * 512)
        dest.write(bytes.fromhex('f8ffffff'))
floppy = FATImage((old / 'boot.img').read_bytes())
inf = '\n'.join([
    '[BatchSetup]', 'Version=3.0 (32-bit)', '[Version]', 'Signature="$CHICAGO$"',
    '[Setup]', 'Express=0', 'InstallDir="C:\\WINDOWS"', 'InstallType=0', 'EBD=0',
    'ShowEULA=0', 'TimeZone="Eastern"', 'Uninstall=0', '[NameAndOrg]',
    'Name=""', 'Org=""', 'Display=1', '[System]',
    'ComputerName="FE386"', 'Description="Windows 98 FE 386 experiment"', ''
]).replace('\n', '\r\n')
auto = '\n'.join([
    '@echo off', 'path=a:\\;r:\\win98', 'mscdex.exe /d:oemcd001 /l:r',
    'set temp=c:\\', 'set tmp=c:\\', 'ver >c:\\bootlog.txt',
    'copy a:\\msbatch.inf c:\\msbatch.inf >nul',
    'echo STARTING WINDOWS 98 FE /NM /IS >>c:\\bootlog.txt',
    'r:\\win98\\setup.exe /nm /is /ie c:\\msbatch.inf',
    'echo SETUP RETURNED >>c:\\bootlog.txt', ''
]).replace('\n', '\r\n')
floppy.write('MSBATCH.INF', inf.encode('ascii'))
floppy.write('AUTOEXEC.BAT', auto.encode('ascii'))
(vm / 'boot.img').write_bytes(floppy.d)
for name in ['86Box.exe', 'discord_game_sdk.dll', 'gsdll64.dll']:
    shutil.copy2(old / name, emu / name)
(emu / '86box_global.cfg').write_text(f'vmm_disabled = 0\nvmm_path = {(root / "vm").as_posix()}\n')
(emu / 'vmm.ini').write_text(f'[General]\nlast_selection={vm.name}\n\n[{ident}]\nsystem_name={vm.name}\nconfig_file={(vm / "86box.cfg").as_posix()}\nconfig_dir={vm.as_posix()}\n')
(root / 'reports/boot-386').mkdir(exist_ok=True)
print(vm)
print('Separate 386 DX 40 MHz, 32 MB RAM, 504 MiB FAT16 disk; no product key supplied.')
