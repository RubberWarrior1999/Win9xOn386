"""Back up the stopped experiment and set only its CMOS RTC to 2000-06-15."""
from pathlib import Path
import ctypes,shutil,json,datetime,hashlib
root=Path(__file__).resolve().parent;vm=root/'vm70/Me - 386 - boot diagnosis';out=root/'reports/install-386-v2/boot-failure/rtc-date-fix70'
k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=ctypes.c_void_p;k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)];k.CloseHandle.argtypes=[ctypes.c_void_p]
h=k.OpenProcess(0x1000,False,int((vm/'pid.txt').read_text()))
if h:
 code=ctypes.c_ulong();assert k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h);assert code.value!=259,'Stop emulator first'
assert 'time_sync = disabled'in(vm/'86box.cfg').read_text()
out.mkdir(exist_ok=False);backup=vm/'disk-before-rtc-date-fix.img';assert not backup.exists();shutil.copy2(vm/'disk.img',backup)
nvr=vm/'nvr/asus386.nvr';old=nvr.read_bytes();assert len(old)==128 and old[11]&6==2 and old[0x32]==0x20
(out/'asus386-before.nvr').write_bytes(old);shutil.copy2(vm/'86box.cfg',out/'86box-before.cfg')
new=bytearray(old);date=datetime.datetime(2000,6,15,12,0,0)
bcd=lambda n:(n//10)*16+n%10
values={0:0,2:0,4:12,6:date.isoweekday()%7+1,7:15,8:6,9:0,0x32:20}
for offset,value in values.items():new[offset]=bcd(value)
assert all(a==b for at,(a,b)in enumerate(zip(old,new))if at not in values)
nvr.write_bytes(new);assert nvr.read_bytes()==new
report={'date':date.isoformat(),'reason':'SFP rejected system.cat as untrusted with guest date 2026; embedded signer validity ends 2000 and root validity ends 2020; testing date as cause, not yet confirmed',
 'backup_disk':str(backup),'backup_nvr':str(out/'asus386-before.nvr'),'changes':{hex(at):{'before':hex(old[at]),'after':hex(new[at])}for at in values},
 'bios_settings_preserved':True,'time_sync':'disabled','nvr_sha256':hashlib.sha256(new).hexdigest(),
 'reference':'https://github.com/86Box/86Box/blob/master/src/nvr_at.c'}
(out/'rtc-change.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
