from pathlib import Path
import json
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/media-d'
checks=json.loads((O/'CAB-verification.json').read_text());assert len(checks)==3 and all(r['all_FDI_members_exact']for r in checks)
source=(Path(r'C:\Users\user\AppData\Local\Temp')/'win9x-r6d-media.py').read_text();tail=source[source.index("(O/'tests.json').write_text"):]
exec(compile(tail,'R6d-ISO-after-passed-CAB-repair','exec'),globals())
