from pathlib import Path
import json,collections,importlib.util,pickle,struct,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/arithmetic/LE';O.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(spec);spec.loader.exec_module(lab)
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());groups=collections.defaultdict(list)
for row in rows:
 if row['format']=='LE':groups[row['sha256']].append(row)
s=Path(r'C:\Users\user\AppData\Local\Temp\win9x-indirect-le.py').read_text();a=s.index("b=Path(row['path']).read_bytes()");z=s.index('  orders=',a);lines=s[a:z].splitlines();source=lines[0]+'\n'+'\n'.join(v[2:]if v.startswith('  ')else v for v in lines[1:])
source=source.replace("weak={v:'internal address-taken fixup'for v in fix.values()if valid(*v)and v not in seen};walk(weak,'address-taken candidate; runtime use unproved')","weak={}")
source=source.replace('for o,a in targets:\n',"if evidence=='indexed internal pointer table; bound unproved':targets=[]\n    for o,a in targets:\n")
code=compile(source,'LE-DDB-flow','exec');start=time.monotonic()
for n,(sha,rr)in enumerate(groups.items(),1):
 row=rr[0];out=O/(sha+'.pickle')
 if out.exists():continue
 try:
  exec(code,globals())
  segs={j:{'buffer':buf,'mode':32,'flags':objs[j-1].flags,'file_offset':None}for j,buf in buffers.items()}
  rec={'seen':seen,'tiers':tiers,'parents':parents,'segments':segs,'fix':fix,'fields':fields,'entries':seeds,'tables':[],'warnings':[],'budget':len(seen)>=1000000,'aliases':rr,'format':'LE','source_fixup_model':'LE internal targets, DDB/service and direct proven flow; indexed unbounded table targets excluded'}
  with out.open('wb')as f:pickle.dump(rec,f,protocol=4)
 except Exception as exc:(O/(sha+'.error.json')).write_text(json.dumps({'source':row['path'],'error':str(exc)}))
 if n%25==0:print('LE',n,'/',len(groups),'seconds',round(time.monotonic()-start),flush=True)
print('LE completed',len(groups),flush=True)
