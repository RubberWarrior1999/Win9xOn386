"""Verify the initial research import manifest without executing lab programs."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def main():
 index=json.loads((ROOT/'PUBLICATION-MANIFEST.json').read_text())
 for name,row in index['files'].items():
  p=ROOT/name
  if not p.resolve().is_relative_to(ROOT.resolve()):raise ValueError('Invalid manifest path')
  state=hashlib.sha256()
  with p.open('rb') as f:
   for block in iter(lambda:f.read(1024*1024),b''):state.update(block)
  h=state.hexdigest()
  if p.stat().st_size!=row['bytes'] or h!=row['sha256']:raise ValueError('Publication content mismatch: '+name)
 print(len(index['files']),'publication files verified')
if __name__=='__main__':main()
