"""Add only CPU Identifier to an existing FE CREG key on a stopped FAT16 VM.

First stage/verify the complete live registry tree. --write requires guest PID
to have exited, an exact disk backup, unchanged source registry and readback.
"""
from pathlib import Path
import struct,sys,json,ctypes,hashlib
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'winme-386-audit'))
from read_creg70 import parse
src=root/'98fe/registry-snapshot-before-label/WINDOWS/SYSTEM.DAT'
old=src.read_bytes();b=bytearray(old)
key=r'\Hardware\Description\System\CentralProcessor\0'
tree=parse(src);_,values,at,allocation=next(r for r in parse(src,True) if r[0]==key)
assert not any(vn=='Identifier' for vn,_,_ in values)
added=('Identifier',1,b'80386\0')
append=struct.pack('<IIHH',1,0xffff,10,6)+b'Identifier80386\0'
growth=len(append);assert growth==28
u=lambda p:struct.unpack_from('<I',old,p)[0]
h=lambda p:struct.unpack_from('<H',old,p)[0]
block=u(8)
while not block<=at<block+u(block+4):block+=u(block+4)
end=block+u(block+4);entries=[];p=block+32
while p<end:
    size=u(p);assert size>=20 and p+size<=end
    entries.append((p,size,h(p+4)));p+=size
assert p==end
free=[e for e in entries if e[2]==65535]
assert sum(e[1] for e in free)==u(block+8)
# This snapshot has a validated free-record linked list in RGDB+16 and +8.
assert u(block+16)==free[0][0]-block
for idx,(p,size,_) in enumerate(free):
    assert u(p+8)==(free[idx+1][0]-block if idx+1<len(free) else 0xffffffff)
freeat,freesize,_=next(e for e in free if e[0]>at and e[1]>=growth+20)
# Do not shrink an earlier small free record: choose the largest suitable one.
freeat,freesize,_=max((e for e in free if e[0]>at and e[1]>=growth+20),key=lambda e:e[1])
b[at+allocation+growth:freeat+growth]=old[at+allocation:freeat]
b[freeat+growth:freeat+growth+20]=old[freeat:freeat+20]
struct.pack_into('<I',b,freeat+growth,freesize-growth)
b[at+allocation:at+allocation+growth]=append
struct.pack_into('<I',b,at,allocation+growth)
struct.pack_into('<I',b,at+8,u(at+8)+growth)
struct.pack_into('<H',b,at+14,len(values)+1)
struct.pack_into('<I',b,block+8,u(block+8)-growth)
struct.pack_into('<I',b,block+16,u(block+16)+growth)
for p,size,_ in free:
    moved=p+growth if at+allocation<=p<=freeat else p
    nxt=u(p+8)
    if nxt!=0xffffffff and at+allocation<=block+nxt<=freeat:nxt+=growth
    struct.pack_into('<I',b,moved+8,nxt)
assert len(b)==len(old)
dest=root/'98fe/SYSTEM-with-80386.DAT';dest.write_bytes(b)
expected=[(k,([*vs,added] if k==key else vs)) for k,vs in tree]
assert parse(dest)==expected,'Unexpected registry changes'
# Validate free chain after rearrangement and free-space accounting.
free_after=[];p=block+32
while p<end:
    size=struct.unpack_from('<I',b,p)[0];assert size>=20 and p+size<=end
    if struct.unpack_from('<H',b,p+4)[0]==65535:free_after.append((p,size))
    p+=size
assert p==end and sum(size for _,size in free_after)==u(block+8)-growth
head=struct.unpack_from('<I',b,block+16)[0]
assert head==free_after[0][0]-block
for idx,(p,size) in enumerate(free_after):
    assert struct.unpack_from('<I',b,p+8)[0]==(free_after[idx+1][0]-block if idx+1<len(free_after) else 0xffffffff)
report={'key':key,'added_value':'Identifier','type':'REG_SZ','data':'80386','source_sha256':hashlib.sha256(old).hexdigest(),'patched_sha256':hashlib.sha256(b).hexdigest(),'live_keys_verified':len(tree),'all_other_live_keys_values_identical':True,'registry_file_size_unchanged':True,'record_growth_bytes':growth,'free_space_before':u(block+8),'free_space_after':u(block+8)-growth,'disk_write_applied':False}
if '--write' in sys.argv:
    pid=int(sys.argv[sys.argv.index('--write')+1])
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.OpenProcess.restype=ctypes.c_void_p
    k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)]
    k.CloseHandle.argtypes=[ctypes.c_void_p]
    proc=k.OpenProcess(0x1000,False,pid)
    if proc:
        code=ctypes.c_ulong();assert k.GetExitCodeProcess(proc,ctypes.byref(code));k.CloseHandle(proc)
        assert code.value!=259,'Stop FE guest before disk changes'
    else:assert ctypes.get_last_error()==87,'Cannot verify guest process exit'
    disk=root.parent/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7/disk.img'
    backup=root/'98fe/disk-before-manual-80386.img';assert backup.exists()
    with disk.open('rb') as left,backup.open('rb') as right:
        while True:
            chunk=left.read(1048576);assert chunk==right.read(1048576),'Backup differs from stopped disk'
            if not chunk:break
    with disk.open('r+b') as f:
        m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);boot=f.read(512)
        bps=struct.unpack_from('<H',boot,11)[0];spc=boot[13];res=struct.unpack_from('<H',boot,14)[0];nf=boot[16];nr=struct.unpack_from('<H',boot,17)[0];spf=struct.unpack_from('<H',boot,22)[0]
        rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps
        f.seek((start+res)*bps);fat=f.read(spf*bps)
        def offsets(c):
            ret=[]
            while 2<=c<65520:
                pos=(dsec+(c-2)*spc)*bps;assert pos not in ret;ret.append(pos);c=struct.unpack_from('<H',fat,c*2)[0]
            return ret
        positions=[(rsec*bps,nr*32)]
        for name in ['WINDOWS','SYSTEM.DAT']:
            found=None
            for pos,length in positions:
                f.seek(pos);raw=f.read(length)
                for off in range(0,len(raw),32):
                    e=raw[off:off+32]
                    if not e[0]:break
                    if e[0]==229 or e[11]==15:continue
                    nm=e[:8].decode('cp437').strip();ext=e[8:11].decode('cp437').strip()
                    if nm+('.'+ext if ext else '')==name:found=e;break
                if found:break
            assert found,name
            positions=[(p,bps*spc) for p in offsets(struct.unpack_from('<H',found,26)[0])]
        assert struct.unpack_from('<I',found,28)[0]==len(old)
        actual=b''
        for pos,length in positions:f.seek(pos);actual+=f.read(length)
        assert actual[:len(old)]==old,'Registry changed since snapshot'
        payload=bytes(b)+actual[len(b):];cursor=0
        for pos,length in positions:f.seek(pos);f.write(payload[cursor:cursor+length]);cursor+=length
        f.flush();readback=b''
        for pos,length in positions:f.seek(pos);readback+=f.read(length)
        assert readback==payload
    report.update(disk_write_applied=True,readback_verified=True,backup=str(backup),FAT_unchanged=True)
(root/'98fe/registry-label-implementation.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
