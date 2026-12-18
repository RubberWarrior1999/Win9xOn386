"""Preserve R1; qualify an 8-bit-safe graphics control before any guest run."""
from pathlib import Path
import hashlib,json
N=Path(__file__).resolve().parents[1]
original=(N/'source/system_probe.c').read_text()
assert hashlib.sha256((N/'source/system_probe.c').read_bytes()).hexdigest()==json.loads((N/'guest-system-r1/build.json').read_text())['source_SHA256']
old='COLORREF c=RGB(i*3,i*5,i*7);'
new='COLORREF c=(i&1)?RGB(255,255,255):RGB(0,0,0);'
assert original.count(old)==1
source=original.replace(old,new)
entry=' if(contains(GetCommandLineA()," /rocas")){ro_child();return;}'
assert source.count(entry)==1
source=source.replace(entry,entry+'\n if(contains(GetCommandLineA()," /shutdown")){ExitWindowsEx(EWX_SHUTDOWN,0);for(;;)Sleep(100);}')
(N/'source/system_probe_r2.c').write_text(source,encoding='utf-8')
builder=(N/'source/build_system_probe.py').read_text()
assert builder.count("out=N/'guest-system-r1'")==1
builder=builder.replace("out=N/'guest-system-r1'","out=N/'guest-system-r2'")
assert builder.count("(N/'source/system_probe.c')")==1
builder=builder.replace("(N/'source/system_probe.c')","(N/'source/system_probe_r2.c')")
exec(compile(builder,'same-real-provider-verified-i386-builder-r2','exec'),{'__file__':str(__file__),'__name__':'system_only_build_r2'})
path=N/'guest-system-r2/build.json';r=json.loads(path.read_text())
r.update(parent_source_revision='guest-system-r1',
 preflight_correction='Arbitrary RGB brush/readback is not exact on an8-bit palette. Use guaranteed black/white solid controls; no Windows graphics failure was observed or claimed.',
 native_shutdown_recovery='A separately launched /shutdown instance requests ordinary ExitWindowsEx without force, binary hooks, disk repair or emulator reset.',
 R1_preserved=True)
path.write_text(json.dumps(r,indent=2),encoding='utf-8')
