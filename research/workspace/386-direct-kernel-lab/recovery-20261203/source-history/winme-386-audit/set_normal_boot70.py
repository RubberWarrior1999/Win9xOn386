"""Select normal boot automatically in the stopped diagnostic guest."""
from pathlib import Path
import ctypes as C,struct,json
root=Path(__file__).resolve().parent;vm=root/'vm70/Me - 386 - boot diagnosis';out=root/'reports/install-386-v2/boot-failure/runtime-patch'
k=C.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=C.c_void_p;k.GetExitCodeProcess.argtypes=[C.c_void_p,C.POINTER(C.c_ulong)];k.CloseHandle.argtypes=[C.c_void_p]
h=k.OpenProcess(0x1000,False,6540)
if h:
    code=C.c_ulong();assert k.GetExitCodeProcess(h,C.byref(code));k.CloseHandle(h);assert code.value!=259,'Stop emulator first'
old=(out.parent/'hardware-protection-live/installed/MSDOS.SYS').read_bytes()
addition=b'BootMenu=1\r\nBootMenuDefault=1\r\nBootMenuDelay=3\r\nBootWarn=0\r\nBootSafe=0\r\n'
new=old.replace(b'[Options]\r\n',b'[Options]\r\n'+addition,1);new=new[:len(old)-2]+b'\r\n';assert len(new)==len(old)>1024
(out/'MSDOS-before-normal-boot.SYS').write_bytes(old);(out/'MSDOS-normal-boot.SYS').write_bytes(new)
with (vm/'disk.img').open('r+b')as f:
    m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);b=f.read(512)
    bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
    rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;f.seek((start+res)*bps);fat=f.read(spf*bps);f.seek(rsec*bps);directory=f.read(nr*32)
    e=next(directory[i:i+32]for i in range(0,len(directory),32)if directory[i:i+11]==b'MSDOS   SYS');assert struct.unpack_from('<I',e,28)[0]==len(old)
    c=struct.unpack_from('<H',e,26)[0];positions=[];actual=b''
    while 2<=c<65520:
        pos=(dsec+(c-2)*spc)*bps;positions.append(pos);f.seek(pos);actual+=f.read(spc*bps);c=struct.unpack_from('<H',fat,c*2)[0]
    assert actual[:len(old)]==old;patched=new+actual[len(new):]
    for i,pos in enumerate(positions):f.seek(pos);f.write(patched[i*spc*bps:(i+1)*spc*bps])
    f.flush();readback=b''
    for pos in positions:f.seek(pos);readback+=f.read(spc*bps)
    assert readback==patched
(out/'normal-boot-config.json').write_text(json.dumps({'changed_file':'MSDOS.SYS','options':addition.decode(),'verified_readback':True,'backup':str(out/'MSDOS-before-normal-boot.SYS'),'reference':'https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/118/579.HTM'},indent=2))
print('Normal startup configured and verified on diagnostic disk.')
