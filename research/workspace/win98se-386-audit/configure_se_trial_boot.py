"""Avoid an interactive failed-boot menu in the disposable registration trial."""
from pathlib import Path
import sys,struct,ctypes,os,msvcrt,re
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error';T=O/'trial-vm'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
from fat_image import FATImage
k=ctypes.WinDLL('kernel32',use_last_error=True);k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p
h=k.CreateFileW(str(T/'disk.img'),0xc0000000,0,None,3,0x80,None)
if h==ctypes.c_void_p(-1).value:raise OSError(ctypes.get_last_error(),'Stop the trial first')
with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'r+b',buffering=0) as f:
 old=locate(f,('MSDOS.SYS',))[0]
 text=old.decode('cp1252');lines=[x for x in text.splitlines() if x and not x.startswith(';')]
 lines=[x for x in lines if not x.lower().startswith(('bootwarn=','bootmenu=','autoscan='))]
 at=next(i for i,x in enumerate(lines) if x.lower()=='[options]')+1
 lines[at:at]=['BootWarn=0','BootMenu=0','AutoScan=0']
 new=('\r\n'.join(lines)+'\r\n;').encode('cp1252');assert len(new)<=len(old)
 new=new.ljust(len(old),b'x')
 f.seek(0);disk=f.read();start=struct.unpack_from('<I',disk,454)[0]*512;fat=FATImage(disk[start:]);fat.write('MSDOS.SYS',new)
 f.seek(start);f.write(fat.d);f.flush();os.fsync(f.fileno());assert locate(f,('MSDOS.SYS',))[0]==new
print('Trial only: BootWarn=0, BootMenu=0, AutoScan=0; actual installation unchanged.')
