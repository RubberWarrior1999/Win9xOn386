from pathlib import Path
import sys, json, hashlib
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pycdlib

root = Path(__file__).resolve().parent
iso = root.parent / 'Windows 98 Second Edition.iso'
out = root / 'original'
out.mkdir(exist_ok=True)
c = pycdlib.PyCdlib()
c.open(str(iso))
print('Joliet:', c.has_joliet(), 'El Torito:', bool(c.eltorito_boot_catalog))
entries = []
for path, dirs, files in c.walk(iso_path='/'):
    for name in files:
        src = path.rstrip('/') + '/' + name
        rec = c.get_record(iso_path=src)
        entries.append({'path': src, 'size': rec.data_length})
        if path.upper() == '/WIN98' or path == '/':
            dst = out / path.lstrip('/') / name.split(';')[0]
            dst.parent.mkdir(parents=True, exist_ok=True)
            c.get_file_from_iso(local_path=str(dst), iso_path=src)
for x in entries:
    if '/' not in x['path'][1:] or any(t in x['path'].upper() for t in ['SETUP', 'MINI.CAB', 'PRECOPY', 'BOOT']):
        print(x)
c.close()
(root/'iso-manifest.json').write_text(json.dumps({'source':str(iso),'sha256':hashlib.file_digest(iso.open('rb'),'sha256').hexdigest(),'files':entries}, indent=2))
