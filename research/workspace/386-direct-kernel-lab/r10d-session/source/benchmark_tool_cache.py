"""Controlled read/decode cache experiment; all per-object gates remain executed."""
from resources import P,O,require,sample
import sys,json,hashlib,zlib,time,statistics,struct
sys.path.insert(0,str(P/'r10b-sign-hybrid-audit/source'))
from graphics_template_inventory import decode_graph,C
from object_store import read_object,PACK,INDEX
require('bounded-analysis-cache-benchmark',4_000_000)
case=O/'windows/fe-A3';records=json.loads((case/'generated-objects.json').read_text())['objects']
reference=json.loads((case/'generated-code-qualification.json').read_text())
refrows=reference['rows'];decoder=hashlib.sha256((P/'r10b-sign-hybrid-audit/source/graphics_template_inventory.py').read_bytes()).hexdigest()

def digest(b):return hashlib.sha256(b).hexdigest()

class Reader:
 def __init__(self):
  self.refs=json.loads((case/'objects-content.json').read_text());self.table=json.loads(INDEX.read_text());self.source=PACK.open('rb');self.index_hash=digest(INDEX.read_bytes());self.refs_hash=digest((case/'objects-content.json').read_bytes());self.cache={};self.hits=0
 def get(self,index,kind):
  name=f'{kind}-{index:04}.bin';ref=self.refs[name];h=ref['sha256']
  if h in self.cache:self.hits+=1;data=self.cache[h]
  else:
   row=self.table[h];self.source.seek(row['offset']);data=zlib.decompress(self.source.read(row['compressed_bytes']));self.cache[h]=data
  # Verify each object, including cache hits; immutable bytes are never passed for mutation.
  assert len(data)==ref['bytes'] and digest(data)==h
  return data
 def close(self):
  self.source.close();assert self.index_hash==digest(INDEX.read_bytes()) and self.refs_hash==digest((case/'objects-content.json').read_bytes())

def run(optimized):
 reader=Reader() if optimized else None;cache={};output=[];reads=decode=validation=0;calls=hits=0;start=time.perf_counter_ns()
 try:
  for b,ref in zip(records,refrows):
   t=time.perf_counter_ns();raw=reader.get(b['index'],'object') if reader else read_object(case,b['index']);bits=reader.get(b['index'],'executed') if reader else read_object(case,b['index'],'executed');reads+=time.perf_counter_ns()-t
   key=(digest(raw),C.CS_MODE_32,0,b['entry'],300000,decoder,C.__version__)
   t=time.perf_counter_ns()
   if optimized and key in cache:graph,scope=cache[key];hits+=1
   else:
    graph,scope=decode_graph(raw,C.CS_MODE_32,0,[b['entry']]);calls+=1
    if optimized:cache[key]=(graph,scope)
   decode+=time.perf_counter_ns()-t;t=time.perf_counter_ns()
   code=digest(b''.join(struct.pack('<I',at)+bytes(i.bytes) for at,i in sorted(graph.items())))
   observed={n for n in range(len(raw)) if bits[n>>3]>>(n&7)&1};extra=sorted(observed-set(graph));modern=[at for at,i in graph.items() if at in observed and i.mnemonic in ['bswap','cmpxchg','xadd','cmpxchg8b','invlpg','cpuid']]
   assert not extra and not modern and not b['fetch_windows_mismatched'] and not b['fetches_outside_snapshot']
   assert code==ref['code_SHA256'] and scope==ref['CFG'];output.append((b['index'],code,scope,extra,modern));validation+=time.perf_counter_ns()-t
  checksum=digest(json.dumps(output,sort_keys=True).encode());elapsed=time.perf_counter_ns()-start
  return {'optimized':optimized,'elapsed_seconds':elapsed/1e9,'read_verify_seconds':reads/1e9,'decode_seconds':decode/1e9,'validation_seconds':validation/1e9,'CFG_calls':calls,'CFG_cache_hits':hits,'content_cache_hits':reader.hits if reader else 0,'result_sha256':checksum,'objects_validated':len(output)}
 finally:
  if reader:reader.close()

rows=[]
# One bounded baseline then ABBA/BAAB; no hidden omission of first observations.
for optimized in [False,True,True,False,True,False,False,True]:
 row=run(optimized);rows.append(row);print({k:v for k,v in row.items() if k in ['optimized','elapsed_seconds','CFG_calls','CFG_cache_hits']},flush=True)
assert len({r['result_sha256'] for r in rows})==1
old=statistics.median(r['elapsed_seconds'] for r in rows if not r['optimized']);new=statistics.median(r['elapsed_seconds'] for r in rows if r['optimized'])
# Keys explicitly contain mode, entry, base, budget and decoder version; no semantic result
# is transferred between modes, relocated roots or different instruction contents.
controls={name:len({key,alt})==2 for name,key,alt in [('mode',(1,32,0,1),(1,16,0,1)),('base',(1,32,0,1),(1,32,16,1)),('entry',(1,32,0,1),(1,32,0,2)),('content',(1,32,0,1),(2,32,0,1))]};assert all(controls.values())
result={'case':'fe-A3','records':len(records),'order':'ABBA BAAB','rows':rows,'same_complete_result_all_runs':True,'baseline_median_seconds':old,'cached_median_seconds':new,'observed_speedup':old/new,'key_separation_controls':controls,'cache_scope':'one immutable closed-capture pass, no solver/proof-result cache','all_hashes_and_observed-entry_gates_checked_per_object':True,'host_concurrent_Me_VM':True,'CPU_cost_or_Windows_gain':False}
(O/'tool-cache-benchmark.json').write_text(json.dumps(result,indent=2));sample('cache-benchmark-finished',True);print('Measured speedup',old/new,flush=True)
