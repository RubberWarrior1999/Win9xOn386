from pathlib import Path
import json,collections,pickle,sys,struct,hashlib,bisect,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/arithmetic/NE';O.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone
C=capstone.x86
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());groups=collections.defaultdict(list)
for row in rows:
 if row['format']=='NE':groups[row['sha256']].append(row)
s=Path(r'C:\Users\user\AppData\Local\Temp\win9x-indirect-ne.py').read_text();a=s.index("b=Path(row['path']).read_bytes()");z=s.index(' byseg=',a)
source=s[a:z];source=' '+source
# Keep the original, reviewed parser/entry traversal, without previous CAS reports.
source=source[1:];source=source.split('\n');source='\n'.join(line[1:]if line.startswith(' ')else line for line in source)
code=compile(source,'NE-entry-flow','exec');widths={0:1,2:2,3:4,5:2,11:6,13:4};reports=[]
start=time.monotonic()
for n,(sha,rr)in enumerate(groups.items(),1):
 cache=O/(sha+'.pickle');row=rr[0]
 if cache.exists():continue
 try:
  exec(code,globals())
  # Only compact strong-flow candidates are persisted with the flow cache.
  result={'seen':seen,'tiers':tiers,'parents':parents,'segments':segments,'fix':fix,'entries':entries,'tables':tables,'warnings':warnings,'budget':budget,'aliases':rr}
  with cache.open('wb')as f:pickle.dump(result,f,protocol=4)
 except Exception as exc:
  (O/(sha+'.error.json')).write_text(json.dumps({'source':row['path'],'error':str(exc)}))
 if n%25==0:print('NE',n,'/',len(groups),'seconds',round(time.monotonic()-start),flush=True)
print('NE complete',len(groups),flush=True)
