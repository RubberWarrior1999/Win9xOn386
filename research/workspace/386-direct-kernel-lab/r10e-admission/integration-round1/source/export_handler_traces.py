"""Bounded read-only export; count/shape mismatches fail instead of hiding loss."""
import gzip,json,hashlib
def export_handler_traces(rpc,case,metadata):
 rows=metadata['trace'];assert len(rows)==4
 index=[]
 for slot,row in enumerate(rows):
  assert row['error']==slot+4
  n=row['retained'];assert isinstance(n,int)and 0<=n<=4096 and row['total']>=n
  target=case/f'handler-error{slot+4}.jsonl.gz';assert not target.exists()
  written=0
  with target.open('xb')as raw:
   with gzip.GzipFile(fileobj=raw,mode='wb',mtime=0)as packed:
    for at in range(0,n,64):
     batch=rpc(f'w9h trace {slot} {at} {min(64,n-at)}')['records']
     assert len(batch)==min(64,n-at),'Handler trace payload missing rows'
     for state in batch:
      assert len(state)==64 and all(isinstance(v,int)and 0<=v<2**32 for v in state)
      packed.write((json.dumps(state,separators=(',',':'))+'\n').encode());written+=1
  with gzip.open(target,'rt',encoding='utf-8')as verify:
   assert sum(1 for line in verify)==n==written
  index.append({'error':slot+4,'event':row['event'],'retained':n,'total':row['total'],'all_retained_exported':True,'trace_truncated_in_emulator':row['total']!=n,'path':str(target),'sha256':hashlib.sha256(target.read_bytes()).hexdigest()})
 return index
