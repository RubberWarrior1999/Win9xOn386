"""Bind COFF static symbols to the single-object CRT-free private helper image."""
from pathlib import Path
import sys
import re
import subprocess
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E/'source'))
from common import *
sys.path.insert(0, str(P.parent/'xp486-cpuid/tools/python'))
import pefile
root = E/'integration-round2/guest-apps-r3'
obj = root/'guest.obj'
dump = P.parent/'86box-ezra-local/deps/ucrt64/bin/objdump.exe'
symbols = subprocess.run([str(dump), '-t', str(obj)], capture_output=True, text=True, check=True).stdout
headers = subprocess.run([str(dump), '-h', str(obj)], capture_output=True, text=True, check=True).stdout
pe = pefile.PE(str(root/'R10EUX.EXE'))
bss = next(section for section in pe.sections if section.Name.rstrip(b'\0') == b'.bss')
bss_match = re.search(r'^\s*\d+\s+\.bss\s+([0-9a-f]+)', headers, re.M)
assert bss_match and int(bss_match[1], 16) == bss.Misc_VirtualSize
layout = {}
for name in ['S', 'J', 'used', 'errors']:
    found = re.findall(r'0x([0-9a-f]+)\s+_'+name+r'$', symbols, re.M)
    assert len(found) == 1
    offset = int(found[0], 16)
    layout[name] = {'COFF_bss_offset': offset, 'VA': pe.OPTIONAL_HEADER.ImageBase+bss.VirtualAddress+offset}
assert layout['S']['VA'] & 4095 == 0
write('integration-round2/native-probe-layout.json', {
    'UTC': now(), 'helper_object_sha256': sha(obj), 'helper_file_sha256': sha(root/'R10EUX.EXE'),
    'helper_text_sha256': hashlib.sha256(next(s for s in pe.sections if s.Name.rstrip(b'\0') == b'.text').get_data()).hexdigest(),
    'single_COFF_bss_size_equals_PE_bss_size': True, 'bss_bytes': bss.Misc_VirtualSize,
    'layout': layout, 'loaded_base_requires_live_S_translation_and_UID_validation': True,
    'source_helper_identity_only_changed_in_data': True,
})
print({name: hex(row['VA']) for name, row in layout.items()})
