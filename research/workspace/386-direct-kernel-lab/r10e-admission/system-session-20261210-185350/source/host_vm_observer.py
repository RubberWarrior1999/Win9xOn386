"""Low-cost read-only Toolhelp sampling; never controls a foreign process."""
from pathlib import Path
import ctypes,json,threading,time,datetime,hashlib
from ctypes import wintypes as W
class Entry(ctypes.Structure):
 _fields_=[('dwSize',W.DWORD),('cntUsage',W.DWORD),('th32ProcessID',W.DWORD),('th32DefaultHeapID',ctypes.c_size_t),
 ('th32ModuleID',W.DWORD),('cntThreads',W.DWORD),('th32ParentProcessID',W.DWORD),('pcPriClassBase',W.LONG),('dwFlags',W.DWORD),('szExeFile',W.WCHAR*260)]
def vm_processes():
 k=ctypes.WinDLL('kernel32',use_last_error=True);k.CreateToolhelp32Snapshot.argtypes=[W.DWORD,W.DWORD];k.CreateToolhelp32Snapshot.restype=W.HANDLE
 k.Process32FirstW.argtypes=[W.HANDLE,ctypes.POINTER(Entry)];k.Process32NextW.argtypes=[W.HANDLE,ctypes.POINTER(Entry)];k.CloseHandle.argtypes=[W.HANDLE]
 h=k.CreateToolhelp32Snapshot(2,0);assert h!=ctypes.c_void_p(-1).value
 try:
  e=Entry();e.dwSize=ctypes.sizeof(e);ok=k.Process32FirstW(h,ctypes.byref(e));rows=[]
  while ok:
   name=e.szExeFile.lower()
   if name.startswith(('86box','qemu-system')) or name=='virtualboxvm.exe':rows.append(dict(pid=e.th32ProcessID,name=e.szExeFile))
   ok=k.Process32NextW(h,ctypes.byref(e))
  return sorted(rows,key=lambda r:r['pid'])
 finally:k.CloseHandle(h)
class Observer:
 def __init__(self,case):
  self.case=Path(case);self.stop_event=threading.Event();self.lock=threading.Lock();self.rows=[];self.errors=[];self.samples=0;self.overlap=False;self.own_seen=False
  self.thread=threading.Thread(target=self.loop,name='read-only-VM-resource-observer',daemon=True)
 def sample(self):
  with self.lock:return self._sample()
 def _sample(self):
  p=self.case/'process.json';pid=json.loads(p.read_text())['pid'] if p.exists() else None
  active=vm_processes();own=any(r['pid']==pid for r in active);foreign=[r for r in active if r['pid']!=pid]
  self.samples+=1;self.own_seen|=own;self.overlap|=own and bool(foreign)
  state=dict(own_PID=pid,own_active=own,foreign=foreign)
  if not self.rows or any(self.rows[-1][k]!=v for k,v in state.items()):self.rows.append(dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),**state))
  return own
 def loop(self):
  while not self.stop_event.is_set():
   try:self.sample()
   except Exception as ex:self.errors.append(dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),error=repr(ex)))
   self.stop_event.wait(1)
 def __enter__(self):self.thread.start();return self
 def __exit__(self,*args):
  # Follow only our recorded VM's ordinary exit, without treating a foreign
  # machine as ours. Never kill, pause, reset or open a control connection.
  end=time.monotonic()+30
  while time.monotonic()<end:
   try:
    if not self.sample():break
   except Exception as ex:self.errors.append(dict(error=repr(ex)));break
   time.sleep(1)
  self.stop_event.set();self.thread.join(5);assert not self.thread.is_alive()
  if not self.case.exists():return
  out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),samples=self.samples,states=self.rows,errors=self.errors,
   own_VM_observed=self.own_seen,foreign_overlap_observed=self.overlap,read_only=True,foreign_processes_controlled=False,
   host_exclusive_timing_certified=False,
   scope='One-second process sampling may miss short overlaps. Emulated-model results remain separate from host or physical CPU throughput.')
  p=self.case/'host-concurrency-observation.json';p.open('x').write(json.dumps(out,indent=2))
def wrap(function,case):
 def observed(*args,**kwargs):
  with Observer(case):return function(*args,**kwargs)
 return observed
if __name__=='__main__':print(json.dumps(dict(read_only_VM_processes=vm_processes(),no_process_control=True)))
