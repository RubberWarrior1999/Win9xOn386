"""Refresh the publication manifest from staged/tracked repository files."""
from pathlib import Path
import subprocess,json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
def main():
 names=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode('utf-8').split('\0');files={}
 for name in sorted(n for n in names if n and n!='PUBLICATION-MANIFEST.json'):
  p=ROOT/name
  if p.is_symlink() or not p.resolve().is_relative_to(ROOT.resolve()):raise ValueError('Unsupported file outside the repository: '+name)
  h=hashlib.sha256()
  with p.open('rb') as f:
   for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
  files[name]=dict(bytes=p.stat().st_size,sha256=h.hexdigest())
 p=ROOT/'PUBLICATION-MANIFEST.json';p.write_text(json.dumps(dict(schema=1,date_UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=files),indent=2),encoding='utf-8');print(len(files),'tracked file identities recorded')
if __name__=='__main__':main()
