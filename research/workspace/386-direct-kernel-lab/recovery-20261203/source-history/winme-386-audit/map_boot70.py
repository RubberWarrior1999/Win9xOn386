from pathlib import Path
import struct
root=Path(__file__).resolve().parent
s=(root/'map_boot_memory.py').read_text().replace("'reports/install-386-v2/boot-failure'", "'reports/install-386-v2/boot-failure/86box70'")
exec(compile(s,str(__file__),'exec'))
state=(root/'reports/install-386-v2/boot-failure/86box70/cpu-first-protected.bin').read_bytes()
print('Control fields',[(hex(i),hex(struct.unpack_from('<I',state,i)[0])) for i in range(0x180,0x1a0,4)])
