"""Separate local cost repeatability from enclosing-operation variation."""
from pathlib import Path
import sys,collections,statistics
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
tags=['fe-r10e-A0','fe-r10e-A1'];data={}
for tag in tags:
 result=read(f'windows/{tag}/results.json');assert result['clean_guest_shutdown_verified']
 assert read(f'windows/{tag}/graphics-analysis.json')['graphics_pass'] and read(f'windows/{tag}/cursor-analysis.json')['pass']
 st=read(f'windows/{tag}/window-observer-stats.json');assert st['variant']==1 and st['dropped']==st['faults']==st['pending_window']+1==st['pending_function']+1==st['identity_fail']==st['fetch_guard_fail']==st['context_change']==st['outside_entry']==0
 data[tag]={k:read(f'windows/{tag}/window-observer-{k}.json')for k in ['windows','functions']}
def pair(rows):
 count=collections.Counter();out={}
 for r in rows:
  k=(r['step'],r['path'],r['exit']);n=count[k];count[k]+=1;out[k+(n,)]=r
 return out
report={}
for kind in ['windows','functions']:
 a,b=[pair(data[t][kind])for t in tags];same=set(a)==set(b);paired=[]
 for key in sorted(set(a)&set(b)):
  x,y=a[key],b[key];paired.append({'key':key,'A0_cycles':x['cycles'],'A1_cycles':y['cycles'],'difference':y['cycles']-x['cycles']})
 ds=[x['difference']for x in paired]
 report[kind]={'keys_equal':same,'counts':[len(a),len(b)],'same_cycle_count':sum(x==0 for x in ds),'difference_range':[min(ds),max(ds)],'sum_difference':sum(ds),'median_difference':statistics.median(ds),'rows':paired}
 groups=[]
 for path in [1,2]:
  for exit in [0x9dc,0x9ed]:
   rows=[r for r in data[tags[0]][kind]if r['path']==path and r['exit']==exit]
   if rows:groups.append({'path':path,'exit':hex(exit),'n':len(rows),'cycles_min':min(r['cycles']for r in rows),'cycles_max':max(r['cycles']for r in rows)})
 report[kind]['A0_groups']=groups
write('integration-round1/FE-AA-measurement.json',{'UTC':now(),'cases':tags,'observer_sha256':sha(E/'integration-round1/emulator/app/86Box-win9x-profiler.exe'),'results':report,'local_window_repeatability':report['windows']['keys_equal']and report['windows']['same_cycle_count']==105,'not_an_AB_measurement':True,'candidate_installed':False,'A0_startup_included_ScanDisk_not_timed_as_optimization_gain':True,'Windows_function_cost_is_model_TSC_not_wall_clock_or_hardware_cycles':True})
print(json.dumps({k:{j:v for j,v in r.items()if j!='rows'}for k,r in report.items()},indent=2),flush=True)
