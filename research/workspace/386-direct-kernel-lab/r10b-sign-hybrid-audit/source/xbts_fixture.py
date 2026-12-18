"""Force the historical three bytes in real USE16; private test handler skips them."""
from pathlib import Path
import sys,json,struct,shutil,types,re,socket
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r10b-sign-hybrid-audit';sys.path.insert(0,str(P.parent/'nt4-386-audit/tools/python'));import keystone
cpu=sys.argv[1];assert cpu in ['am386','dlc'];case=O/'XBTS-fixture'/cpu;assert not case.exists();case.mkdir(parents=True)
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
before=bytes(ks.asm('cli;xor ax,ax;mov ds,ax;mov es,ax;mov ss,ax;mov sp,0x7c00;mov word ptr [0x18],0x7d00;mov word ptr [0x1a],0;mov dword ptr [0x51c],0;mov eax,0xf0000000;xor edx,edx;mov ecx,0xff00;mov [0x500],eax;mov [0x504],ecx;mov [0x508],edx',addr=0x7c00)[0]);probe=0x7c00+len(before)
after=bytes(ks.asm('mov [0x50c],eax;mov [0x510],ecx;mov [0x514],edx;mov ax,0xb0;cmp cx,0;je identified;mov ax,0xb1;identified:mov [0x518],ax;mov word ptr [0x52c],0xb7b1;finished:cli;hlt;jmp finished',addr=probe+3)[0])
handler=bytes(ks.asm('push bp;mov bp,sp;push bx;inc word ptr [0x51c];mov bx,ss:[bp+2];mov [0x520],bx;mov bx,ss:[bp+4];mov [0x522],bx;mov bx,ss:[bp+6];mov [0x524],bx;add word ptr ss:[bp+2],3;mov bx,ss:[bp+2];mov [0x526],bx;pop bx;pop bp;iret',addr=0x7d00)[0]);assert len(before)+3+len(after)<256
boot=bytearray(512);boot[:len(before)]=before;boot[len(before):len(before)+3]=bytes.fromhex('0fa6ca');boot[len(before)+3:len(before)+3+len(after)]=after;boot[256:256+len(handler)]=handler;boot[510:]=bytes.fromhex('55aa');(case/'micro.img').write_bytes(boot+bytes(1474560-512))
base=O/'hybrid-timing-r2/386';shutil.copytree(base/'nvr',case/'nvr');cfg=(base/'86box.cfg').read_text();cfg=re.sub(r'(?m)^cpu_family\s*=.*','cpu_family = '+('am386dx' if cpu=='am386' else 'cx486dlc'),cfg);(case/'86box.cfg').write_text(cfg)
v=types.ModuleType('private_fixture');v.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py');s=Path(v.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(O/'emulator-context/app/86Box-win9x-profiler.exe'))+')');exec(compile(s,v.__file__,'exec'),v.__dict__);v.launch(case,False);c=v.Client(case)
try:
    data=None
    for n in range(120):
        c.command('step 500');r=c.command('memr 1280 48 bus 1');b=bytes.fromhex(r['data'])
        if b[44:46]==bytes.fromhex('b1b7'):data=b;break
        if n>=20 and n%20==0:c.command('key down 0x3b');c.command('key up 0x3b')
    assert data is not None
    before_regs=struct.unpack_from('<3I',data);after_regs=struct.unpack_from('<3I',data,12);count=struct.unpack_from('<H',data,28)[0];savedIP,savedCS,savedflags,resumeIP=struct.unpack_from('<4H',data,32)
    result={'CPU':cpu,'info':c.command('info'),'probe_CS_IP':[0,probe],'opcode':'0FA6CA','before_EAX_ECX_EDX':before_regs,'after_EAX_ECX_EDX':after_regs,'UD_count':count,'saved_IP':savedIP,'saved_CS':savedCS,'saved_FLAGS':savedflags,'resume_IP':resumeIP,'identification_return_AX':struct.unpack_from('<H',data,24)[0],'raw_mailbox':data.hex(),'scope':'Synthetic isolated ROM fixture, not Windows handler code. Tests the actual selected interpreter opcode table with an explicit test-only UD handler that skips3bytes. No guest OS is modified.','host_window_visible':False};assert count==1 and savedIP==probe and resumeIP==probe+3 and before_regs==after_regs and result['identification_return_AX']==0xb1;(case/'results.json').write_text(json.dumps(result,indent=2));print(cpu,'UD=1, unchanged registers, resume+3, synthetic return B1',flush=True)
finally:
    try:c.command('quit')
    except Exception:pass
    c.close()
