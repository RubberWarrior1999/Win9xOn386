from pathlib import Path
import sys,json,struct,shutil,hashlib,types,time,statistics
R=Path(r'C:\Users\user\Downloads');T=Path(r'C:\Users\user\AppData\Local\Temp');P=R/'386-direct-kernel-lab';O=P/'r6/boolean-timing';O.mkdir(exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import keystone
K32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);K16=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
cpu=sys.argv[1];family,hz,multi,machine={'386':('am386dx',40000000,1,'asus386'),'dx2':('i486dx2',66666666,2,'486sp3c'),'dx4':('idx4',100000000,3,'486sp3c'),'am5x86':('am5x86',133333333,4,'486sp3c')}[cpu]
case=O/(cpu+('-'+sys.argv[2]if len(sys.argv)>2 else''));assert not(case/'results.json').exists();case.mkdir(exist_ok=True);BASE=0x10000;MAIN=0x50000;MAIL=0x60000;ITERATIONS=1000
image=bytearray(4096);old=bytes(K32.asm('and eax,0xffff;and eax,0xff;ret')[0]);new=bytes(K32.asm('and eax,0xff;ret')[0]);image[0x100:0x100+len(old)]=old;image[0x140:0x140+len(new)]=new
code=['cli','mov ax,0x10','mov ds,ax','mov es,ax','mov fs,ax','mov gs,ax','mov ss,ax','mov esp,0x90000','cld','mov al,0xff','out 0x21,al','out 0xa1,al',f'mov dword ptr [{MAIL}],0x41583957',f'mov dword ptr [{MAIL+4}],0x36495043',f'mov dword ptr [{MAIL+12}],0']
for n in range(32):
 head=BASE+(0x100 if n<16 else 0x140);label='repeat_'+str(n)
 code += [f'mov edi,{ITERATIONS}','in al,0x61','and al,0xfc','out 0x61,al','mov al,0xb0','out 0x43,al','mov al,0xff','out 0x42,al','out 0x42,al','in al,0x61','or al,1','out 0x61,al',label+':','mov eax,0x12345678',f'call {head}','dec edi',f'jnz {label}','cmp eax,0x78','jne bad','mov al,0x80','out 0x43,al','in al,0x42','mov dl,al','in al,0x42','mov dh,al','movzx eax,dx','mov ecx,65535','sub ecx,eax',f'mov dword ptr [{MAIL+32+n*4}],ecx']
code += [f'mov dword ptr [{MAIL+160}],0x12345678',f'mov dword ptr [{MAIL+12}],1','finished:','hlt','jmp finished','bad:',f'mov dword ptr [{MAIL+12}],2','hlt','jmp bad']
machinecode=bytes(K32.asm('; '.join(code),addr=MAIN)[0]);payload=image.ljust(MAIN-BASE,b'\0')+machinecode;sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0')
# Reuse only the reviewed floppy-loader construction and hidden host runner.
source=(T/'win9x-r6-microbench.py').read_text();a=source.index('drive=0x7de0');z=source.index("src=R/'win98fe",a);exec(compile(source[a:z],'reviewed-floppy-loader','exec'),globals())
if cpu=='386':
 src=R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7'
 if not(case/'nvr').exists():shutil.copytree(src/'nvr',case/'nvr')
 nv=case/'nvr/asus386.nvr';cmos=bytearray(nv.read_bytes());cmos[0x12]=cmos[0x19]=cmos[0x1a]=0;cmos[0x2e:0x30]=(sum(cmos[0x10:0x2e])&65535).to_bytes(2,'big');nv.write_bytes(cmos)
cfg=f'''[General]
confirm_exit = 0
sound_gain = -100
vid_renderer = qt_software
[Machine]
cpu_family = {family}
cpu_speed = {hz}
cpu_multi = {multi}
cpu_use_dynarec = 0
fpu_type = {'387'if cpu=='386'else'internal'}
machine = {machine}
mem_size = 32768
time_sync = disabled
[Video]
gfxcard = vga
[Input devices]
keyboard_type = keyboard_ps2
mouse_type = none
[Storage controllers]
hdc_1 = none
[Floppy and CD-ROM drives]
fdd_01_type = 35_2hd
fdd_01_fn = micro.img
fdd_02_type = none
''';(case/'86box.cfg').write_text(cfg)
vm=types.ModuleType('vm');vm.__file__=str(R/'86box-eisa-master-local/vmctl.py');text=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')");exec(compile(text,vm.__file__,'exec'),vm.__dict__)
vm.launch(case,visible=False);c=vm.Client(case);info=c.command('info');result=None
try:
 assert abs(info['cpu_hz']-hz)<2,(cpu,'unexpected clock',info)
 for n in range(240):
  c.command('step 500');raw=bytes.fromhex(c.command(f'memr {MAIL} 164 bus 1')['data'])
  if raw[:8]==b'W9XACPI6'and struct.unpack_from('<I',raw,12)[0]:result=raw;break
  if n>=20 and n%20==0:c.command('key down 0x3b');c.command('key up 0x3b')
  if n%40==0:
   print(cpu,'emulated ms',(n+1)*500,flush=True)
   if n:c.command('screenshot '+str(case/'latest.png'))
 if result is None:raise RuntimeError('Boolean timing boot did not finish; private screenshot retained')
 assert struct.unpack_from('<I',result,12)[0]==1,'Incorrect Boolean result'
 ticks=list(struct.unpack_from('<32I',result,32));assert all(0<x<65535 for x in ticks)
 report={'cpu_requested':cpu,'info':info,'iterations':ITERATIONS,'old_bytes':old.hex(),'new_bytes':new.hex(),'old_PIT_ticks':ticks[:16],'new_PIT_ticks':ticks[16:],'old_median':statistics.median(ticks[:16]),'new_median':statistics.median(ticks[16:]),'host_window_visible':False,'binary_sha256':hashlib.sha256((R/'86box-eisa-master-local/app/86Box-EISA-master.exe').read_bytes()).hexdigest(),'scope':'Synthetic mask-combination calibration, not a substituted Windows site. Paging disabled, IRQs masked, ordinary RAM, interpreter, PIT counter and identical common call/loop overhead. Independent within-CPU comparisons; motherboard differs between 386 and 486-class profiles. No Windows throughput claim.'};(case/'results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
finally:
 try:c.command('quit')
 except Exception:pass
 c.close()
