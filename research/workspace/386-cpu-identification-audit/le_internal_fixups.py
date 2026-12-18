"""Decode internal LE relocations without changing input files."""
import struct

def internal_fixups(b,le):
    u=lambda off:struct.unpack_from('<I',b,le+off)[0]
    pt=le+u(0x68);rt=le+u(0x6c);objects=[]
    for idx in range(u(0x44)):
        objects.append(struct.unpack_from('<6I',b,le+u(0x40)+idx*24))
    result=[]
    for page in range(u(0x14)):
        at=rt+struct.unpack_from('<I',b,pt+page*4)[0]
        end=rt+struct.unpack_from('<I',b,pt+(page+1)*4)[0]
        while at<end:
            source,flags=b[at:at+2];at+=2
            assert flags&3==0,('non-internal',hex(at),source,flags)
            if source&0x20:count=b[at];at+=1;offsets=None
            else:offsets=[struct.unpack_from('<h',b,at)[0]];at+=2
            ow=2 if flags&0x40 else 1
            obj=int.from_bytes(b[at:at+ow],'little');at+=ow
            target=None
            if source&15!=2:
                tw=4 if flags&0x10 else 2
                target=int.from_bytes(b[at:at+tw],'little');at+=tw
            if flags&4:at+=4 if flags&0x20 else 2
            if offsets is None:
                offsets=list(struct.unpack_from('<'+'h'*count,b,at));at+=count*2
            for off in offsets:
                for idx,data in enumerate(objects):
                    size,base,oflags,first,np,_=data
                    if first-1<=page<first-1+np:
                        result.append({'source_object':idx+1,'source_offset':(page-first+1)*4096+off,'target_object':obj,'target_offset':target,'source_type':source&15,'flags':flags})
                        break
        assert at==end,('page end',page,hex(at),hex(end))
    return objects,result

if __name__=='__main__':
    from pathlib import Path
    import json
    root=Path(__file__).resolve().parent
    b=(root.parent/'winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch/VMM32-original-W3.VXD').read_bytes()
    objects,fixups=internal_fixups(b,0xd400)
    target=next(r for r in fixups if r['source_object']==6 and r['source_offset']==0x10b5)
    print('SYSFLAGS target',target)
    refs=[r for r in fixups if r['target_object']==target['target_object'] and r['target_offset']==target['target_offset']]
    print(json.dumps(refs,indent=2))
    (root/'me/sysflags-fixups.json').write_text(json.dumps({'target':target,'references':refs},indent=2))
