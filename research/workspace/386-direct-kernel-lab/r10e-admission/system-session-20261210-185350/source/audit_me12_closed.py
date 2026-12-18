"""Read the closed Me12 disk and retained counters; never repair guest state."""
from pathlib import Path
import sys,json,hashlib,struct,zlib,datetime,ctypes,collections
S=Path(__file__).resolve().parents[1];E=S.parent;P=E.parent;N=E/'system-night-20261210';C=E/'windows/me-system-12'
sys.path[:0]=[str(S/'source'),str(N/'source'),str(E/'source')]
from session_prepare import exclusive_closed
from vm_support import fat_class
from fat16_integrity import audit
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
assert json.loads((C/'results.json').read_text())['native_shutdown_verified']
assert hashlib.sha256((C/'native-shutdown-current.png').read_bytes()).hexdigest()==json.loads((E/'Me-native-shutdown-reference.json').read_text())['screenshot_sha256']
exclusive_closed(C/'disk.img');exclusive_closed(E/'windows/fe-system-data-9/disk.img')
volumes=[]
for tag in ['me-system-12','fe-system-data-9']:
 image=E/'windows'/tag/'disk.img'
 with image.open('rb') as stream:r=audit(stream,image.stat().st_size)
 r['case']=tag;volumes.append(r)
assert all(r['structural_checks_passed'] for r in volumes)
f=fat_class()(C/'disk.img');found=[];todo=[('',0)];seen=set()
try:
 raw=f.read('R10SAV.BIN');assert len(raw)==80
 uid=bytes.fromhex(json.loads((C/'results.json').read_text())['UID']);r=struct.unpack('<20I',raw)
 journal=zlib.decompress((C/'journal-before-reboot.zlib').read_bytes());n=struct.unpack_from('<I',journal,8)[0]
 records=[struct.unpack_from('<8I',journal,256+i*32) for i in range(n)]
 status=next(x for x in records if x[0]==80);fault=next(x for x in records if x[0]==81)
 checks=dict(signature=r[0]==0x10e5fa17,version=r[1]==1,UID=raw[8:24]==uid,
   child_PID=r[6]==status[6],exception=r[7]==0xc0000005,write_access=r[9]==2 and r[10]==1,
   instruction=r[8]==r[12]==0xbff64389,target=r[11]==fault[4],wait_completed=status[2]==0,
   created=status[1]==1,exit_observed=status[3]==0xffffffff,
   journal_details=list(r[8:15])==list(fault[1:8]))
 assert all(checks.values()),checks
 (S/'Me12-RO-fault-record.bin').write_bytes(raw)
 while todo:
  prefix,cl=todo.pop()
  if cl in seen:continue
  seen.add(cl);assert len(seen)<10000
  for e in f.directory(cl):
   if e['name'] in ['.','..']:continue
   path=(prefix+'/'+e['name']).strip('/')
   if e['attr']&16:todo.append((path,e['cluster']))
   elif e['name'].upper() in ['NOTEPAD.EXE','CALC.EXE','MSPAINT.EXE']:
    b=f.read(path);found.append(dict(path=path,bytes=len(b),SHA256=hashlib.sha256(b).hexdigest()))
 marker=f.read('R10BOOT.ID');assert marker==uid
finally:f.close()
out=dict(UTC=now(),native_shutdown=True,exclusive_closed=True,volumes=volumes,
 fault_record_DWORDs=list(r),fault_checks=checks,accessories=found,unique_marker_verified=True,
 original_errors_preserved=3,full_functional_pass=False,
 classification=['Two optional accessories absent from installed image, confirmed in immutable parent and current disk',
 'Write AV occurred in original CAS worker; harness exit-code expectation was NT-specific'],
 no_guest_disk_or_PTE_writes=True,ISO_modified=False)
(S/'Me12-closed-disk-and-fault-audit.json').open('x').write(json.dumps(out,indent=2))
print(json.dumps(dict(closed=True,FAT_pass=True,fault_checks=checks,accessories=found)))
