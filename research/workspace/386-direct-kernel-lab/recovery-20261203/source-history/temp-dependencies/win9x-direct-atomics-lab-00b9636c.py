"""Auditable, isolated experiments; never modify release v2 inputs or guest disks."""
from pathlib import Path
import argparse, collections, hashlib, json, random, struct, sys

R = Path(r'C:\Users\user\Downloads')
V = R / '386-cpuid-dispatch-v2'
sys.path[:0] = [str(R/'xp486-cpuid/tools/python'), str(R/'nt4-386-audit/tools/python')]
import capstone, pefile
from keystone import Ks, KS_ARCH_X86, KS_MODE_32
from unicorn import Uc, UC_ARCH_X86, UC_MODE_32, UC_HOOK_CODE
from unicorn.x86_const import *

MD = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
MD.detail = True
KS = Ks(KS_ARCH_X86, KS_MODE_32)
REG = [UC_X86_REG_EAX, UC_X86_REG_ECX, UC_X86_REG_EDX, UC_X86_REG_EBX,
       UC_X86_REG_ESI, UC_X86_REG_EDI, UC_X86_REG_EBP, UC_X86_REG_ESP]
RP = R/'winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch'
TCP_SOURCE = R/'winme-386-audit/reports/install-386-v2/boot-failure/hardware-protection-live/installed/WINDOWS/SYSTEM32/DRIVERS/TCPIP.SYS'
sha = lambda b: hashlib.sha256(b).hexdigest()
asm = lambda s, at=0: bytes(KS.asm(s, addr=at)[0])
jump = lambda at, to: b'\xe9' + struct.pack('<i', to-at-5)


def dis(data, at, count=10):
    return [{'address':hex(i.address), 'instruction':i.mnemonic+' '+i.op_str,
             'bytes':bytes(i.bytes).hex()} for i in list(MD.disasm(data, at))[:count]]


def eax_liveness(p, start):
    """Conservative all-successor search until read/full kill. Calls stay unknown.

    Partial-register reads include AH/AL/AX. Partial writes never kill EAX.
    For this experiment only MOV/POP and same-register XOR/SUB full kills
    are recognized; RET is live-out. Cycles or undecodable paths are unknown.
    """
    aliases = {'eax', 'ax', 'al', 'ah'}
    def visit(at, ancestors, budget):
        if at in ancestors or budget == 0:
            return {'status':'unknown', 'at':hex(at), 'reason':'cycle or budget'}
        try: i = next(MD.disasm(p.get_data(at, 15), at))
        except (StopIteration, pefile.PEFormatError):
            return {'status':'unknown', 'at':hex(at), 'reason':'cannot decode'}
        text = i.mnemonic+' '+i.op_str
        rr, ww = i.regs_access()
        reads = {i.reg_name(x) for x in rr}
        fullkill = False
        if i.operands and i.operands[0].type == capstone.x86.X86_OP_REG:
            dst = i.reg_name(i.operands[0].reg)
            fullkill = dst == 'eax' and i.mnemonic in ['mov', 'pop'] and not reads & aliases
            if i.mnemonic in ['xor','sub'] and len(i.operands) == 2:
                fullkill = dst == 'eax' and i.operands[1].type == capstone.x86.X86_OP_REG and i.operands[1].reg == i.operands[0].reg
        if fullkill:
            return {'status':'dead', 'at':hex(at), 'reason':'full EAX overwrite', 'instruction':text}
        if reads & aliases:
            return {'status':'used', 'at':hex(at), 'reason':'read '+','.join(sorted(reads & aliases)), 'instruction':text}
        if i.group(capstone.CS_GRP_CALL):
            return {'status':'unknown', 'at':hex(at), 'reason':'callee ABI/body not proved', 'instruction':text}
        if i.group(capstone.CS_GRP_RET):
            return {'status':'used', 'at':hex(at), 'reason':'EAX is live-out at return', 'instruction':text}
        successors = [at+i.size]
        if i.group(capstone.CS_GRP_JUMP):
            if not i.operands or i.operands[0].type != capstone.x86.X86_OP_IMM:
                return {'status':'unknown', 'at':hex(at), 'reason':'indirect branch', 'instruction':text}
            successors = [i.operands[0].imm] + ([] if i.mnemonic == 'jmp' else successors)
        children = [visit(n, ancestors | {at}, budget-1) for n in successors]
        status = 'used' if any(c['status']=='used' for c in children) else 'dead' if all(c['status']=='dead' for c in children) else 'unknown'
        return children[0] if len(children)==1 else {'status':status,'at':hex(at),'successors':children}
    return visit(start, set(), 128)


def tcp_audit():
    raw = TCP_SOURCE.read_bytes(); p = pefile.PE(data=raw)
    record = next(x for x in json.loads((V/'PE-build.json').read_text()) if x['file']=='TCPIP.SYS')
    assert sha(raw) == record['original_sha256']
    sites = []
    for patch in json.loads((RP/'tcpip-xadd-patch.json').read_text())['patches']:
        at = int(patch['rva'],0)
        assert p.get_data(at,4) == bytes.fromhex('f00fc101')
        sites.append({'rva':hex(at), 'operation':'lock xadd dword ptr [ecx],eax',
                      'following':dis(p.get_data(at+4,48),at+4,9),
                      'old_EAX_liveness':eax_liveness(p,at+4)})
    counts = collections.Counter(x['old_EAX_liveness']['status'] for x in sites)
    assert dict(counts)=={'used':7,'dead':1,'unknown':1}, counts
    assert next(x for x in sites if x['old_EAX_liveness']['status']=='dead')['rva']=='0xf787'
    return {'source':str(TCP_SOURCE),'sha256':sha(raw),'scope':'Nine previously patched, verified LOCK XADD sites, not an exhaustive whole-OS proof.',
            'classification':dict(counts),'sites':sites,
            'call_dependent_site':{'rva':'0x2a660','callee':'ntoskrnl.exe!ExfInterlockedAddUlong',
                                   'decision':'unchanged; call requires additional ABI/body proof'}}


class LEObject:
    def __init__(self, raw, le, idx):
        self.raw = raw; self.le = le
        self.u = lambda at:struct.unpack_from('<I',raw,le+at)[0]
        self.record = le+self.u(0x40)+24*idx
        self.size,self.base,self.flags,self.page,self.npages,_=struct.unpack_from('<6I',raw,self.record)
        self.pagesize=self.u(0x28)
    def offset(self, at):
        assert 0 <= at < self.npages*self.pagesize
        slot=self.le+self.u(0x48)+4*(self.page-1+at//self.pagesize)
        pn=int.from_bytes(self.raw[slot:slot+3],'big')
        assert pn and self.raw[slot+3]==0,('unbacked page',hex(at))
        return self.u(0x80)+(pn-1)*self.pagesize+at%self.pagesize
    def read(self, at, size):
        return bytes(self.raw[self.offset(at+k)] for k in range(size))
    def write(self, target, at, blob):
        for k,v in enumerate(blob):target[self.offset(at+k)]=v


def modules(raw):
    w=struct.unpack_from('<I',raw,60)[0]
    if raw[w:w+2]==b'LE':return [('NTKERN',w)]
    assert raw[w:w+2]==b'W3'
    out=[]
    for i in range(struct.unpack_from('<H',raw,w+4)[0]):
        at=w+16+i*16;name=raw[at:at+8].strip().decode()
        if name in ['VMM','NTKERN']:out.append((name,struct.unpack_from('<I',raw,at+8)[0]))
    return out


def kernel_audit():
    specs=[('98fe',R/'386-cpu-identification-audit/98fe/VMM32-analysis-copy.VXD'),
           ('98se',R/'win98se-386-audit/cpu-detection/original/vmm32.vxd'),
           ('98se',R/'win98se-386-audit/reports/se-runtime-complete-audit/native-source/ntkern.vxd'),
           ('me',RP/'VMM32-original-W3.VXD')]
    rows=[];scan=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);scan.skipdata=True
    for system,path in specs:
        raw=path.read_bytes()
        for name,le in modules(raw):
            assert raw[le:le+2]==b'LE'
            nc=struct.unpack_from('<I',raw,le+0x44)[0];sites=[];skipped=[]
            for idx in range(nc):
                obj=LEObject(raw,le,idx)
                if not obj.flags&4 or not obj.flags&0x2000:continue
                try:buf=obj.read(0,min(obj.size,obj.npages*obj.pagesize))
                except AssertionError:skipped.append(idx+1);continue
                ins=list(scan.disasm(buf,0))
                for k,i in enumerate(ins):
                    if not any(n in i.mnemonic for n in ['xadd','cmpxchg','bswap']):continue
                    sites.append({'object':idx+1,'offset':hex(i.address),'instruction':i.mnemonic+' '+i.op_str,
                                  'bytes':bytes(i.bytes).hex(),'boundary_verified':False,
                                  'context':[{'offset':hex(x.address),'instruction':x.mnemonic+' '+x.op_str,'bytes':bytes(x.bytes).hex()}for x in ins[max(0,k-3):k+5]]})
            rows.append({'system':system,'source':str(path),'sha256':sha(raw),'component':name,
                         'counts':dict(collections.Counter(s['instruction'].split()[1] if s['instruction'].startswith('lock ') else s['instruction'].split()[0] for s in sites)),
                         'scope':'Linear disassembly candidates in file-backed executable USE32 objects. Data/unaligned decode can give false positives; execution/reachability is not proved.',
                         'skipped_unbacked_objects':skipped,'sites':sites})
    return rows


def engine(code, at, stop):
    u=Uc(UC_ARCH_X86,UC_MODE_32)
    u.mem_map(0x10000,0x180000);u.mem_write(at,code)
    u.mem_map(0x200000,0x10000)
    return u


def execute(u, at, stop, old, operand, acc, flags, align=0):
    initial=[acc,0x200000+align,operand,0x12345678,0x31415926,0x87654321,0x202000,0x208000]
    for r,v in zip(REG,initial):u.reg_write(r,v)
    u.reg_write(UC_X86_REG_EFLAGS,flags)
    u.mem_write(0x200000,b'\xa5'*32)
    u.mem_write(0x200000+align,struct.pack('<I',old))
    u.mem_write(0x208000,struct.pack('<4I',stop,acc,0x11223344,0x55667788))
    u.emu_start(at,stop,count=150)
    assert u.reg_read(UC_X86_REG_EIP)==stop,hex(u.reg_read(UC_X86_REG_EIP))
    return ([u.reg_read(r)for r in REG],u.reg_read(UC_X86_REG_EFLAGS),bytes(u.mem_read(0x200000,32)),bytes(u.mem_read(0x208004,12)))


def semantic_tests():
    rng=random.Random(38620261202)
    edges=[0,1,0xf,0x10,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]
    cases=[(a,b)for a in edges for b in edges]+[(rng.getrandbits(32),rng.getrandbits(32))for _ in range(800)]
    flags=[0x2,0x202,0xcd7,0xed7] # both IF values, DF, arithmetic status variations, no TF/VM
    source=bytes.fromhex('f00fc101b8f72b0000')
    replacement=bytes.fromhex('f00101b8f72b0000')
    at=0x100000;stop=0x110000
    a=engine(source+jump(at+len(source),stop),at,stop)
    b=engine(replacement+jump(at+len(replacement),stop),at,stop)
    n=0
    for old,addend in cases:
        for f in flags:
            align=n%4
            x=execute(a,at,stop,old,0x76543210,addend,f,align)
            y=execute(b,at,stop,old,0x76543210,addend,f,align)
            assert x==y,('LOCK ADD dead return',old,addend,f,x,y)
            n+=1
    restore='pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd;ret'
    helper={
        'increment':('b801000000f00fc10140c3','pushfd;cli;push edx;mov eax,[ecx];add eax,1;lock inc dword ptr [ecx];'+restore),
        'decrement':('b8fffffffff00fc10148c3','pushfd;cli;push edx;mov eax,[ecx];add eax,-1;lock dec dword ptr [ecx];'+restore),
        'exchange_add':('8bc2f00fc101c3','pushfd;cli;push edx;mov eax,[ecx];lock add dword ptr [ecx],edx;'+restore)}
    reports=[];blobs={}
    for name,(native,body)in helper.items():
        code=asm(body);blobs[name]=code
        assert all(not any(bad in i.mnemonic for bad in ['xadd','cmpxchg','bswap','sti'])for i in MD.disasm(code,at))
        a=engine(bytes.fromhex(native),at,stop);b=engine(code,at,stop);count=0
        for old,delta in cases:
            for f in flags:
                x=execute(a,at,stop,old,delta,0x98765432,f)
                y=execute(b,at,stop,old,delta,0x98765432,f)
                assert x==y,(name,hex(old),hex(delta),hex(f),x,y)
                count+=1
        reports.append({'name':name,'native_hex':native,'replacement_hex':code.hex(),'comparisons':count,
                        'scope':'Unicorn instruction semantics, all GPRs, EFLAGS including incoming IF and memory. CLI helpers assume a single CPU and normal maskable interrupts.'})
    # Explicitly show why ADD -1 alone cannot replace XADD -1 followed by DEC.
    a=engine(bytes.fromhex(helper['decrement'][0]),at,stop)
    naive=asm('lock add dword ptr [ecx],-1;mov eax,[ecx];ret')
    b=engine(naive,at,stop)
    x=execute(a,at,stop,1,5,0,0x202);y=execute(b,at,stop,1,5,0,0x202)
    assert x[1]!=y[1] and (x[1]^y[1])&0x10
    return {'tcpip_dead_return_comparisons':n,'helpers':reports,'total_comparisons':n+sum(x['comparisons']for x in reports),
            'decrement_naive_ADD_minus_one_counterexample':{'memory_before':1,'native_EFLAGS':hex(x[1]),'naive_EFLAGS':hex(y[1]),'difference':'AF differs; do not blindly replace DEC semantics with ADD -1'},
            'limitations':'No full Windows/86Box boot, SMP/NMI/DMA test, timing benchmark, page-fault or exception-unwind proof.'},blobs


def patch_tcp(output):
    source=V/'me/TCPIP.SYS';raw=source.read_bytes();p=pefile.PE(data=raw)
    rec=next(x for x in json.loads((V/'PE-build.json').read_text())if x['file']=='TCPIP.SYS')
    assert sha(raw)==rec['output_sha256']
    site=next(x for x in rec['sites']if x['entry_rva']==0xf787)
    old=next(x for x in json.loads((RP/'tcpip-xadd-patch.json').read_text())['patches']if x['rva']=='0xf787')
    at=site['fallback_rva'];length=len(bytes.fromhex(old['stub_bytes']))
    assert at==int(old['stub_rva'],0)
    off=p.get_offset_from_rva(at);assert raw[off:off+length]==bytes.fromhex(old['stub_bytes'])
    code=asm('lock add dword ptr [ecx],eax;mov eax,0x2bf7',at)
    code+=jump(at+len(code),site['resume_rva'])
    assert len(code)<=length
    b=bytearray(raw);b[off:off+length]=code.ljust(length,b'\x90')
    checksum=p.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum')
    q=pefile.PE(data=bytes(b));struct.pack_into('<I',b,checksum,q.generate_checksum())
    q=pefile.PE(data=bytes(b));assert q.verify_checksum()
    allowed=set(range(off,off+length))|set(range(checksum,checksum+4))
    assert all(k in allowed for k,(x,y)in enumerate(zip(raw,b))if x!=y)
    assert len(b)==len(raw)
    for s in rec['sites']:
        for key in ['guard','native']:
            assert q.get_data(s[key+'_rva'],len(bytes.fromhex(s[key+'_hex'])))==bytes.fromhex(s[key+'_hex'])
    assert [(e.type,e.rva)for block in p.DIRECTORY_ENTRY_BASERELOC for e in block.entries]==[(e.type,e.rva)for block in q.DIRECTORY_ENTRY_BASERELOC for e in block.entries]
    dest=output/'me/TCPIP.SYS';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
    return {'input':str(source),'output':str(dest),'input_sha256':sha(raw),'sha256':sha(b),'site_rva':'0xf787',
            'fallback_rva':hex(at),'old_fallback_bytes':length,'new_fallback_bytes':len(code),'new_fallback_hex':code.hex(),
            'changed_byte_count':sum(x!=y for x,y in zip(raw,b)),
            'all_CPU_guards_native_paths_relocations_and_other_fallbacks_unchanged':True,'checksum_valid':True}


def patch_ntkern(output,blobs):
    source=V/'media-me/NTKERN.VXD';raw=source.read_bytes();le=struct.unpack_from('<I',raw,60)[0];assert raw[le:le+2]==b'LE'
    expected=next(x for x in json.loads((V/'media-VMM-build.json').read_text())if x['file']=='NTKERN.VXD')
    assert sha(raw)==expected['sha256']
    obj=LEObject(raw,le,0);cursor=(obj.size+15)&~15;b=bytearray(raw);rows=[];allowed=set(range(obj.record,obj.record+4))
    patches=json.loads((RP/'ntkern-atomics-patch.json').read_text())['patches']
    gates=json.loads((V/'VMM-build.json').read_text())[0]['sites']
    for name,code in blobs.items():
        old=next(x for x in patches if x['name']==name);at=int(old['stub_offset'],0)
        assert obj.read(at,len(bytes.fromhex(old['stub_bytes'])))==bytes.fromhex(old['stub_bytes'])
        assert any(s['component']=='NTKERN' and s['fallback_rva']==at for s in gates)
        assert cursor+len(code)<=obj.npages*obj.pagesize
        assert obj.read(cursor,len(code))==bytes(len(code))
        branch=jump(at,cursor);obj.write(b,at,branch);obj.write(b,cursor,code)
        allowed.update(obj.offset(at+k)for k in range(len(branch)))
        allowed.update(obj.offset(cursor+k)for k in range(len(code)))
        rows.append({'name':name,'fallback_entry':hex(at),'new_stub':hex(cursor),'replacement_hex':code.hex(),'redirect_hex':branch.hex()})
        cursor=(cursor+len(code)+3)&~3
    struct.pack_into('<I',b,obj.record,cursor)
    assert len(b)==len(raw)
    assert all(k in allowed for k,(x,y)in enumerate(zip(raw,b))if x!=y)
    newobj=LEObject(bytes(b),le,0)
    for s in gates:
        if s['component']!='NTKERN':continue
        for key in ['guard','native']:
            code=bytes.fromhex(s[key+'_hex']);assert newobj.read(s[key+'_rva'],len(code))==code
    dest=output/'me/NTKERN.VXD';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
    return {'input':str(source),'output':str(dest),'input_sha256':sha(raw),'sha256':sha(b),'patches':rows,
            'object_size_before':obj.size,'object_size_after':cursor,'capacity':obj.npages*obj.pagesize,
            'changed_byte_count':sum(x!=y for x,y in zip(raw,b)),
            'all_CPU_guards_native_paths_other_objects_fixups_and_page_tables_unchanged':True}


def artifact_execution(tcp,nt):
    # Execute bytes re-read from the written files through real entry+guard.
    trec=next(x for x in json.loads((V/'PE-build.json').read_text())if x['file']=='TCPIP.SYS')
    ts=next(x for x in trec['sites']if x['entry_rva']==0xf787)
    tp=pefile.PE(tcp['output']);tb=tp.get_memory_mapped_image();tr=TCP_SOURCE.read_bytes();orig=pefile.PE(data=tr)
    nb=Path(nt['output']).read_bytes();le=struct.unpack_from('<I',nb,60)[0];no=LEObject(nb,le,0)
    stock=(RP/'VMM32-original-W3.VXD').read_bytes();nl=next(a for n,a in modules(stock)if n=='NTKERN');oldobj=LEObject(stock,nl,0)
    vg=json.loads((V/'VMM-build.json').read_text())[0]['sites'];specs=[]
    specs.append(('TCPIP dead old return',tb,orig.get_data(0xf787,9),ts,0x10000+0xf790,0x10000))
    oldpatch=json.loads((RP/'ntkern-atomics-patch.json').read_text())['patches']
    for patch in nt['patches']:
        entry=int(next(x for x in oldpatch if x['name']==patch['name'])['object_offset'],0)
        s=next(x for x in vg if x['component']=='NTKERN'and x['entry_rva']==entry)
        original_hex=next(x for x in TESTS['helpers']if x['name']==patch['name'])['native_hex']
        assert oldobj.read(entry,len(bytes.fromhex(original_hex)))==bytes.fromhex(original_hex)
        specs.append((patch['name'],no.read(0,no.size),bytes.fromhex(original_hex),s,0x110000,0x100000))
    models=[('386',False,False,0),('486 without CPUID',False,True,0),('486 with CPUID',True,True,0x400),('Pentium',True,True,0x500)]
    count=0;routes=collections.Counter()
    for name,image,original,s,stop,base in specs:
        for profile,idbit,acbit,signature in models:
            for old,delta in [(0,1),(1,0xffffffff),(0x7fffffff,1),(0x80000000,0xffffffff),(0xffffffff,1)]:
                for flags in [0x2,0x202,0xcd7,0xed7]:
                    u=engine(image,base,stop);a=engine(original,base+s['entry_rva'],stop)
                    if name.startswith('TCPIP'):
                        a.mem_write(base+s['entry_rva']+len(original),jump(base+s['entry_rva']+len(original),stop))
                    visited=[]
                    def hook(uc,address,size,_):
                        op=bytes(uc.mem_read(address,size))
                        if address==base+s['fallback_rva']:visited.append('fallback')
                        if address==base+s['native_rva']:visited.append('native')
                        if op==b'\x9d':
                            sp=uc.reg_read(UC_X86_REG_ESP);v=struct.unpack('<I',uc.mem_read(sp,4))[0]
                            if not idbit:v&=~0x200000
                            if not acbit:v&=~0x40000
                            uc.mem_write(sp,struct.pack('<I',v))
                        if op==b'\x0f\xa2':
                            assert idbit
                            leaf=uc.reg_read(UC_X86_REG_EAX);uc.reg_write(UC_X86_REG_EAX,1 if leaf==0 else signature)
                            for r in [UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX]:uc.reg_write(r,0xcccccccc)
                            uc.reg_write(UC_X86_REG_EIP,address+size)
                        if profile=='386':
                            ins=next(MD.disasm(op,address))
                            assert not any(x in ins.mnemonic for x in ['xadd','cmpxchg','bswap']), (name,ins.mnemonic)
                    u.hook_add(UC_HOOK_CODE,hook)
                    expected=execute(a,base+s['entry_rva'],stop,old,delta,delta,flags)
                    actual=execute(u,base+s['entry_rva'],stop,old,delta,delta,flags)
                    assert expected==actual,(name,profile,old,delta,flags,expected,actual)
                    assert visited==['fallback'if profile=='386'else'native'],(name,visited)
                    routes[profile]+=1;count+=1
    return {'comparisons':count,'CPU_routes':dict(routes),'source':'bytes re-read from experimental output files',
            '386_execution_trace_contains_no_XADD_CMPXCHG_BSWAP':True,
            'scope':'Unicorn with explicitly modeled AC/ID mutability and CPUID, not actual 386 hardware/86Box or a full Windows boot.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True);args=parser.parse_args();O=args.out.resolve()
    assert O==R/'386-direct-kernel-lab',O
    O.mkdir(exist_ok=True)
    print('Auditing known TCPIP XADD sites and kernel candidates...',flush=True)
    audit=tcp_audit();(O/'TCPIP-XADD-audit.json').write_text(json.dumps(audit,indent=2))
    ka=kernel_audit();(O/'kernel-candidates.json').write_text(json.dumps(ka,indent=2))
    print('TCPIP classifications',audit['classification'],flush=True)
    print('Testing instruction semantics...',flush=True)
    TESTS,blobs=semantic_tests();(O/'semantic-tests.json').write_text(json.dumps(TESTS,indent=2))
    print('Semantic comparisons',TESTS['total_comparisons'],flush=True)
    tcp=patch_tcp(O);nt=patch_ntkern(O,blobs)
    print('Testing re-read output files and real dispatchers...',flush=True)
    artifacts=artifact_execution(tcp,nt);(O/'artifact-tests.json').write_text(json.dumps(artifacts,indent=2))
    report={'status':'experimental, not boot-tested','changed_modules':2,'changed_original_XADD_sites':4,
            'direct_dead_return_LOCK_ADD_sites':1,'kernel_CLI_plus_LOCK_helpers':3,
            'user_mode_modules_modified':0,'FE_SE_release_files_modified':0,'release_ISOs_or_guest_disks_modified':0,
            'binaries':[tcp,nt],'tests':{'semantic':TESTS,'artifacts':artifacts}}
    (O/'build-report.json').write_text(json.dumps(report,indent=2))
    print(json.dumps({'out':str(O),'tests':TESTS['total_comparisons']+artifacts['comparisons'],'files':[x['output']for x in report['binaries']]}),flush=True)
