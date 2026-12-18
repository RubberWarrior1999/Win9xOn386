"""Allow CPU386 at the early FE gate; preserve the original ISO."""
from pathlib import Path
import sys, struct, hashlib, json, shutil
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pycdlib
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16
from unicorn.x86_const import UC_X86_REG_IP
root = Path(__file__).resolve().parent
source = root.parent/'en_windows_98_a_101_rtm.iso'
target = root.parent/'Windows 98 FE - 386 installer experimental.iso'
assert not target.exists(), 'Do not overwrite an existing experiment'
with source.open('rb') as f:
    original_sha1 = hashlib.file_digest(f, 'sha1').hexdigest()
assert original_sha1 == '13028dca2d703066728f8a574cfdf2ca79210c58'
b = (root/'original/WIN98/W98SETUP.BIN').read_bytes()
assert b[0x2e73:0x2e7c] == bytes.fromhex('f606e657060f851402')
assert b[0x32f3:0x32f9] == bytes.fromhex('c70672070000')
patched = bytearray(b)
patched[0x2e77] = 2
cases = []
for label, binary in [('original', b), ('patched', patched)]:
    for cpu, flags in [('286', 0x13), ('386', 0x15), ('486', 0x19), ('486-enhanced', 0x29)]:
        u = Uc(UC_ARCH_X86, UC_MODE_16)
        u.mem_map(0, 65536)
        u.mem_write(0x1000, bytes(binary[0x2e73:0x2e7c]))
        u.mem_write(0x57e6, bytes([flags]))
        u.emu_start(0x1000, 0x1100, count=2)
        reject = u.reg_read(UC_X86_REG_IP) == 0x121d
        expected = cpu == '286' or (label == 'original' and cpu == '386')
        assert reject == expected, (label, cpu)
        cases.append({'binary': label, 'cpu': cpu, 'flags': hex(flags), 'rejected': reject, 'passed': True})
c = pycdlib.PyCdlib()
c.open(str(source))
r = c.get_record(iso_path='/WIN98/W98SETUP.BIN')
extent = r.extent_location()*2048
assert r.data_length == len(b)
c.close()
with source.open('rb') as f:
    f.seek(extent)
    assert f.read(len(b)) == b
shutil.copyfile(source, target)
with target.open('r+b') as f:
    f.seek(extent+0x2e77)
    assert f.read(1) == b'\x06'
    f.seek(extent+0x2e77)
    f.write(b'\x02')
differences = 0
with source.open('rb') as a, target.open('rb') as z:
    while block := a.read(4*1024**2):
        other = z.read(len(block))
        assert len(other) == len(block)
        if block != other:
            differences += sum(x != y for x, y in zip(block, other))
    assert not z.read(1)
assert differences == 1
with source.open('rb') as f:
    assert hashlib.file_digest(f, 'sha1').hexdigest() == original_sha1
with target.open('rb') as f:
    target_sha256 = hashlib.file_digest(f, 'sha256').hexdigest()
(root/'experimental').mkdir(exist_ok=True)
(root/'experimental/W98SETUP.BIN').write_bytes(patched)
report = {'source_iso': str(source), 'source_sha1': original_sha1, 'output_iso': str(target),
    'output_sha256': target_sha256, 'binary_offset': '0x2E77', 'iso_offset': hex(extent+0x2e77),
    'before': '06', 'after': '02', 'changed_bytes': differences, 'original_preserved': True,
    'tests': cases, 'parameter': '/NM',
    'scope': 'Early GetWinFlags CPU-family check only. Rejects 286, allows 386. The /NM parameter is parsed later and skips the later hardware checks. Installed OS compatibility and actual 386 startup still require verification.'}
(root/'reports/installer-patch.json').write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
