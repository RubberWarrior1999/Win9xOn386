"""A/B of an actual emitted32-pixel raster kernel, isolated from Windows.

Only the common external far-jump exit is replaced by RETF in BOTH copies.
Code/stack segments and source/destination buffers are installed explicitly.
"""
from lab import *
import sys,struct
analysis=json.loads((O/'recipe-superopt/generated-block-analysis-v2.json').read_text());record=next(r for r in analysis['objects'] if r['case']=='original-am386' and r['record']==1);prototype=record['compact_prototype']
old=(O/'generated-block-controls/original-am386/objects/object-0001.bin').read_bytes();new=Path(prototype['path']).read_bytes();old=bytearray(old);new=bytearray(new)
assert old[0x934:0x94e].hex()=='8b0683c60426890783c70481c6f8ffffff36ff0d0000000075e6'
assert new[0x934:0x949].hex()=='8b0683c604ab81c6f8ffffff36ff0d0000000075eb'
assert old[0x94e:0x950]==new[0x949:0x94b]==bytes.fromhex('66ea')
old[0x94e]=0xcb;new[0x949]=0xcb
s=(P/'r8-prefix-movzx/source/lea67_timing.py').read_text()
s=s.replace("O=P/'r8-prefix-movzx/lea67/timing'","O=P/'r10b-sign-hybrid-audit/recipe-superopt/whole-kernel-timing'")
s=s.replace('image=bytearray(4096)','image=bytearray(0x30000);image[0x10000:0x10000+len(OLD)]=OLD;image[0x20000:0x20000+len(NEW)]=NEW',1)
s=s.replace("f'mov edi,{ITERATIONS}'","f'mov dword ptr [{MAIL+0x2000}],{ITERATIONS}'").replace("'dec edi'","f'dec dword ptr [{MAIL+0x2000}]'")
s=s.replace("'mov esi,0x87650001'","'mov esi,0x80080'")
s=s.replace("label+':','mov eax,0x89abcdef'","label+':','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov edi,0x82000','push 2','popfd','mov dword ptr ss:[0],32','mov eax,0x89abcdef'")
s=s.replace("'cld','mov al,0xff'","'cld','mov edi,0x80000','mov eax,0x01020304','mov ecx,64','initialize_pixels:','stosd','add eax,0x10101','dec ecx','jnz initialize_pixels','mov dword ptr [0x81ffc],0xdeadbeef','mov dword ptr [0x82080],0xdeadbeef','mov ax,40','mov ss,ax','mov esp,0x20000','mov al,0xff'",1)
needle="f'call {head}','dec dword ptr [{MAIL+0x2000}]'"
# The f-string belongs to the generated harness, not this wrapper.
needle="f'call {head}',f'dec dword ptr [{MAIL+0x2000}]'"
assert needle in s
snap="f'call {head}','pushfd','pushad','lea esi,[esp+0x70000]',f'mov edi,{MAIL+0x3000}','mov ecx,36','rep movsb','popad','popfd','cmp esi,0x80000','jne bad','cmp edi,0x82080','jne bad','cmp dword ptr ss:[0],0','jne bad',f'dec dword ptr [{MAIL+0x2000}]'"
s=s.replace(needle,snap,1)
s=s.replace('source[a:z]','private_segments(source[a:z])',1)
s=s.replace("payload=image.ljust","assert len(machinecode)<MAIL-MAIN,'Keep mailbox separate';payload=image.ljust",1)
s=s.replace("result={'cpu':cpu", "validation=verify_kernel(client);result={'whole_kernel_validation':validation,'cpu':cpu",1)
needle="f'mov dword ptr [{MAIL+32+index*4}],ecx']"
assert needle in s
s=s.replace(needle,needle+";code += ['pushad','mov esi,0x82000',f'mov edi,{MAIL+0x5000+variant*0x100}','mov ecx,128','rep movsb','mov esi,0x63000',f'mov edi,{MAIL+0x5800+variant*0x100}','mov ecx,36','rep movsb','popad']",1)

def private_segments(chunk):
    chunk=chunk.replace('lgdt [0x7dc0]','lgdt [0x7dd0]')
    needle="struct.pack_into('<HI',boot,0x1c0,23,0x7da0)"
    replacement="boot[0x1b8:0x1d0]=bytes.fromhex('ffff0000029a4000ffff0000039a4000ffff000007924200');struct.pack_into('<HI',boot,0x1d0,47,0x7da0)"
    assert needle in chunk;return chunk.replace(needle,replacement,1)

def verify_kernel(client):
    def read(a,n):return bytes.fromhex(client.command(f'memr {a} {n} bus 1')['data'])
    expected=b''.join(struct.pack('<I',0x01020304+j*0x10101) for j in range(32,0,-1))
    for variant in [0,1]:
        assert read(0x65000+variant*0x100,128)==expected,'Per-variant full raster output mismatch'
    assert read(0x81ffc,4)==read(0x82080,4)==bytes.fromhex('efbeadde'),'Canary changed'
    source=read(0x80000,256);assert source==b''.join(struct.pack('<I',0x01020304+j*0x10101) for j in range(64)),'Read-only source changed'
    expected_gpr=(0x82080,0x80000,0x1337fffe,0x1fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x01030405);snapshots=[]
    for variant in [0,1]:
        snapshot=struct.unpack('<9I',read(0x65800+variant*0x100,36));snapshots.append(snapshot)
        assert snapshot[:8]==expected_gpr,(snapshot,expected_gpr)
        assert snapshot[8]&0x8d5==0x45,hex(snapshot[8])
    return {'all32_output_pixels_exact_for_both_variants':True,'nonuniform_source_unchanged':True,'canaries_intact':True,'all8_GPRs_verified_for_both_variants':True,'snapshots':snapshots,'defined_AR_flags_mask':hex(snapshots[0][8]&0x8d5),'DF0':all(not bool(s[8]&0x400) for s in snapshots),'code_segments':{'original':{'selector':24,'base':0x20000,'D':1},'compact':{'selector':32,'base':0x30000,'D':1}},'SS':{'selector':40,'base':0x70000,'D':1},'paging_enabled':False,'Windows_fault_recovery_test':False}

ns={'__file__':__file__,'__name__':'private_generated_kernel','OLD':old,'NEW':new,'private_segments':private_segments,'verify_kernel':verify_kernel}
exec(compile(s,'whole-generated-raster-kernel-PIT','exec'),ns)
ns['PROFILES']['am5x86_160']=('am5x86',160000000,4,'486sp3c')
stub=lambda selector:(b'\x9a'+struct.pack('<IH',0x934,selector)).hex()
ns['PAIRS']=[('actual_emitted_kernel_32_pixels',stub(24),stub(32),0x01030405)]
ns['CUSTOM_SCOPE']='Actual emitted GDI raster kernel from Am386 generation1 and independently compacted prototype. Complete loop,32 nonuniform pixels/call; source80080h descending, destination82000h ascending, counterSS:[0]. Both external exits adapted identically to RETF. Full GPR/flags/data/canary checks. No Windows module is patched. PIT measures86Box interpreter, not Windows speedup or real hardware. Normal execution only; paging disabled.'
ns['CUSTOM_COSTS']={'actual_emitted_kernel_32_pixels':{'table_execution_savings_for_store_replacement':0,'prefix_fetch_decode_memory_system_and_loop_effects_are_measured_not_inferred':True}}
ns['run'](sys.argv[1])
