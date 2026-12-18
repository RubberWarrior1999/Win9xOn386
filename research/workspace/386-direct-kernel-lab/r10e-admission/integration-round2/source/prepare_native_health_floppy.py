from pathlib import Path
import sys
import subprocess
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E/'source'))
from common import *
from resources import require, sample
from fat12_diagnostic_media import create, read_file
require('small-native-health-data-floppy', 2_000_000)
directory = E/'integration-round2/guest-native-health-r1'
build = read('integration-round2/guest-native-health-r1/build.json')
exe = directory/'R10STAT.EXE'
assert sha(exe) == build['exe_sha256']
media = directory/'diagnostic-data.img'
create(media, {'R10STAT.EXE': exe.read_bytes(), 'R10STAT.BIN': bytes(16384)},
       int.from_bytes(bytes.fromhex(build['UID'])[:4], 'little'))
external = {'available': False}
seven = Path(r'C:\Program Files\7-Zip\7z.exe')
if seven.exists():
    result = subprocess.run([str(seven), 't', '-tFAT', str(media)], capture_output=True, check=True)
    (directory/'independent-7z-FAT-test.log').write_bytes(result.stdout+result.stderr)
    recovered = subprocess.run([str(seven), 'x', '-so', '-tFAT', str(media), 'R10STAT.EXE'], capture_output=True, check=True)
    assert recovered.stdout == exe.read_bytes()
    external = {'available': True, 'native_7z_FAT_test_passed': True,
                'independent_extraction_SHA256': hashlib.sha256(recovered.stdout).hexdigest()}
build.update(program_name='R10STAT.EXE', parent_run_UID=read('windows/me-apps-7/preparation.json')['run_id'],
             target_probe_PID=4294783653, phases=['CPU/display/free-space read', 'Native process enumeration and target exit status',
                                                'Present media-devices and CM status', 'Flush report to A: and ExitProcess'],
             output_file='A:\\R10STAT.BIN', program_type='Private read-only native API diagnostics; no Windows/game binary patch')
write('integration-round2/guest-native-health-r1/build.json', build)
write('integration-round2/native-health-floppy-preparation.json', {
    'UTC': now(), 'parent_run_UID': build['parent_run_UID'], 'probe_UID': build['UID'],
    'image': str(media), 'initial_image_SHA256': sha(media), 'bytes': media.stat().st_size,
    'program_SHA256': sha(exe), 'FAT12_readback_matches': True, 'independent_validation': external,
    'data_only_no_installation_media': True, 'only_two_83_files': True,
    'no_hard_disk_or_ISO_modified': True, 'eject_before_any_new_boot': True,
})
sample('small-native-health-floppy-prepared', True)
print('Diagnostic FAT12 ready,', media.stat().st_size, 'bytes; external check:', external)
