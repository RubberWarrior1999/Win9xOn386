"""Fresh nonce, same i386/CRT-free compiler and real-provider import checks."""
from pathlib import Path
E = Path(__file__).resolve().parents[2]
source = (E/'integration-round1/source/build_native_guest.py').read_text()
start = source.index("I=E/'integration-round1';variant=")
end = source.index('bin=P.parent/', start)
replacement = '''I=E/'integration-round2';out=I/'guest-native-health-r1';out.mkdir(exist_ok=True)
assert not(out/'build.json').exists()
require('bounded-native-process-and-device-health',15_000_000)
uid=secrets.token_bytes(16)
parent=bytes.fromhex(read('windows/me-apps-7/preparation.json')['run_id'])
header='#define RUN_ID_BYTES {'+','.join(str(x)for x in uid)+'}\\n'
header+='#define PARENT_RUN_ID_BYTES {'+','.join(str(x)for x in parent)+'}\\n'
header+='#define TARGET_PROBE_PID 4294783653u\\n'
(out/'run_identity.h').write_text(header)
variant='native-process-and-device-health'
'''
source = source[:start] + replacement + source[end:]
start = source.index("src=out/'explorer_dx.c';")
end = source.index(";obj=out/'guest.obj'", start)
source = source[:start] + "src=out/'native_health.c';src.write_bytes((I/'source/native_health_probe.c').read_bytes())" + source[end:]
source = source.replace("['KERNEL32.DLL','USER32.DLL','GDI32.DLL','ADVAPI32.DLL']", "['KERNEL32.DLL','USER32.DLL','GDI32.DLL']")
source = source.replace("exe=out/'R10EUX.EXE'", "exe=out/'R10STAT.EXE'")
source = source.replace("write('integration-round1/'+out.name", "write('integration-round2/'+out.name")
compile(source, 'same-import-verified-native-health-builder', 'exec')
exec(compile(source, 'same-import-verified-native-health-builder', 'exec'),
     {'__name__': 'native_health_build', '__file__': str(__file__)})
