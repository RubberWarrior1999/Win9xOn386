"""Install prepared same-length VMM32 patch on stopped VM with full backup."""
from pathlib import Path
import sys,ctypes as C,hashlib,json,shutil
from fat_file import DISK,locate
OUT=Path(__file__).resolve().parent
k=C.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.argtypes=[C.c_ulong,C.c_int,C.c_ulong];k.OpenProcess.restype=C.c_void_p
k.GetExitCodeProcess.argtypes=[C.c_void_p,C.POINTER(C.c_ulong)];k.CloseHandle.argtypes=[C.c_void_p]
pid=int(sys.argv[1]);h=k.OpenProcess(0x1000,False,pid)
if h:
    code=C.c_ulong();assert k.GetExitCodeProcess(h,C.byref(code));k.CloseHandle(h)
    assert code.value!=259,'Guest must be stopped'
backup=OUT/'disk-before-ac-detection.img';assert backup.exists()
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
before_hash=sha(DISK);backup_hash=sha(backup)
if before_hash!=backup_hash:
    # A final emulator flush can happen while closing. Preserve both snapshots.
    backup=OUT/'disk-stopped-before-ac-detection.img';assert not backup.exists()
    shutil.copy2(DISK,backup);backup_hash=sha(backup)
assert before_hash==backup_hash
old=(OUT/'VMM32-before.VXD').read_bytes();new=(OUT/'VMM32-ac-detection.VXD').read_bytes()
assert len(old)==len(new)
with DISK.open('r+b') as f:
    actual,positions,slack=locate(f);assert actual==old,'Installed file changed since inspection'
    payload=new+slack[len(new):];cursor=0
    for off,n in positions:
        chunk=payload[cursor:cursor+n]
        if chunk!=slack[cursor:cursor+n]:f.seek(off);assert f.write(chunk)==len(chunk)
        cursor+=n
    f.flush()
    rb,_,allbytes=locate(f);assert rb==new;assert allbytes==payload
# Compare the entire disk. No metadata, FAT, unrelated file or slack changed.
allowed=[];cursor=0
for off,n in positions:
    allowed += [off+i for i in range(n) if cursor+i<len(old) and old[cursor+i]!=new[cursor+i]]
    cursor+=n
changed=[];pos=0
with DISK.open('rb') as a,backup.open('rb') as b:
    while x:=a.read(4*1024**2):
        y=b.read(len(x));assert len(x)==len(y)
        if x!=y:changed.extend(pos+i for i,(v,w) in enumerate(zip(x,y)) if v!=w)
        pos+=len(x)
    assert not b.read(1)
assert changed==sorted(allowed)
report={'stopped_pid':pid,'disk':str(DISK),'backup':str(backup),'disk_sha256_before':before_hash,'disk_sha256_after':sha(DISK),'verified_full_disk_diff':True,'changed_disk_bytes':len(changed),'changed_disk_offsets':[hex(x) for x in changed],'vmm32_sha256_after':hashlib.sha256(new).hexdigest(),'file_length_unchanged':True,'unrelated_files_FAT_directory_and_slack_unchanged':True}
(OUT/'installation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
