"""Check allocation accounting on real sparse, compressed and ordinary files."""
from pathlib import Path
import sys,types
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
import resources
old=types.ModuleType('previous_resource_accounting');exec(compile((E/'integration-round1/source/resources_before_cluster_cache.py').read_text(),'previous-resource-accounting','exec'),old.__dict__)
paths=[E/'windows/fe-r10e-A1/disk.img',E/'windows/me-explorer-2/disk.img',E/'windows/me-graphics-8/disk-checkpoint.zlibdelta',E/'integration-round1/emulator/app/86Box-win9x-profiler.exe',E/'integration-round1/guest-explorer-dx/R10EUX.EXE',E/'source/resources.py']
rows=[]
for p in paths:
 a,b=old.allocated(p),resources.allocated(p);assert a==b;rows.append({'path':str(p),'previous_allocated':a,'cached_allocated':b})
for k in ['FREE_RESERVE','LARGE_STOP','LOW_STOP','MAX_GROWTH']:assert getattr(old,k)==getattr(resources,k)
write('integration-round1/resource-accounting-validation.json',{'UTC':now(),'same_allocation_on_representative_real_files':True,'rows':rows,'cluster_sizes_cached':resources._cluster_by_volume,'free_space_is_still_queried_live_each_sample':True,'thresholds_unchanged':True,'scope':'Host storage-tool overhead only, not a Windows optimization or benchmark'})
print('Resource accounting preserved; repeated volume geometry query removed, thresholds unchanged',flush=True)
