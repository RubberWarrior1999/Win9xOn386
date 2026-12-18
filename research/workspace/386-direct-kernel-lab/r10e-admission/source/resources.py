"""Session storage guard: real SSD free space, sparse allocated bytes and content sharing."""
from pathlib import Path
import os,json,ctypes,datetime,shutil,argparse
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r10e-admission';GB=10**9
FREE_RESERVE=25*GB;LARGE_STOP=35*GB;LOW_STOP=25*GB;MAX_GROWTH=10*GB
_cluster_by_volume={}
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def allocated(path):
    if os.name!='nt':return path.stat().st_blocks*512
    high=ctypes.c_ulong(0);f=ctypes.windll.kernel32.GetCompressedFileSizeW;f.argtypes=[ctypes.c_wchar_p,ctypes.POINTER(ctypes.c_ulong)];f.restype=ctypes.c_ulong;low=f(str(path),ctypes.byref(high))
    size=(high.value<<32)|low if low!=0xffffffff or ctypes.windll.kernel32.GetLastError()==0 else path.stat().st_size
    # Uncompressed files may report logical length; round conservatively to clusters.
    volume=str(path.anchor)
    if volume not in _cluster_by_volume:
        sectors=ctypes.c_ulong();bytes_per_sector=ctypes.c_ulong();free_clusters=ctypes.c_ulong();total_clusters=ctypes.c_ulong()
        ok=ctypes.windll.kernel32.GetDiskFreeSpaceW(volume,ctypes.byref(sectors),ctypes.byref(bytes_per_sector),ctypes.byref(free_clusters),ctypes.byref(total_clusters))
        _cluster_by_volume[volume]=sectors.value*bytes_per_sector.value if ok else 4096
    cluster=_cluster_by_volume[volume]
    return ((size+cluster-1)//cluster)*cluster
def usage():
    seen=set();rows=[];total=0
    for root,dirs,files in os.walk(O):
        dirs[:]=[d for d in dirs if d not in ['__pycache__']]
        for name in files:
            p=Path(root)/name
            try:
                s=p.stat();key=(s.st_dev,s.st_ino)
                n=0 if key in seen else allocated(p);seen.add(key);total+=n;rows.append({'path':str(p.relative_to(O)),'logical_bytes':s.st_size,'allocated_bytes':n,'hardlink_count':s.st_nlink})
            except (FileNotFoundError,PermissionError):continue
    return total,sorted(rows,key=lambda r:r['allocated_bytes'],reverse=True)
def sample(label,scan=False):
    free=shutil.disk_usage(P).free;record={'UTC':now(),'label':label,'SSD_free_bytes':free,'large_operations_allowed':free>=LARGE_STOP,'low_storage_mode':free<=LOW_STOP}
    if scan:
        n,rows=usage();record.update(session_allocated_bytes=n,largest_new_files=rows[:20])
    O.mkdir(exist_ok=True)
    with (O/'resource-samples.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(record)+'\n')
    start=O/'resource-baseline.json'
    if not start.exists():start.write_text(json.dumps({**record,'initial_session_allocated_bytes':record.get('session_allocated_bytes',0),'reserve_bytes':FREE_RESERVE,'large_stop_bytes':LARGE_STOP,'low_stop_bytes':LOW_STOP,'max_project_growth_bytes':MAX_GROWTH},indent=2),encoding='utf-8')
    return record
def require(label,worst_case_bytes=0,large=False):
    r=sample(label,scan=True);base=json.loads((O/'resource-baseline.json').read_text());growth=r['session_allocated_bytes']-base['initial_session_allocated_bytes']
    if r['SSD_free_bytes']-worst_case_bytes<FREE_RESERVE and worst_case_bytes>0:raise RuntimeError('Resource guard: 25GB operational reserve would be violated; use read-only analysis with zero growth.')
    if r['SSD_free_bytes']<FREE_RESERVE:r['critical_no_growth_analysis_only']=True
    if large and r['SSD_free_bytes']-worst_case_bytes<LARGE_STOP:raise RuntimeError('Resource guard: SSD would fall below35GB; no new images, large snapshots or extensive traces.')
    if worst_case_bytes>10_000_000 and r['SSD_free_bytes']<=LOW_STOP:raise RuntimeError('Resource guard: SSD at/below25GB; only low-consumption work allowed.')
    policy=O/'RESOURCE-POLICY.json'
    limit=int(json.loads(policy.read_text())['max_project_growth_bytes']) if policy.exists() else MAX_GROWTH
    assert limit>0
    if growth+worst_case_bytes>limit:raise RuntimeError('Resource guard: cumulative project growth would exceed'+str(limit//GB)+'GB.')
    r['max_project_growth_bytes']=limit
    r.update(growth_bytes=growth,reserved_worst_case_bytes=worst_case_bytes);return r
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('label',nargs='?',default='periodic');p.add_argument('--large',action='store_true');p.add_argument('--bytes',type=int,default=0);a=p.parse_args();print(json.dumps(require(a.label,a.bytes,a.large),indent=2),flush=True)
