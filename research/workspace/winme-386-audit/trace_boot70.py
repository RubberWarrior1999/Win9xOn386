"""Use the read-only exception trace with the verified 7.0 CPU-state layout."""
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'trace_boot_reset.py').read_text()
s=s.replace("vm = root / 'vm/install-386-v2'", "vm = root / 'vm70/Me - 386 - boot diagnosis'")
s=s.replace("out = root / 'reports/install-386-v2/boot-failure'", "out = root / 'reports/install-386-v2/boot-failure/86box70'")
s=s.replace("root / 'vm/install-386-v1/86Box.exe'", "root / 'emulator70/86Box.exe'")
s=s.replace("if pe.FILE_HEADER.TimeDateStamp == 0x68fd7ef9 and pe.OPTIONAL_HEADER.SizeOfImage == 0x9512000:", "if pe.FILE_HEADER.TimeDateStamp == expected.FILE_HEADER.TimeDateStamp and pe.OPTIONAL_HEADER.SizeOfImage == expected.OPTIONAL_HEADER.SizeOfImage:")
s=s.replace("imagebase = ram = None", "expected=pefile.PE(str(root/'emulator70/86Box.exe'),fast_load=True)\n    imagebase = ram = None")
s=s.replace('0x419d0c0','0x5def100').replace('0x419c000','0x5def000')
s=s.replace('pd=0x39b000','pd=0x4c8000')
s=s.replace('started < 120','started < 600')
exec(compile(s,str(__file__),'exec'))
