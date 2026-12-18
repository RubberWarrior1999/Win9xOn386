from pathlib import Path
import json,hashlib,zlib,datetime,os
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');D=P/'r10d-session';B=P/'r10b-sign-hybrid-audit';C=P/'r10c-generated-code-contracts';O=P/'r10e-admission'
def read(name):return json.loads((O/name).read_text(encoding='utf-8'))
def write(name,data):
 p=O/name;p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf-8');os.replace(t,p)
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def update(key,state,result,closed=None,remaining=None):
 q=read('queue.json');t=next(t for t in q['tasks'] if t['id']==key);t['state']=state;t['results'].append({'UTC':now(),'result':result})
 if closed:t['closed_obligations'].append(closed)
 if remaining:t['remaining'].append(remaining)
 write('queue.json',q)
def checkpoint(label):
 q=read('queue.json');n=len(q['checkpoints'])+1;name=f'checkpoints/{n:03}.json';q['checkpoints'].append({'UTC':now(),'label':label,'snapshot':name});write(name,q);write('queue.json',q)
def sha(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
class DContent:
 def __init__(self,tag='fe-A3'):
  self.case=D/'windows'/tag;self.refs=json.loads((self.case/'objects-content.json').read_text());self.index=json.loads((D/'content/objects-index.json').read_text());self.f=(D/'content/objects.zlibpack').open('rb');self.cache={}
 def get(self,index,kind='object'):
  ref=self.refs[f'{kind}-{index:04}.bin'];h=ref['sha256']
  if h not in self.cache:
   r=self.index[h];self.f.seek(r['offset']);self.cache[h]=zlib.decompress(self.f.read(r['compressed_bytes']))
  b=self.cache[h];assert len(b)==ref['bytes'] and hashlib.sha256(b).hexdigest()==h;return b
 def close(self):self.f.close()
