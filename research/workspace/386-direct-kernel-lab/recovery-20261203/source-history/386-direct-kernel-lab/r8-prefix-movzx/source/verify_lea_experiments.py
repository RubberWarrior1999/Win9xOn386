"""Check complete paired architectural traces and collect independent timings."""
from pathlib import Path
import json,hashlib,sys,types
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx';CPUS=['386','dx2','dx4','am5x86']
def normalized(event):
 row=list(event);row[14]&=0xffff # CS is an architectural 16-bit selector.
 return row
def check_lab(root,count):
 reports=[]
 for cpu in CPUS:
  r=json.loads((root/cpu/'results.json').read_text());assert r['status']==1 and not r['host_window_visible'];assert len(r['cases'])==count
  for n in range(0,count,2):
   old,new=r['cases'][n:n+2];assert old['mode']==new['mode']and old['family']==new['family']
   assert [normalized(x)for x in old['events']]==[normalized(x)for x in new['events']],(root,cpu,old['name'],'events')
   assert normalized(old['final_state'])==normalized(new['final_state']),(root,cpu,old['name'],'final')
   vectors=[e[0]for e in old['events']];expected={1:[1,1,1],2:[1],10:[1,1,14,1]}[old['mode']];assert vectors==expected,(cpu,old['name'],vectors)
   reports.append({'cpu':cpu,'case':old['name'],'vectors':vectors,'full_defined_context_equal':True})
 return reports
def main():
 labs={'lea67':check_lab(O/'lea67/exception-lab-dr-rf',6),'lea_mov':check_lab(O/'lea-mov/exception-lab',18)}
 timings={}
 for name,root in [('lea67_result16',O/'lea67/timing'),('lea67_result32_bounded',O/'lea67/timing32'),('lea_mov',O/'lea-mov/timing-reviewed')]:
  timings[name]=[]
  for cpu in CPUS:
   r=json.loads((root/cpu/'results.json').read_text());assert not r.get('host_window_visible',r.get('host_window_visible',True));assert r['samples_per_variant']==16
   for t in r['tests']:
    assert len(t['old_PIT_ticks'])==len(t['new_PIT_ticks'])==16
    timings[name].append({'cpu':cpu,**{k:t[k]for k in ['name','old_bytes','new_bytes','old_median','new_median','PIT_ticks_saved','harness_percent_reduction','approx_interpreter_cycles_saved_per_call']}})
 report={'architectural_checks':labs,'timings':timings,'scope':'Actual IDT TF, execution-breakpoint and instruction-fetch PF contexts. CS compared as its defined 16-bit selector; all eight full GPRs, flags, EIP, CR2, error, DR6 and other segments compared. Transparent retry; arbitrary debugger/handler state edits excluded. PIT is the pinned 86Box interpreter, not physical CPU timing or a Windows workload.'};(O/'LEA-experiments-verified.json').write_text(json.dumps(report,indent=2));print('Verified',sum(len(v)for v in labs.values()),'paired real-IDT cases and',sum(len(v)for v in timings.values()),'per-CPU timing comparisons',flush=True)
if __name__=='__main__':main()
