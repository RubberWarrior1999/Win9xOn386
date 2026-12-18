from pathlib import Path
import ctypes,shutil
root=Path(__file__).resolve().parent;vm=root/'vm70/Me - 386 - boot diagnosis'
k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=ctypes.c_void_p;k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)];k.CloseHandle.argtypes=[ctypes.c_void_p]
h=k.OpenProcess(0x1000,False,int((vm/'pid.txt').read_text()))
if h:
 code=ctypes.c_ulong();assert k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h);assert code.value!=259,'Stop Me first'
backup=vm/'disk-after-com-java-success.img';assert not backup.exists();shutil.copy2(vm/'disk.img',backup)
print('Full backup of completed COM and Java repair saved.')
