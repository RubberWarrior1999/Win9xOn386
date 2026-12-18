"""Prepare an independent 7.0 copy from the already downloaded official build."""
from pathlib import Path
import shutil, hashlib, zipfile, uuid, json
root = Path(__file__).resolve().parent
source = root.parent / 'server2003-sp2-audit/emulator/86Box70-b10294'
archive = source / '86Box-Windows-64-b10294.zip'
assert hashlib.file_digest(archive.open('rb'), 'sha256').hexdigest() == '31fab7c1b1dcf50431cb34a40a1891095bbd362deb15fa629f9946f72df4fe25'
emu = root / 'emulator70'
vm = root / 'vm70/Windows 98 FE - 386 - 86Box 7'
assert not emu.exists() and not vm.exists(), 'Do not overwrite an existing preparation'
emu.mkdir()
with zipfile.ZipFile(archive) as z:
    for filename in ['86Box.exe', 'discord_game_sdk.dll', 'gsdll64.dll', 'libaaruformat.dll', 'mdsx.dll']:
        original = source / 'app' / filename
        matches = [n for n in z.namelist() if Path(n).name == filename]
        assert len(matches) == 1
        assert hashlib.sha256(original.read_bytes()).digest() == hashlib.sha256(z.read(matches[0])).digest()
        shutil.copy2(original, emu / filename)
shutil.copytree(root / 'vm/Windows 98 FE - 386', vm, ignore=shutil.ignore_patterns('pid.txt'))
ident = str(uuid.uuid4())
cfg = (vm / '86box.cfg').read_text()
cfg = '\n'.join(line for line in cfg.splitlines() if not line.startswith(('uuid =', 'emu_build_num ='))) + '\n'
cfg = cfg.replace('[General]\n', f'[General]\nuuid = {ident}\n')
(vm / '86box.cfg').write_text(cfg)
(emu / '86box_global.cfg').write_text(f'[Emulator]\nvmm_disabled = 0\nvmm_path = {(root / "vm70").as_posix()}\n')
(emu / 'vmm.ini').write_text(f'[General]\nlast_selection={vm.name}\n\n[{ident}]\nsystem_name={vm.name}\nconfig_file={(vm / "86box.cfg").as_posix()}\nconfig_dir={vm.as_posix()}\n')
report = {'emulator': '86Box 7.0 alpha build 10294', 'source': 'https://ci.86box.net/job/86Box/10294/', 'source_commit':'e18708b7697f4df2c5171d66aef0339c4ef38c41', 'archive_verified': True, 'executable_matches_archive': True, 'original_vm_preserved': True, 'vm': str(vm)}
(root / 'reports/86box70-preparation.json').write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
