"""Read closed verified checkpoints only; the active guest is not inferred full."""
from pathlib import Path
import sys
import struct
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E / 'source'))
from common import *
from checkpoint_view import fat_view

rows = []
for case in ['me-apps-4', 'me-apps-5', 'me-apps-6']:
    fat = fat_view(E / 'windows' / case)
    try:
        free = sum(struct.unpack_from('<H', fat.fat, 2 * c)[0] == 0
                   for c in range(2, fat.count + 2)) * fat.cb
        files = []
        for directory in ['', 'WINDOWS', 'WINDOWS/SYSTEM', 'WINDOWS/OPTIONS',
                          'WINDOWS/OPTIONS/CABS', 'WINDOWS/OPTIONS/INSTALL']:
            entry = fat.find(directory) if directory else None
            if directory and not entry:
                continue
            for item in fat.directory(entry['cluster'] if entry else 0):
                if not item['attr'] & 16:
                    files.append({'path': directory + '/' + item['name'], 'bytes': item['size']})
        largest = sorted(files, key=lambda x: x['bytes'], reverse=True)
        rows.append({'case': case, 'snapshot_free_bytes': free,
                     'CAB_bytes': fat.find('R10ESC.CAB')['size'], 'largest_files': largest[:18]})
        print(case, free, 'free bytes', largest[:5], flush=True)
    finally:
        fat.close()
write('integration-round2/Me-guest-space-closed-baselines.json', {
    'UTC': now(), 'source': 'Only closed verified checkpoints; not current Me7',
    'rows': rows, 'current_balloon_does_not_prove_disk_full': True,
    'no_guestfiles_deleted': True,
})
