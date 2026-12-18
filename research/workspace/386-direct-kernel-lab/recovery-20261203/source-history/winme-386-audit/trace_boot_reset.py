"""Read-only high-frequency CPU trace for the installed Me boot path."""
from pathlib import Path
import sys, ctypes as C, struct, json, time, collections
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid')
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import probe_guest_memory as p
import pefile
root = Path(__file__).resolve().parent
vm = root / 'vm/install-386-v2'
out = root / 'reports/install-386-v2/boot-failure'
out.mkdir(exist_ok=True)
pid = int((vm / 'pid.txt').read_text().strip())
h = p.k.OpenProcess(0x410, False, pid)
assert h
try:
    name = C.create_unicode_buffer(32768); n = p.W.DWORD(32768)
    assert p.k.QueryFullProcessImageNameW(h, 0, name, C.byref(n))
    assert Path(name.value).resolve() == (root / 'vm/install-386-v1/86Box.exe').resolve()
    imagebase = ram = None
    for r in p.regions(h):
        if r.Type == 0x1000000 and r.BaseAddress == r.AllocationBase:
            try:
                pe = pefile.PE(data=p.read(h, r.BaseAddress, 4096), fast_load=True)
                if pe.FILE_HEADER.TimeDateStamp == 0x68fd7ef9 and pe.OPTIONAL_HEADER.SizeOfImage == 0x9512000: imagebase = r.BaseAddress
            except (OSError, pefile.PEFormatError): pass
        if r.Type == 0x20000 and r.Protect == 4 and 32*1024**2 <= r.RegionSize <= 32*1024**2+4096: ram = r.BaseAddress
    assert imagebase and ram
    samples = collections.deque(maxlen=150000)
    faults = collections.deque(maxlen=1000)
    frames = collections.deque(maxlen=2000)
    changes = []
    started = time.monotonic(); seen_protected = False; previous = None; next_status = started; event = None; first_dump=False
    print('BOOT_TRACE_READY: sampling installed kernel, read-only.', flush=True)
    while time.monotonic() - started < 120 and not (out/'stop-trace.request').exists():
        s = p.read(h, imagebase + 0x419d0c0, 416)
        d = lambda at: struct.unpack_from('<I', s, at)[0]
        cr0, base, pc, oldpc = d(0x18c), d(0xfc), d(0x44), d(0x48)
        now = time.monotonic(); t = round(now-started, 6)
        entry = [t, cr0, struct.unpack_from('<H',s,0x106)[0], base, pc, oldpc, s[0x5a]]
        samples.append(entry)
        if previous != cr0:
            changes.append(entry); previous = cr0
            if pc>=0xc0000000 and base==0 or cr0 in [0x10,0x60000010]: print('CR0_CHANGE', hex(cr0), hex(base), hex(pc), flush=True)
        seen_protected |= bool(cr0 & 1)
        if seen_protected and pc>=0xc0000000 and base==0 and not first_dump:
            (out/'guest-ram-first-protected.bin').write_bytes(p.read(h,ram,32*1024**2))
            (out/'cpu-first-protected.bin').write_bytes(s)
            (out/'host-cpu-globals.bin').write_bytes(p.read(h,imagebase+0x419c000,0x4000))
            first_dump=True
        if s[0x5a]:
            fault = {'cpu':entry, 'state':s.hex()}
            if base+oldpc+32 < 32*1024**2: fault['code_at_oldpc'] = p.read(h,ram+base+oldpc,32).hex()
            faults.append(fault)
            (out/'faults-live.json').write_text(json.dumps(list(faults)))
        if first_dump and cr0 & 1:
            def linear_read(va,count):
                pd=0x39b000
                de=struct.unpack('<I',p.read(h,ram+pd+(va>>22)*4,4))[0]
                if not de&1 or (de&0xfffff000)>=32*1024**2:return b''
                te=struct.unpack('<I',p.read(h,ram+(de&0xfffff000)+((va>>12)&1023)*4,4))[0]
                if not te&1 or (te&0xfffff000)>=32*1024**2:return b''
                return p.read(h,ram+(te&0xfffff000)+(va&4095),min(count,4096-(va&4095)))
            record={'cpu':entry,'state':s.hex()}
            if (0xc0009000 <= pc < 0xc0016000 and (d(0x18)==6 or d(4)==6)):
                frame=linear_read(d(0x14),128)
                record['frame']=frame.hex()
                if len(frame)>=0x2c:
                    fault_pc=struct.unpack_from('<I',frame,0x24)[0]
                    record['fault_pc']=hex(fault_pc)
                    record['fault_code_bytes']=linear_read(fault_pc,32).hex()
            frames.append(record)
        if first_dump and cr0 in [0x10,0x60000010]:
            event = {'kind':'protected_mode_to_cpu_reset','cpu':entry}; break
        if now >= next_status:
            (out/'trace-status.json').write_text(json.dumps({'pid':pid,'elapsed':round(now-started,1),'seen_protected':seen_protected,'kernel_seen':first_dump,'cr0':hex(cr0),'samples':len(samples),'faults':len(faults)}))
            next_status=now+1
        time.sleep(0.0005 if first_dump else 0.002)
    (out/'boot-trace.json').write_text(json.dumps({'pid':pid,'event':event,'columns':['t','cr0','cs','csbase','pc','oldpc','abrt'],'changes':changes,'faults':list(faults),'frames':list(frames),'samples':list(samples)}))
    (out/'guest-ram-after.bin').write_bytes(p.read(h,ram,32*1024**2))
    print(json.dumps({'event':event,'changes':len(changes),'faults':len(faults),'samples':len(samples)}),flush=True)
finally: p.k.CloseHandle(h)
