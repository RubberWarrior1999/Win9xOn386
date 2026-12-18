"""Sampled allocation/free-space summary, explicitly not exclusive SSD usage."""
from pathlib import Path
import sys,json,datetime,os
N=Path(__file__).resolve().parents[1];E=N.parent
sys.path.insert(0,str(E/'source'));from resources import sample,allocated
label=sys.argv[1];out=N/(label+'.json');assert not out.exists()
now=sample(label,scan=True);initial=json.loads((N/'storage-initial.json').read_text())
base=json.loads((E/'resource-baseline.json').read_text())
records=[];incomplete=0
for line in (E/'resource-samples.jsonl').read_text().splitlines():
 try:r=json.loads(line)
 except json.JSONDecodeError:incomplete+=1;continue
 if r['UTC']>=initial['UTC']:records.append(r)
new=[];seen=set()
for root,dirs,files in os.walk(N):
 dirs[:]=[x for x in dirs if x!='__pycache__']
 for name in files:
  p=Path(root)/name;s=p.stat();key=(s.st_dev,s.st_ino)
  if key in seen:continue
  seen.add(key)
  new.append(dict(path=str(p.relative_to(N)),logical_bytes=s.st_size,allocated_bytes=allocated(p),hardlink_count=s.st_nlink))
new.sort(key=lambda r:r['allocated_bytes'],reverse=True)
alloc=[r for r in records if 'session_allocated_bytes' in r]
result=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),initial=initial,final=now,
 sampled_records=len(records),incomplete_resource_lines=incomplete,
 minimum_sampled_SSD_free_bytes=min(r['SSD_free_bytes'] for r in records),
 maximum_sampled_R10e_allocated_bytes=max(r['session_allocated_bytes'] for r in alloc),
 net_R10e_growth_during_this_session_bytes=now['session_allocated_bytes']-initial['session_allocated_bytes'],
 cumulative_R10e_growth_bytes=now['session_allocated_bytes']-base['initial_session_allocated_bytes'],
 cumulative_limit_bytes=base['max_project_growth_bytes'],largest_new_paths_in_session_directory=new[:20],
 qualifications=['Maximum/minimum are sampled, not continuous high-water marks.',
                 'SSD free space is shared with other projects; its entire decline is not attributed to this session.',
                 'GetCompressedFileSizeW is cluster rounded. Hardlink deduplication is within R10e only; links to external runtime DLLs can conservatively overcount project growth.',
                 'New private floppy images are ROM/PIT instrumentation, not duplicate Windows HDDs. No new Windows RAW, ISO or downloaded installation media.'])
out.write_text(json.dumps(result,indent=2));print(json.dumps(dict(path=str(out),initial_free=initial['SSD_free_bytes'],final_free=now['SSD_free_bytes'],cumulative_growth=result['cumulative_R10e_growth_bytes'],session_growth=result['net_R10e_growth_during_this_session_bytes'])))
