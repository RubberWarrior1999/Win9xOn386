"""Inspect only the isolated experiment's FAT16 disk, without modifying it."""
from pathlib import Path
root = Path(__file__).resolve().parent
source = (root.parent / 'winme-386-audit/inspect_install_disk.py').read_text()
source = source.replace("root/'vm'/label/'disk.img'", "root/'vm/Windows 98 FE - 386/disk.img'")
exec(compile(source, str(__file__), 'exec'))
