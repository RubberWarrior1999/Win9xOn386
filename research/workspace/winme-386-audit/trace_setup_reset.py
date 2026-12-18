"""Sample the explicitly selected experimental emulator, without writing to it."""
from pathlib import Path
import sys, ctypes as C, struct, json, time, collections
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid')
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import probe_guest_memory as p
import pefile
root = Path(__file__).resolve().parent
label = sys.argv[1] if len(sys.argv) > 1 else 'install-386-v1'
assert label in ('install-386-v1', 'install-386-v2')
vm = root / 'vm' / label
out = root / 'reports' / label
pid = int((vm / 'pid.txt').read_text().strip())
h = p.k.OpenProcess(0x410, False, pid)
assert h
try:
    name = C.create_unicode_buffer(32768)
    n = p.W.DWORD(32768)
    assert p.k.QueryFullProcessImageNameW(h, 0, name, C.byref(n))
    assert Path(name.value).resolve() in ((vm / '86Box.exe').resolve(), (root / 'vm/install-386-v1/86Box.exe').resolve())
    regions = list(p.regions(h))
    imagebase = None
    ram = None
    for r in regions:
        if r.Type == 0x1000000 and r.BaseAddress == r.AllocationBase:
            try:
                pe = pefile.PE(data=p.read(h, r.BaseAddress, 4096), fast_load=True)
                if pe.FILE_HEADER.TimeDateStamp == 0x68fd7ef9 and pe.OPTIONAL_HEADER.SizeOfImage == 0x9512000:
                    imagebase = r.BaseAddress
            except (OSError, pefile.PEFormatError):
                pass
        if r.Type == 0x20000 and r.Protect == 4 and 32*1024**2 <= r.RegionSize <= 32*1024**2+4096:
            ram = r.BaseAddress
    assert imagebase and ram
    started = time.monotonic()
    samples = collections.deque(maxlen=10000)
    seen_setup = False
    next_status = started
    event = None
    print('TRACE_READY: read-only sampling; waiting for protected-mode reset.', flush=True)
    while time.monotonic() - started < 1800:
        s = p.read(h, imagebase + 0x419d0c0, 416)
        d = lambda at: struct.unpack_from('<I', s, at)[0]
        cr0, base, pc = d(0x18c), d(0xfc), d(0x44)
        code = ''
        if base + pc + 16 < 32*1024**2:
            code = p.read(h, ram + base + pc, 16).hex()
        samples.append({'t': round(time.monotonic()-started, 6), 'cr0': cr0,
            'cs': struct.unpack_from('<H', s, 0x106)[0], 'base': base, 'pc': pc,
            'oldpc': d(0x48), 'abrt': s[0x5a], 'code': code,
            'regs': [d(i) for i in range(0, 32, 4)]})
        protected = bool(cr0 & 1)
        # The mini-Windows switches to real mode for ordinary DOS/BIOS calls.
        # Its reserved CR0 bits remain set during those calls; CPU reset clears
        # that signature. Do not mistake an ordinary thunk for a reboot.
        seen_setup |= protected and (cr0 >> 16 == 0x7fff)
        if seen_setup and not protected and cr0 >> 16 in (0, 0x6000):
            event = {'elapsed': round(time.monotonic()-started, 3), 'kind': 'setup_cpu_state_to_reset_state', 'sample_count': len(samples)}
            (out / 'reset-trace.json').write_text(json.dumps({'pid': pid, 'event': event, 'samples': list(samples)}))
            (out / 'reset-guest-ram.bin').write_bytes(p.read(h, ram, 32*1024**2))
            print(json.dumps(event), flush=True)
            break
        now = time.monotonic()
        if now >= next_status:
            (out / 'reset-trace-status.json').write_text(json.dumps({'pid': pid, 'elapsed': round(now-started, 1), 'protected_mode': protected, 'samples': len(samples)}))
            next_status = now + 1
        time.sleep(0.002)
    if event is None:
        (out / 'reset-trace.json').write_text(json.dumps({'pid': pid, 'event': None, 'samples': list(samples)}))
        print('TRACE_FINISHED: no sampled setup-to-reset CPU state transition.', flush=True)
finally:
    p.k.CloseHandle(h)
