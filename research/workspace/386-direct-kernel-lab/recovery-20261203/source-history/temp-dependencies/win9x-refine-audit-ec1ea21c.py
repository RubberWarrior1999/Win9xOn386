from pathlib import Path
import collections,importlib.util,json,sys,types
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/full-audit'
source=Path(__file__).with_name('win9x-full-instruction-audit.py')
# Load the extraction/scanning definitions without re-running cabinet extraction.
ns={'__file__':str(source),'__name__':'audit_definitions'}
exec(source.read_text().split('all_rows=[];cab_reports=[];catalog=[]')[0],ns)
spec=importlib.util.spec_from_file_location('classify',source.with_name('win9x-classify-candidates.py'));c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
rows=json.loads((O/'instruction-candidates.json').read_text());corrected=0;ledec=[]
for ix,row in enumerate(rows):
 if row.get('format')=='NE':
  b=Path(row['path']).read_bytes();fmt,blocks=ns['blocks'](b)
  if any(mode==32 for label,base,buf,mode in blocks):rows[ix]=ns['scan'](row);corrected+=1
 if row.get('format')not in ['LE','W3']or not row['sites']:continue
 b=Path(row['path']).read_bytes();fmt,blocks=ns['blocks'](b);bylabel={label:(base,buf,mode)for label,base,buf,mode in blocks}
 for s in row['sites']:
  if 'cmpxchg'not in s['instruction']and'xadd'not in s['instruction']:continue
  base,buf,mode=bylabel[s['block']]
  if mode!=32:continue
  class Proxy:
   def get_data(self,at,size):return buf[at-base:at-base+size]
  p=Proxy();i=next(c.MD.disasm(p.get_data(int(s['address'],0),15),int(s['address'],0)))
  decision=c.classify_loop(p,i)if'cmpxchg'in i.mnemonic else{'kind':'XADD-return-review'}
  if'xadd'in i.mnemonic and len(i.operands)==2 and i.operands[1].type==c.capstone.x86.X86_OP_REG:
   reg=i.reg_name(i.operands[1].reg)
   if reg in c.ALIASES:decision['liveness']=c.live(p,i.address+i.size,reg)
  ledec.append({'system':row['system'],'file':row['name'],'source':row['path'],'sha256':row['sha256'],
                'block':s['block'],'address':s['address'],'instruction':s['instruction'],'classification':decision,
                'status':'linear-decode candidate; independent boundary/entry verification remains required'})
(O/'instruction-candidates.json').write_text(json.dumps(rows,indent=2))
(O/'LE-loop-decisions.json').write_text(json.dumps(ledec,indent=2))
summary=json.loads((O/'summary.json').read_text())
for item in summary:
 rs=[r for r in rows if r['system']==item['system']]
 item['candidate_counts']=dict(collections.Counter(s['instruction'].split()[1]if s['instruction'].startswith('lock ')else s['instruction'].split()[0]for r in rs for s in r['sites']))
 item['NE_USE32_segment_flags_honored']=True
(O/'summary.json').write_text(json.dumps(summary,indent=2))
print(json.dumps({'NE_files_rescanned_with_USE32':corrected,'LE_atomic_candidates':len(ledec),'LE_loop_kinds':dict(collections.Counter(x['classification']['kind']for x in ledec))}),flush=True)
