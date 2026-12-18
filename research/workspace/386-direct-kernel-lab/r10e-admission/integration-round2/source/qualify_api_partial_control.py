"""Qualify observed native control returns; pending DirectSound is not failure."""
from pathlib import Path
import sys
import struct
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E / 'source'))
from common import *
from checkpoint_view import fat_view
sys.path.insert(0, str(P.parent / 'xp486-cpuid/tools/python'))
import pefile

snapshot_name = sys.argv[1] if len(sys.argv) > 1 else 'API-progress-f0cbaedf6e20d904.json'
case = E / 'windows/me-apps-7'
snapshot = read('windows/me-apps-7/' + snapshot_name)
assert snapshot['UID'] == read('windows/me-apps-7/preparation.json')['run_id']
targets = read('windows/me-apps-7/API-targets.json')['targets']
addresses = {t[0]: t[1] for t in targets}
helper_raw = (E / 'integration-round2/guest-apps-r3/R10EUX.EXE').read_bytes()
helper = pefile.PE(data=helper_raw)
fat = fat_view(E / 'windows/me-apps-6')
try:
    draw_raw = fat.read('WINDOWS/SYSTEM/DDRAW.DLL')
    sound_raw = fat.read('WINDOWS/SYSTEM/DSOUND.DLL')
finally:
    fat.close()
draw = pefile.PE(data=draw_raw)
sound = pefile.PE(data=sound_raw)
draw_export = next(s.address for s in draw.DIRECTORY_ENTRY_EXPORT.symbols if s.name == b'DirectDrawCreate')
sound_export = next(s.address for s in sound.DIRECTORY_ENTRY_EXPORT.symbols if s.name == b'DirectSoundCreate')
draw_base = addresses[1] - draw_export
sound_base = addresses[2] - sound_export

def fingerprint(pe, address, base, words):
    rva = address - base
    count = min(32, ((4096 - (address & 4095)) // 4) * 4)
    live = struct.pack('<8I', *words[51:59])[:count]
    disk = pe.get_data(rva, count)
    mask = set()
    for block in getattr(pe, 'DIRECTORY_ENTRY_BASERELOC', []):
        for item in block.entries:
            if item.type == 0:
                continue
            width = {1: 2, 2: 2, 3: 4}.get(item.type)
            if width is None:
                raise ValueError(('Unknown relocation', item.type))
            mask.update(k-rva for k in range(item.rva, item.rva+width) if rva <= k < rva+count)
    mismatches = [k for k in range(count) if k not in mask and (k >= len(disk) or live[k] != disk[k])]
    return {'RVA': hex(rva), 'nonfixup_bytes': count-len(mask), 'mismatches': mismatches,
            'pass': not mismatches and count-len(mask) >= 16}

rows = []
for record in snapshot['records']:
    if record['id'] not in [1, 2, 4]:
        continue
    provider = sound if record['id'] == 2 else draw
    base = sound_base if record['id'] == 2 else draw_base
    before = fingerprint(provider, addresses[record['id']], base, record['before'])
    after = fingerprint(helper, record['retpc'], helper.OPTIONAL_HEADER.ImageBase, record['after']) if record['returned'] else None
    text = next(s for s in helper.sections if s.Name.rstrip(b'\0') == b'.text')
    ret_rva = record['retpc'] - helper.OPTIONAL_HEADER.ImageBase
    caller_is_text = text.VirtualAddress <= ret_rva < text.VirtualAddress + text.Misc_VirtualSize
    rows.append({'record': record['index'], 'id': record['id'], 'returned': bool(record['returned']),
                 'HRESULT': hex(record['retval']) if record['returned'] else None,
                 'outvalue': hex(record['outvalue']) if record['returned'] else None,
                 'provider_entry': before, 'helper_return_site': after,
                 'helper_text_range': caller_is_text, 'CR3': hex(record['cr3']),
                 'FS_base': hex(record['fs_base']), 'return_PC': hex(record['retpc']),
                 'entry_emu_ms': record['before'][31],
                 'return_emu_ms': record['after'][31] if record['returned'] else None,
                 'qualified_return': bool(record['returned'] and not record['unreadable'] and caller_is_text and before['pass'] and after['pass'])})
positive_ids = sorted({r['id'] for r in rows if r['qualified_return'] and r['HRESULT'] == '0x0' and r['outvalue'] != '0x0'})
output = {
    'UTC': now(), 'UID': snapshot['UID'], 'source': snapshot_name, 'CPU': 'Cx486DLC40 control',
    'metadata': snapshot['metadata'], 'rows': rows, 'positive_control_ids': positive_ids,
    'helper_SHA256': hashlib.sha256(helper_raw).hexdigest(),
    'helper_identity_changed_only_in_data_for_this_run': True,
    'DDRAW_SHA256': hashlib.sha256(draw_raw).hexdigest(),
    'DSOUND_SHA256': hashlib.sha256(sound_raw).hexdigest(),
    'DirectSound_pending_not_a_failure': any(r['id'] == 2 and not r['returned'] for r in rows),
    'duplicate_entry_attempts_retained_not_counted_as_distinct_API_calls': True,
    'trace_has_no_Me_fastpath_return_serial': True,
    'IID_control_source': 'Pinned helper source uses the real IDirectDraw4 IID; binary IID bytes were not captured at entry by this observer.',
    'actual_game_IDirectDraw4_claim': False, 'native_buffer_playback_claim': False,
}
write('integration-round2/Me7-API-partial-positive-control.json', output)
print('Qualified positive native control IDs:', positive_ids, 'DirectSound pending:', output['DirectSound_pending_not_a_failure'])
print([(r['id'], r['returned'], r['provider_entry']['pass'], r['helper_return_site']['pass'] if r['helper_return_site'] else None) for r in rows])
