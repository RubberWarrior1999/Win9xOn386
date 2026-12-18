"""Bind all four existing P5 descriptors to their actual table-selection branch."""
from pathlib import Path
import sys, struct
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E/'source'))
from common import *
sys.path.insert(0, str(B/'source'))
from ne_fastload import parse
from graphics_template_inventory import C as cap, decode_graph
raw = (C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes()
sg = parse(raw)['segments'][4]
b = raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
g, scope = decode_graph(b, cap.CS_MODE_32, 0, [0xbf2])
assert g[0xc27].mnemonic == 'movzx' and g[0xc30].bytes.hex() == '8945e6'
assert g[0xc50].mnemonic == 'movzx' and g[0xc59].bytes.hex() == '8945e6'
assert g[0xe32].bytes.hex() == 'c7459424000000'
assert g[0xf11].bytes.hex() == 'c7459464000000'
rows = []
for lookup, name in [(0x311b, 'ordinary'), (0x313f, 'special-both-format-flags')]:
    # An observed eight-bit destination, forward direction (ECX=0 at C27/C50).
    entry = lookup+8
    base = struct.unpack_from('<H', b, entry)[0]
    for selector, n, label in [(0x24, 2, 'leading-two-byte-partial'), (0x64, 2, 'trailing-two-byte-partial')]:
        descriptor = base+selector+4*n-4
        source, length = struct.unpack_from('<HH', b, descriptor)
        assert source == 0x3376 and length == 7
        rows.append({'table_path': name, 'lookup_word_PC': hex(entry),
                     'frame_minus_1A': hex(base), 'frame_minus_6C': hex(selector),
                     'EBX_length_selector': n, 'descriptor': hex(descriptor),
                     'source': hex(source), 'length': length, 'role': label})
assert [r['descriptor'] for r in rows] == ['0x318b','0x31cb','0x31fb','0x323b']
sites = [(0xc06,0xc5c),(0xe20,0xe3e),(0xef1,0xf1d),(0xfdc,0xff6)]
write('integration-round2/P5-four-descriptor-selection.json', {
    'UTC': now(), 'source_SHA256': hashlib.sha256(raw).hexdigest(),
    'conditional_preconditions': ['Entry BF2; destination depth8; direction byte [EBP-157]=0',
                                  'EBP frame, CS table bytes and callback preservation remain to be composed'],
    'ordinary_base': '3163h from word CS:[3123h]',
    'special_base': '31D3h from word CS:[3147h]',
    'special_guard': '([EBP-1E] & 20000000h) != 0 and ((word [EBP-DE] & word [EBP-12A]) & 2000h) != 0',
    'guard_has_no_explicit_CPU_test': True,
    'descriptors': rows,
    'context': [[{'PC':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}
                 for pc,i in sorted(g.items()) if a <= pc < z] for a,z in sites],
    'decision': 'The two unobserved descriptors are selected by a real special-format branch. They cannot be excluded as a 486-only route from this evidence. All four continue to share the same source/length pair.',
    'remaining': ['Meaning and all legal initializers of format flags',
                  'Every entry and callback preserving the frame and table selectors',
                  'Generated block publication, observers, lifetime and fault recovery',
                  'A once-per-load/generation CPU policy that preserves the faster native486 path'],
    'scope': scope, 'catalogue_growth': 0, 'Windows_integration': False,
})
print('Four P5 descriptors bound to ordinary/special branches; no 486-only exclusion.')
