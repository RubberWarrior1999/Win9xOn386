"""List or retrieve one research artifact without executing it."""
from pathlib import Path
import argparse,gzip,json,hashlib,zipfile,sys
ROOT=Path(__file__).resolve().parents[1]
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('query',nargs='?',default='');a.add_argument('--output',type=Path);args=a.parse_args()
 with gzip.open(ROOT/'research/provenance.json.gz','rt',encoding='utf-8') as f:rows=json.load(f)
 found=[r for r in rows if args.query.casefold() in r['source'].casefold()]
 if not args.output:
  for r in found:print(r['source'],r['bytes'],r['published_sha256'])
  print(len(found),'matches');return
 exact=[r for r in found if r['source']==args.query]
 if len(exact)!=1:raise ValueError('Provide one exact source path from the listing')
 r=exact[0]
 if r['member']:
  with zipfile.ZipFile(ROOT/r['storage']) as z:b=z.read(r['member'])
 else:b=(ROOT/r['storage']).read_bytes()
 if hashlib.sha256(b).hexdigest()!=r['published_sha256']:raise ValueError('Artifact hash mismatch')
 with args.output.open('xb') as f:f.write(b)
 print('Saved verified artifact',args.output)
if __name__=='__main__':main()
