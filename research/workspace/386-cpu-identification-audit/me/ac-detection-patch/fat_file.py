from pathlib import Path
import struct

DISK=Path(__file__).resolve().parents[3]/'winme-386-audit/vm70/Me - 386 - boot diagnosis/disk.img'
def locate(f, names=('WINDOWS','SYSTEM','VMM32.VXD')):
    f.seek(0);m=f.read(512);start=struct.unpack_from('<I',m,454)[0]
    f.seek(start*512);b=f.read(512)
    bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0]
    nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
    rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;unit=bps*spc
    f.seek((start+res)*bps);fat=f.read(spf*bps)
    for n in range(1,nf):
        f.seek((start+res+n*spf)*bps);assert f.read(spf*bps)==fat
    def chain(c):
        result=[]
        while 2<=c<0xfff0:
            assert c not in result;result.append(c);c=struct.unpack_from('<H',fat,c*2)[0]
        assert c>=0xfff8
        return result
    def positions(c):return [((dsec+(v-2)*spc)*bps,unit) for v in chain(c)]
    pos=[(rsec*bps,nr*32)]
    for name in names:
        found=None
        for off,size in pos:
            f.seek(off);data=f.read(size)
            for at in range(0,len(data),32):
                e=data[at:at+32]
                if not e[0]:break
                if e[0]==229 or e[11]==15:continue
                n=e[:8].decode('cp437').strip();ext=e[8:11].decode('cp437').strip()
                if n+('.'+ext if ext else '')==name:found=e;break
            if found:break
        assert found,name
        pos=positions(struct.unpack_from('<H',found,26)[0])
    size=struct.unpack_from('<I',found,28)[0];data=b''
    for off,n in pos:f.seek(off);data+=f.read(n)
    return data[:size],pos,data

if __name__=='__main__':
    import sys,re,json
    sys.path.insert(0,str(DISK.parents[3]/'xp486-cpuid/tools/python'))
    import capstone
    with DISK.open('rb') as f:data,_,_=locate(f)
    out=Path(__file__).resolve().parent
    (out/'VMM32-before.VXD').write_bytes(data)
    header={k:hex(struct.unpack_from('<H',data,o)[0]) for k,o in [('last_page',2),('pages',4),('relocs',6),('header_paras',8),('min_alloc',10),('max_alloc',12),('ss',14),('sp',16),('ip',20),('cs',22),('reloc_offset',24)]}
    header['new_header']=hex(struct.unpack_from('<I',data,0x3c)[0]);print(header)
    dos_end=(int(header['pages'],16)-1)*512+(int(header['last_page'],16) or 512)
    print('length',hex(len(data)),'dos_end',hex(dos_end))
    print('zero runs',[(hex(m.start()),hex(m.end())) for m in re.finditer(b'\0{48,}',data[:0xd000])])
    cs=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16)
    for lo,hi in [(0x1000,0x10b0),(dos_end-160,dos_end)]:
        for i in cs.disasm(data[lo:hi],lo):print(hex(i.address),i.bytes.hex(),i.mnemonic,i.op_str)
