"""Reuse the import-checked private i386 build recipe, with a fresh run identity."""
from pathlib import Path
E=Path(__file__).resolve().parents[2]
s=(E/'integration-round1/source/build_native_guest.py').read_text()
a=s.index("I=E/'integration-round1';variant=");b=s.index("bin=P.parent/",a)
replacement="""I=E/'integration-round2';out=I/'guest-apps-r3';out.mkdir(exist_ok=True)
assert not(out/'build.json').exists()
require('R10e-application-native-build',15_000_000)
uid=secrets.token_bytes(16);header='#define RUN_ID_BYTES {'+','.join(str(x)for x in uid)+'}\\n'
(out/'run_identity.h').write_text(header)
variant='application-paint-StreetChaves-r1'
"""
s=s[:a]+replacement+s[b:]
a=s.index("src=out/'explorer_dx.c';");b=s.index(";obj=out/'guest.obj'",a)
s=s[:a]+"src=out/'application_probe.c';src.write_bytes((I/'source/application_audio.c').read_bytes())"+s[b:]
s=s.replace("write('integration-round1/'+out.name", "write('integration-round2/'+out.name")
exec(compile(s,'same-import-verified-native-build','exec'),{'__file__':str(E/'integration-round2/source/build_application_guest.py'),'__name__':'r10e_apps_build'})
