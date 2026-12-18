"""Use the existing read-only 86Box probe on the isolated FE VM."""
from pathlib import Path
root = Path(__file__).resolve().parent
source = (root.parent / 'winme-386-audit/capture_boot_test.py').read_text()
source = source.replace("vm=root/'vm'/label", "vm=root/'vm/Windows 98 FE - 386'")
source = source.replace("(root/'vm/install-386-v1/86Box.exe').resolve()", "(root/'emulator/86Box.exe').resolve()")
exec(compile(source, str(__file__), 'exec'))
