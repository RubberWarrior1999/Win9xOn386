"""Does adding the new exception instrument preserve a known-good Windows boot?"""
from pathlib import Path
import json,struct,shutil,re,sys,types,socket,hashlib
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r10b-sign-hybrid-audit'
tag=sys.argv[1];assert tag in ['old','trace1','trace2']
src=O/'windows-profiles/98fe-386-cirrus-setupapi';case=O/'instrumentation-controls'/tag
assert not case.exists();case.mkdir(parents=True)
shutil.copy2(src/'disk.img',case/'disk.img');shutil.copytree(src/'nvr',case/'nvr');shutil.copy2(src/'86box.cfg',case/'86box.cfg')
initial=hashlib.file_digest((case/'disk.img').open('rb'),'sha256').hexdigest()
exe=P/'r10-performance-integration/emulator/app/86Box-win9x-profiler.exe' if tag=='old' else O/('emulator-trace' if tag=='trace1' else 'emulator-trace-r2')/'app/86Box-win9x-profiler.exe'
v=types.ModuleType('private_control');v.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py');s=Path(v.__file__).read_text(encoding='utf-8').replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(exe))+')');exec(compile(s,v.__file__,'exec'),v.__dict__)
v.launch(case,False);c=v.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
try:
    if tag!='old':c.command('w9f on')
    ready=False;header=None
    for n in range(180):
        c.command('step 1000')
        try:
            c.f.write(b'memr 4210688 64 linear 1\n');c.f.flush();r=json.loads(c.f.readline());data=bytes.fromhex(r.get('data',''))
            if data[:8]==b'W9XPR10\0' and 1<=struct.unpack_from('<I',data,12)[0]<=9:header=data;ready=True;break
        except Exception:pass
        if n%20==0:print(tag,(n+1)*1000,'ms',flush=True)
    c.command('screenshot '+str(case/'last.png'))
    result={'initial_HDD_sha256':initial,'exe':str(exe),'Windows_workload_ready':ready,'elapsed_guest_ms':c.command('info')['ms'],'display_caps':dict(zip(['bits_per_plane','width','height','planes'],struct.unpack_from('<4I',header,32))) if ready else None}
    if tag!='old':result['faults']=c.command('w9f stats')
    (case/'results.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(result['Windows_workload_ready'],tag,flush=True)
finally:
    try:c.command('quit')
    except Exception:pass
    c.close()
