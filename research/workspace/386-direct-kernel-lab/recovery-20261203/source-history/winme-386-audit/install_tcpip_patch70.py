"""Install tested TCPIP replacement to stopped diagnostic FAT16 disk only."""
from pathlib import Path
import ctypes as C,struct,json,hashlib,shutil,sys
root=Path(__file__).resolve().parent;vm=root/'vm70/Me - 386 - boot diagnosis';out=root/'reports/install-386-v2/boot-failure/runtime-patch'
k=C.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=C.c_void_p;k.GetExitCodeProcess.argtypes=[C.c_void_p,C.POINTER(C.c_ulong)];k.CloseHandle.argtypes=[C.c_void_p]
atomic=len(sys.argv)>1 and sys.argv[1]=='atomic'
h=k.OpenProcess(0x1000,False,25516 if atomic else int((vm/'pid.txt').read_text()))
if h:
    code=C.c_ulong();assert k.GetExitCodeProcess(h,C.byref(code));k.CloseHandle(h);assert code.value!=259,'Stop diagnostic emulator first'
old=(out/'TCPIP-386.SYS').read_bytes()if atomic else (out.parent/'hardware-protection-live/installed/WINDOWS/SYSTEM32/DRIVERS/TCPIP.SYS').read_bytes();new=(out/('TCPIP-386-atomics.SYS'if atomic else 'TCPIP-386.SYS')).read_bytes()
report=json.loads((out/('tcpip-xadd-patch.json'if atomic else 'tcpip-bswap-patch.json')).read_text());assert report['semantic_tests']==(3600 if atomic else 8400)and hashlib.sha256(new).hexdigest()==report['sha256']
backup=vm/('disk-before-tcpip-atomics-patch.img'if atomic else 'disk-before-tcpip-patch.img');assert not backup.exists();shutil.copyfile(vm/'disk.img',backup)
with (vm/'disk.img').open('r+b')as f:
    m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);b=f.read(512)
    bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
    rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;f.seek((start+res)*bps);fat=f.read(spf*bps)
    def offsets(c):
        ret=[];seen=set()
        while 2<=c<65520:
            assert c not in seen;seen.add(c);ret.append((dsec+(c-2)*spc)*bps);c=struct.unpack_from('<H',fat,c*2)[0]
        return ret
    positions=[(rsec*bps,nr*32)]
    for name in ['WINDOWS','SYSTEM32','DRIVERS','TCPIP.SYS']:
        found=None
        for pos,length in positions:
            f.seek(pos);data=f.read(length)
            for at in range(0,len(data),32):
                e=data[at:at+32]
                if not e[0]:break
                if e[0]==229 or e[11]==15:continue
                n=e[:8].decode('cp437').strip();x=e[8:11].decode('cp437').strip()
                if n+('.'+x if x else '')==name:found=(e,pos+at);break
            if found:break
        assert found,name;e,entrypos=found;positions=[(p,bps*spc)for p in offsets(struct.unpack_from('<H',e,26)[0])]
    assert struct.unpack_from('<I',e,28)[0]==len(old)
    actual=b''
    for pos,length in positions:f.seek(pos);actual+=f.read(length)
    assert actual[:len(old)]==old and len(new)<=len(actual)
    patched=new+actual[len(new):];at=0
    for pos,length in positions:f.seek(pos);f.write(patched[at:at+length]);at+=length
    f.seek(entrypos+28);f.write(struct.pack('<I',len(new)));f.flush()
    readback=b''
    for pos,length in positions:f.seek(pos);readback+=f.read(length)
    f.seek(entrypos+28);assert struct.unpack('<I',f.read(4))[0]==len(new)and readback==patched
result={'path':'WINDOWS/SYSTEM32/DRIVERS/TCPIP.SYS','backup':str(backup),'verified_readback':True,'file_size':len(new),'fat_allocation_unchanged':True,'sha256':hashlib.sha256(new).hexdigest()}
(out/('disk-tcpip-atomics-patch.json'if atomic else 'disk-tcpip-patch.json')).write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
