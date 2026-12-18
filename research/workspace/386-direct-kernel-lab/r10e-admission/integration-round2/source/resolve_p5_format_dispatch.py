"""Resolve P5's missing frame writers through the existing format dispatch only."""
from pathlib import Path
import sys, struct
E = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(E/'source')]
from common import *
sys.path.insert(0, str(B/'source'))
from ne_fastload import parse
from graphics_template_inventory import C as cap, decode_graph

raw = (C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes()
sg = parse(raw)['segments'][4]
body = raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
assert sg['flags'] & 0x2000
# These opcodes establish the two-stage table operation, not a linear-scan guess.
assert body[0x65:0x7f].hex() == '8bc3d0e8d0ec0fb6f42e0fb7b6fa00000032e4662e8b0430ffd0'
depths = [1, 4, 8, 16, 24, 32]
entries = []
for source in depths:
    first = 0xfa+(source >> 1)
    table = struct.unpack_from('<H', body, first)[0]
    for target in depths:
        second = table+(target >> 1)
        destination = struct.unpack_from('<H', body, second)[0]
        assert 0 <= destination < len(body)
        entries.append({'source_depth': source, 'target_depth': target,
                        'first_word_PC': hex(first), 'second_word_PC': hex(second),
                        'target_PC': hex(destination)})
roots = sorted({int(row['target_PC'], 16) for row in entries})
graph, scope = decode_graph(body, cap.CS_MODE_32, 0, roots)
fields = [-0x1a, -0x68, -0x6c]
writers = []
for pc, instruction in sorted(graph.items()):
    for operand in instruction.operands:
        if operand.type != cap.x86.X86_OP_MEM or operand.mem.base != cap.x86.X86_REG_EBP:
            continue
        if operand.mem.disp not in fields or not operand.access & cap.CS_AC_WRITE:
            continue
        writers.append({'PC': hex(pc), 'bytes': instruction.bytes.hex(),
                        'instruction': instruction.mnemonic+' '+instruction.op_str,
                        'field': hex(operand.mem.disp),
                        'context': [{'PC': hex(at), 'bytes': i.bytes.hex(),
                                     'instruction': i.mnemonic+' '+i.op_str}
                                    for at, i in sorted(graph.items()) if pc-40 <= at <= pc+16]})
assert {int(row['field'], 16) for row in writers} == set(fields)
write('integration-round2/P5-format-dispatch-frame-writers.json', {
    'UTC': now(), 'source_SHA256': hashlib.sha256(raw).hexdigest(),
    'segment': 5, 'mode': 'USE32', 'dispatch_call_PC': '0x7d',
    'formula': 'table=word CS:[FA+(source_depth>>1)]; target=word CS:[table+(target_depth>>1)]',
    'precondition': 'At 65h, BH is source depth and BL destination depth; both belong to the stated six-depth set. All-path enforcement remains open.',
    'entries': entries, 'conditional_roots': list(map(hex, roots)), 'scope': scope,
    'frame_writers': writers,
    'decision': 'The prior rooted scan omitted these indirect format targets. All three fields have actual writers in the conditional dispatch closure. No conclusion of uninitialized fields or unreachable table entries is valid.',
    'remaining': ['Prove legal input depths and their initialization on every entry',
                  'Resolve the further indirect calls and shared frame identity',
                  'Compose selected table values with the observed 318B/31CB and unobserved 31FB/323B entries',
                  'Retain publication, alias, fault and code-observer obligations'],
    'catalogue_growth': 0, 'Windows_integration': False,
})
print('Resolved conditional format targets:', len(roots), 'frame writes:', len(writers))
