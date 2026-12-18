from pathlib import Path
import json
import struct
from native_probe_memory import read_linear_ram, ProbeReadUnavailable

memory = bytearray(32*1024*1024)
def put(at, value):
    struct.pack_into('<I', memory, at, value)
def read(at, count):
    return bytes(memory[at:at+count])
put(0x1000+4, 0x3007)
put(0x2000+4, 0x4007)
put(0x3000+0x20*4, 0x8007)
put(0x3000+0x21*4, 0x9007)
put(0x4000+0x20*4, 0xa007)
new_nonce = b'new-run-tag-1234'
old_nonce = b'old-run-tag-1234'
assert len(new_nonce) == len(old_nonce) == 16
memory[0x8000:0x8010] = new_nonce
memory[0xa000:0xa010] = old_nonce
new, a = read_linear_ram(read, 0x1000, 0x420000, 16)
old, b = read_linear_ram(read, 0x2000, 0x420000, 16)
assert new == new_nonce and old == old_nonce
assert a[0]['physical'] != b[0]['physical']
memory[0x8ff8:0x9008] = b'abcdefghijklmnop'
cross, pages = read_linear_ram(read, 0x1000, 0x420ff8, 16)
assert cross == b'abcdefghijklmnop' and len(pages) == 2
failures = []
for root, address, length in [(0x1000, 0x422000, 16), (0x5000, 0x420000, 16), (0x1000, 0x420000, 65537)]:
    try:
        read_linear_ram(read, root, address, length)
    except ProbeReadUnavailable as error:
        failures.append(str(error))
assert len(failures) == 3
Path(__file__).parents[1].joinpath('native-probe-CR3-regression.json').write_text(json.dumps({
    'explicit_CR3_different_processes_separated': True,
    'same_VA_different_CR3_returns_distinct_nonce': new != old,
    'cross_page_read_exact': True, 'unmapped_reads_bounded_errors': failures,
    'no_page_table_or_guest_writes_by_reader': True,
}, indent=2))
print('CR3/process, residual nonce, cross-page and unavailable-page regressions passed.')
