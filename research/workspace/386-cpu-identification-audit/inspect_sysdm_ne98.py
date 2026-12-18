"""Read-only NE code, imports and strings in Windows 98 FE SYSDM.CPL."""
from pathlib import Path
import sys,struct,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'xp486-cpuid/tools/python'))
import capstone
b=(root/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL').read_bytes()
u=lambda p:struct.unpack_from('<H',b,p)[0]
n=struct.unpack_from('<I',b,60)[0]
assert b[n:n+2]==b'NE'
shift=u(n+0x32);impt=n+u(n+0x2a)
def pascal(p):return b[p+1:p+1+b[p]].decode('cp1252')
modules=[pascal(impt+u(n+u(n+0x28)+idx*2)) for idx in range(u(n+0x1e))]
lines=['NE modules '+str(modules)];segs=[];relocs=[]
for idx in range(u(n+0x1c)):
    off,size,flags,minimum=struct.unpack_from('<4H',b,n+u(n+0x22)+idx*8)
    seg={'index':idx+1,'file_offset':off<<shift,'size':size or 65536,'flags':flags,'minimum':minimum}
    segs.append(seg)
    if flags&0x100:
        at=seg['file_offset']+seg['size'];count=u(at);at+=2
        for _ in range(count):
            st,fl,src,t1,t2=struct.unpack_from('<BBHHH',b,at);at+=8
            name=(modules[t1-1]+('!#'+str(t2) if fl&3==1 else '!'+pascal(impt+t2))) if fl&3 in [1,2] else f'internal {t1}:{t2:04x}'
            offsets=[src]
            if not fl&4:
                while offsets[-1]!=65535 and len(offsets)<=seg['size']//2:
                    loc=offsets[-1]
                    if loc+2>seg['size']:break
                    nxt=u(seg['file_offset']+loc)
                    if nxt==65535:break
                    if nxt in offsets:raise ValueError('cyclic relocation')
                    offsets.append(nxt)
            relocs.append({'segment':idx+1,'source_type':st,'flags':fl,'offsets':offsets,'target1':t1,'target2':t2,'name':name})
    lines.append('SEGMENT '+str(seg))
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16);md.skipdata=True
for seg in segs:
    if seg['flags']&1:continue
    ins=list(md.disasm(b[seg['file_offset']:seg['file_offset']+seg['size']],0))
    relevant=[r for r in relocs if r['segment']==seg['index'] and (r['name']=='KERNEL!#132' or any(x.lower() in r['name'].lower() for x in ['systeminfo','getwinflags']))]
    lines.append('\nCPU IMPORTS SEGMENT '+str(seg['index'])+' '+str(relevant))
    for r in relevant:
        for off in r['offsets']:
            idx=next((j for j,i in enumerate(ins) if i.address<=off<i.address+i.size),None)
            if idx is None:continue
            lines.append('\nREFERENCE '+r['name']+' '+hex(off))
            for q in ins[max(0,idx-20):idx+65]:lines.append(f'{q.address:04x} {q.bytes.hex():16} {q.mnemonic} {q.op_str}')
strings=[];rt=n+u(n+0x24);rshift=u(rt);at=rt+2
while u(at):
    typ=u(at);count=u(at+2);at+=8
    for _ in range(count):
        off,size,flags,rid,handle,usage=struct.unpack_from('<6H',b,at);at+=12
        if typ==0x8006:
            raw=b[off<<rshift:(off+size)<<rshift];p=0
            for idx in range(16):
                length=raw[p];p+=1;text=raw[p:p+length].decode('cp1252');p+=length
                if text:strings.append({'id':((rid&0x7fff)-1)*16+idx,'text':text})
for s in strings:
    if any(x in s['text'].lower() for x in ['386','486','pentium','processor','intel','amd','computer']):lines.append('RESOURCE '+str(s))
(root/'98fe/sysdm-ne-metadata.json').write_text(json.dumps({'modules':modules,'segments':segs,'relocations':relocs},indent=2))
(root/'98fe/sysdm-references.txt').write_text('\n'.join(lines),encoding='utf-8')
(root/'98fe/sysdm-strings.json').write_text(json.dumps(strings,indent=2),encoding='utf-8')
print('\n'.join(lines))
