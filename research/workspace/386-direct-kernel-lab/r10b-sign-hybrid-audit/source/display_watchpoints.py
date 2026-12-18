from lab import *
import struct,importlib.util
spec=importlib.util.spec_from_file_location('reference_profile_reader',BASE/'source/windows_profile.py');v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
def exports(path):
    b=path.read_bytes();h=struct.unpack_from('<I',b,60)[0];at=h+struct.unpack_from('<H',b,h+4)[0];end=at+struct.unpack_from('<H',b,h+6)[0];ordinal=1;entries={}
    while at+2<=end:
        n,t=b[at:at+2];at+=2
        if not n:break
        for j in range(n):
            if t==0:pass
            elif t==255:
                flags,int3f,seg,off=struct.unpack_from('<BHBH',b,at);at+=6;entries[ordinal]=(seg,off)
            elif t==254:at+=3
            else:flags,off=struct.unpack_from('<BH',b,at);at+=3;entries[ordinal]=(t,off)
            ordinal+=1
    return entries

def targets(dib_path=None):
    out=[]
    cirrus=P/'full-audit/stock/98fe/DRIVER16/cirrus.drv'
    for ordinal,(seg,off) in list(exports(cirrus).items())[:10]:
        out.append({'module':'cirrus.drv','path':str(cirrus),'segment':seg,'offset':off,'export_ordinal':ordinal})
    dib=Path(dib_path) if dib_path else Path(json.loads((P/'r3/patches.json').read_text())['98fe']['dibeng.dll']['path'])
    for seg,off in [(1,0x9c3),(3,0x2194),(3,0x21a7)]:out.append({'module':'dibeng.dll','path':str(dib),'segment':seg,'offset':off})
    vga=O/'installed-modules/98fe/vga-runtime.drv'
    for ordinal in [1,3,5]:
        seg,off=exports(vga)[ordinal]
        out.append({'module':'vga.drv','path':str(vga),'segment':seg,'offset':off,'export_ordinal':ordinal})
    for idx,t in enumerate(out):
        buf,fix=v.ne_segment(t['path'],t['segment']);at=t['offset'];mask=sum(255<<(8*j) for j in range(4) if at+j not in fix);prefix=int.from_bytes(buf[at:at+4],'little')&mask
        prolog=buf[at:at+3] in [bytes.fromhex('8cd890'),bytes.fromhex('1e5890')] and 'export_ordinal' in t
        if prolog:mask&=0xff000000;prefix&=mask
        t.update(id=idx,prefix=prefix,mask=mask,sha256=sha(t['path']),loader_prolog=prolog)
    return out

def qualify(client,stats,watch=None):
    from vm_support import memory
    out=[]
    for t in watch if watch is not None else targets():
        buf,fix=v.ne_segment(t['path'],t['segment']);at=t['offset'];matches=[]
        for bucket in stats['buckets']:
            if bucket['id']!=t['id']:continue
            try:
                actual=memory(client,bucket['cs_base']+at,96);wanted=buf[at:at+96];generated=set();prologs_ok=True
                for seg,entry in exports(Path(t['path'])).values():
                    if seg!=t['segment'] or entry<at or entry+3>at+len(actual):continue
                    if buf[entry:entry+3] not in [bytes.fromhex('8cd890'),bytes.fromhex('1e5890')]:continue
                    delta=entry-at
                    if actual[delta:delta+3]!=buf[entry:entry+3] and actual[delta]!=0xb8:prologs_ok=False
                    generated.update(range(delta,delta+3))
                checked=[i for i in range(min(len(actual),len(wanted))) if at+i not in fix and i not in generated]
                equal=prologs_ok and len(checked)>=32 and all(actual[i]==wanted[i] for i in checked)
            except Exception:equal=False;checked=[]
            matches.append({**bucket,'fingerprint_equal':equal,'nonfixup_bytes_checked':len(checked),'NE_export_prolog_normalization':'Only documented-style source MOV AX,DS/NOP or PUSH DS/POP AX/NOP export prologs may become MOV AX,imm16; all other code and explicit fixups checked.'})
        out.append({**t,'buckets':matches,'qualified_entries':sum(b['retired_entries'] for b in matches if b['fingerprint_equal']),'qualification':'Live >=32 non-fixup code bytes after run. No matching bucket does not prove module absence.'})
    return out
if __name__=='__main__':save('display-watchpoints.json',targets());print([(t['module'],t['segment'],hex(t['offset'])) for t in targets()])
