"""Reuse the import-checked private i386 build recipe, with a fresh run identity."""
from pathlib import Path
E=Path(__file__).resolve().parents[2]
s=(E/'integration-round1/source/build_native_guest.py').read_text()
a=s.index("I=E/'integration-round1';variant=");b=s.index("bin=P.parent/",a)
replacement="""I=E/'integration-round2';out=I/'guest-apps-r7';out.mkdir(exist_ok=True)
assert not(out/'build.json').exists()
require('R10e-application-native-build',15_000_000)
uid=secrets.token_bytes(16);header='#define RUN_ID_BYTES {'+','.join(str(x)for x in uid)+'}\\n'
(out/'run_identity.h').write_text(header)
variant='application-native-display-audio-telemetry-r7-FPS'
"""
s=s[:a]+replacement+s[b:]
a=s.index("src=out/'explorer_dx.c';");b=s.index(";obj=out/'guest.obj'",a)
s=s[:a]+"src=out/'application_probe.c';src.write_bytes((I/'source/application_r6.c').read_bytes())"+s[b:]
s=s.replace("write('integration-round1/'+out.name", "write('integration-round2/'+out.name")
exec(compile(s,'same-import-verified-native-build','exec'),{'__file__':str(E/'integration-round2/source/build_application_guest.py'),'__name__':'r10e_apps_build'})

import json
meta_path=E/"integration-round2/guest-apps-r7/build.json"
meta=json.loads(meta_path.read_text(encoding="utf-8"))
meta.update(persistent_file_bytes=65536,phases=["Fresh data-volume identity","Existing Windows shell settle","ActualIID4,WaveCaps/format query,native display/memory/disk telemetry","Unchanged existing355-file original game","Native display/foreground/memory/disk snapshot before WM_CLOSE and native shutdown"],not_installed_yet=True,Windows_or_game_code_patch=False,new_telemetry_tags={"150":"stage,BITSPIXEL,PLANES,HORZRES,VERTRES,SM_CXSCREEN,SM_CYSCREEN","151":"stage,foreground HWND,foregroundPID,gamePID","152":"stage,memory load,total/availableRAM,total/availablePageFile,availableVirtual","153":"stage,drive,success,clusterBytes,freeClusters,totalClusters,errorOnFailure","135":"pre-game stage tag","136":"before WM_CLOSE stage tag"})
meta_path.write_text(json.dumps(meta,indent=2),encoding="utf-8")
