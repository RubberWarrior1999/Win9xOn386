"""Switch only the disposable stopped trial DLL, preserve and reset its log."""
from pathlib import Path
import sys,struct,ctypes,os,msvcrt,json
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error';T=O/'trial-vm'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
from fat_image import FATImage
assert len(sys.argv)==3 and sys.argv[1] in ['original','patched']
label=sys.argv[2];assert label.replace('-','').isalnum()
old=(O/'MSXML.DLL').read_bytes();new=(O/'runtime-patch/MSXML-386.DLL').read_bytes();replacement=old if sys.argv[1]=='original' else new
k=ctypes.WinDLL('kernel32',use_last_error=True);k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p
h=k.CreateFileW(str(T/'disk.img'),0xc0000000,0,None,3,0x80,None)
if h==ctypes.c_void_p(-1).value:raise OSError(ctypes.get_last_error(),'Stop the trial first')
with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'r+b',buffering=0) as f:
 try:
  log=locate(f,('REGFIX.BIN',))[0];(O/'registration-probe'/('log-before-'+label+'.bin')).write_bytes(log)
 except AssertionError:pass
 actual,positions,_=locate(f,('WINDOWS','SYSTEM','MSXML.DLL'));assert actual in [old,new]
 f.seek(0);disk=f.read();start=struct.unpack_from('<I',disk,454)[0]*512;fat=FATImage(disk[start:]);fat.write('REGFIX.BIN',b'')
 cursor=0
 for physical,n in positions:
  size=min(n,len(replacement)-cursor)
  if size>0:fat.d[physical-start:physical-start+size]=replacement[cursor:cursor+size]
  cursor+=size
 f.seek(start);f.write(fat.d);f.flush();os.fsync(f.fileno())
 assert locate(f,('WINDOWS','SYSTEM','MSXML.DLL'))[0]==replacement
 f.seek(start+fat.root);directory=f.read(fat.root_size)
 entries=[directory[a:a+32] for a in range(0,len(directory),32) if directory[a:a+11]==b'REGFIX  BIN']
 assert len(entries)==1 and struct.unpack_from('<I',entries[0],28)[0]==0 and struct.unpack_from('<H',entries[0],26)[0]==0
print('Trial only: installed',sys.argv[1],'DLL and reset structured log.')
