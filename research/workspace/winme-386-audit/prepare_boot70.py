"""Preserve the failed installation and boot an independent copy on 86Box 7."""
from pathlib import Path
import shutil,uuid,json,hashlib
root=Path(__file__).resolve().parent
vm=root/'vm70/Me - 386 - boot diagnosis'
emu=root/'emulator70'
assert not vm.exists() and not emu.exists()
source=root/'vm/install-386-v2'
shutil.copytree(source,vm,ignore=shutil.ignore_patterns('pid.txt'))
ident=str(uuid.uuid4())
cfg='\n'.join(line for line in (vm/'86box.cfg').read_text().splitlines() if not line.startswith(('uuid =','emu_build_num =','fdd_01_fn =')))+'\n'
cfg=cfg.replace('[General]\n',f'[General]\nuuid = {ident}\nkbd_req_capture = 1\n')
(vm/'86box.cfg').write_text(cfg)
emu.mkdir()
for name in ['86Box.exe','discord_game_sdk.dll','gsdll64.dll','libaaruformat.dll','mdsx.dll']:
    shutil.copy2(root.parent/'win98fe-386-audit/emulator70'/name,emu/name)
(emu/'86box_global.cfg').write_text(f'[Emulator]\nvmm_path = {(root/"vm70").as_posix()}\n')
(emu/'vmm.ini').write_text(f'[General]\nlast_selection={vm.name}\n\n[{ident}]\nsystem_name={vm.name}\nconfig_file={(vm/"86box.cfg").as_posix()}\nconfig_dir={vm.as_posix()}\n')
original_hash=hashlib.file_digest((source/'disk.img').open('rb'),'sha256').hexdigest()
copy_hash=hashlib.file_digest((vm/'disk.img').open('rb'),'sha256').hexdigest()
assert original_hash==copy_hash
report={'original_disk_sha256':original_hash,'copy_disk_sha256':copy_hash,'same_cpu':'Am386DX 40 MHz','same_ram_mb':32,'emulator':'86Box 7.0 build 10294','original_preserved':True,'floppy_image_ejected':True,'status':'prepared'}
(root/'reports/install-386-v2/boot-failure/86box70-copy.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
