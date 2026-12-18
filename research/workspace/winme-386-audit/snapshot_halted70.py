from pathlib import Path
import ctypes as C,struct,json,sys,time
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid')
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import probe_guest_memory as p
import pefile
root=Path(__file__).resolve().parent
out=root/'reports/install-386-v2/boot-failure'/(sys.argv[2] if len(sys.argv)>2 else 'hardware-protection-live')
out.mkdir(exist_ok=True)
pid=int(sys.argv[1]) if len(sys.argv)>1 else int((root/'vm70/Me - 386 - boot diagnosis/pid.txt').read_text())
h=p.k.OpenProcess(0x410,False,pid);assert h
try:
    n=p.W.DWORD(32768);name=C.create_unicode_buffer(n.value)
    assert p.k.QueryFullProcessImageNameW(h,0,name,C.byref(n))
    assert Path(name.value).resolve()==(root/'emulator70/86Box.exe').resolve()
    expected=pefile.PE(str(root/'emulator70/86Box.exe'),fast_load=True)
    base=ram=None
    for r in p.regions(h):
        if r.Type==0x1000000 and r.BaseAddress==r.AllocationBase:
            try:
                pe=pefile.PE(data=p.read(h,r.BaseAddress,4096),fast_load=True)
                if pe.FILE_HEADER.TimeDateStamp==expected.FILE_HEADER.TimeDateStamp and pe.OPTIONAL_HEADER.SizeOfImage==expected.OPTIONAL_HEADER.SizeOfImage:base=r.BaseAddress
            except (OSError,pefile.PEFormatError):pass
        if r.Type==0x20000 and r.Protect==4 and 32*1024**2<=r.RegionSize<=32*1024**2+4096:ram=r.BaseAddress
    assert base and ram
    state=p.read(h,base+0x5def100,416)
    if '--ini-loop'in sys.argv:
        deadline=time.monotonic()+5
        while struct.unpack_from('<H',state,0x106)[0]!=0x1a97 and time.monotonic()<deadline:
            time.sleep(.01);state=p.read(h,base+0x5def100,416)
        assert struct.unpack_from('<H',state,0x106)[0]==0x1a97,'Loop not sampled'
    (out/'cpu.bin').write_bytes(state)
    (out/'globals.bin').write_bytes(p.read(h,base+0x5def000,0x4000))
    (out/'ram.bin').write_bytes(p.read(h,ram,32*1024**2))
    d=lambda o:hex(struct.unpack_from('<I',state,o)[0])
    report={'pid':pid,'registers':{n:d(o) for n,o in [('eax',0),('ecx',4),('edx',8),('ebx',12),('esp',16),('ebp',20),('esi',24),('edi',28),('pc',0x44),('oldpc',0x48),('csbase',0xfc),('cr0',0x18c),('cr2',0x190),('cr3',0x194)]},'cs':hex(struct.unpack_from('<H',state,0x106)[0]),'abort':state[0x5a]}
    (out/'snapshot.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
finally:p.k.CloseHandle(h)
