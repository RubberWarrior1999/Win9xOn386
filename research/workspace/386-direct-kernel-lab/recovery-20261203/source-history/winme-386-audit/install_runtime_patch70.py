"""Update only VMM32.VXD in the stopped diagnostic disk, retaining a backup."""
from pathlib import Path
import ctypes,struct,hashlib,json,shutil,sys
root=Path(__file__).resolve().parent
vm=root/'vm70/Me - 386 - boot diagnosis'
out=root/'reports/install-386-v2/boot-failure/runtime-patch'
pid=int((vm/'pid.txt').read_text())
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.restype=ctypes.c_void_p
h=k.OpenProcess(0x1000,False,pid)
if h:
    code=ctypes.c_ulong()
    k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)]
    k.CloseHandle.argtypes=[ctypes.c_void_p]
    assert k.GetExitCodeProcess(h,ctypes.byref(code))
    k.CloseHandle(h)
    assert code.value!=259,'Stop the diagnostic emulator before writing its disk'
ntkern=len(sys.argv)>1 and sys.argv[1] in ['ntkern','inline']
inline=len(sys.argv)>1 and sys.argv[1]=='inline'
disk=vm/'disk.img';backup=vm/('disk-before-inline-patch.img' if inline else 'disk-before-ntkern-patch.img' if ntkern else 'disk-before-runtime-patch.img')
if backup.exists():
    assert hashlib.file_digest(backup.open('rb'),'sha256').digest()==hashlib.file_digest(disk.open('rb'),'sha256').digest()
else:shutil.copy2(disk,backup)
trace=root/'reports/install-386-v2/boot-failure/86box70'
trace_backup=trace.parent/('86box70-after-ntkern-helpers' if inline else '86box70-after-vmm-patch' if ntkern else '86box70-unpatched-cmpxchg')
if not trace_backup.exists():shutil.copytree(trace,trace_backup)
new=(out/('VMM32-386-inline.VXD' if inline else 'VMM32-386-atomics.VXD' if ntkern else 'VMM32-386.VXD')).read_bytes()
with disk.open('r+b') as f:
    m=f.read(512);start=struct.unpack_from('<I',m,454)[0]
    f.seek(start*512);b=f.read(512)
    bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
    rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps
    f.seek((start+res)*bps);fat=bytearray(f.read(spf*bps))
    def clusters(c):
        ret=[]
        while 2<=c<65520:
            assert c not in ret;ret.append(c);c=struct.unpack_from('<H',fat,c*2)[0]
        return ret
    def offsets(c):return [(dsec+(n-2)*spc)*bps for n in clusters(c)]
    def find(name,positions):
        for pos,length in positions:
            f.seek(pos);data=f.read(length)
            for at in range(0,len(data),32):
                e=data[at:at+32]
                if not e[0]:return None
                if e[0]==229 or e[11]==15:continue
                n=e[:8].decode('cp437').strip();x=e[8:11].decode('cp437').strip()
                if n+('.'+x if x else '')==name:return pos+at,e
        return None
    positions=[(rsec*bps,nr*32)]
    for name in ['WINDOWS','SYSTEM','VMM32.VXD']:
        found=find(name,positions);assert found,name
        entrypos,e=found;c=struct.unpack_from('<H',e,26)[0]
        positions=[(p,bps*spc) for p in offsets(c)]
    assert not e[11]&16
    size=struct.unpack_from('<I',e,28)[0];old=b''
    for pos,length in positions:f.seek(pos);old+=f.read(length)
    old=old[:size]
    expected=out/'VMM32-386-atomics.VXD' if inline else out/'VMM32-386.VXD' if ntkern else out.parent/'installed/WINDOWS/SYSTEM/VMM32.VXD'
    assert old==expected.read_bytes()
    original_clusters=clusters(c)
    extra=max(0,(len(new)+bps*spc-1)//(bps*spc)-len(original_clusters))
    if extra:
        total=struct.unpack_from('<H',b,19)[0] or struct.unpack_from('<I',b,32)[0]
        count=(start+total-dsec)//spc
        free=[n for n in range(2,count+2) if struct.unpack_from('<H',fat,n*2)[0]==0][:extra]
        assert len(free)==extra
        linked=original_clusters+free
        for i,n in enumerate(linked):struct.pack_into('<H',fat,n*2,linked[i+1] if i+1<len(linked) else 65535)
        for copy in range(nf):f.seek((start+res+copy*spf)*bps);f.write(fat)
        positions=[(p,bps*spc) for p in offsets(c)]
    padded=new+bytes(sum(length for _,length in positions)-len(new));at=0
    for pos,length in positions:f.seek(pos);f.write(padded[at:at+length]);at+=length
    f.seek(entrypos+28);f.write(struct.pack('<I',len(new)))
    f.flush()
    actual=b''
    for pos,length in positions:f.seek(pos);actual+=f.read(length)
    assert actual[:len(new)]==new
report={'disk':str(disk),'backup':str(backup),'path':'WINDOWS/SYSTEM/VMM32.VXD','old_size':len(old),'new_size':len(new),'extra_clusters':extra,'old_sha256':hashlib.sha256(old).hexdigest(),'new_sha256':hashlib.sha256(new).hexdigest(),'same_cpu':'Am386DX 40 MHz','verified_readback':True}
(out/('disk-inline-patch.json' if inline else 'disk-ntkern-patch.json' if ntkern else 'disk-patch.json')).write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
