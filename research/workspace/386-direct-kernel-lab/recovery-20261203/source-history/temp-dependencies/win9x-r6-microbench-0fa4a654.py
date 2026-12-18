from pathlib import Path
import sys,struct,json,shutil,hashlib,types,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/second-pass/microbench';O.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import pefile,keystone
K32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);K16=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
record=next(r for r in json.loads((P/'r6/second-pass/build.json').read_text())if r['system']=='98fe');BASE=0x10000;MAIN=0x50000;MAIL=0x60000;ITERATIONS=500
variant=sys.argv[1];assert variant in ['guard','inline'];case=O/variant;assert not(case/'results.json').exists(),'Preserve earlier measurement';case.mkdir(exist_ok=True)
path=record['output']if variant=='inline'else record['baseline'];p=pefile.PE(path);image=bytearray(p.get_memory_mapped_image(ImageBase=BASE));s=record['site'];head=BASE+s['entry_rva'];ptr=s['new_absolute_pointer']+BASE-p.OPTIONAL_HEADER.ImageBase
code=['cli','mov ax,0x10','mov ds,ax','mov es,ax','mov fs,ax','mov gs,ax','mov ss,ax','mov esp,0x90000','cld','mov al,0xff','out 0x21,al','out 0xa1,al',f'mov dword ptr [{MAIL}],0x41583957',f'mov dword ptr [{MAIL+4}],0x36495043',f'mov dword ptr [{MAIL+8}],1',f'mov dword ptr [{MAIL+12}],0',f'mov dword ptr [{MAIL+16}],32',f'mov dword ptr [{MAIL+20}],{int(variant=="inline")}',f'mov dword ptr [{MAIL+24}],40000000',f'mov dword ptr [{MAIL+28}],{ITERATIONS}']
if variant=='inline':
 image[record['original_init_rva']]=0xc3;code.append(f'call {BASE+record["init_rva"]}')
# The original continuation is the test boundary; return to the timing harness.
image[s['resume_rva']]=0xc3
for ifcase in [0,1]:
 for trial in range(16):
  n=ifcase*16+trial;label='repeat_'+str(n)
  code += [f'mov ebp,0x8f000',f'mov dword ptr [{ptr}],0','mov ebx,0x12345678',f'mov edi,{ITERATIONS}','in al,0x61','and al,0xfc','out 0x61,al','mov al,0xb0','out 0x43,al','mov al,0xff','out 0x42,al','out 0x42,al','in al,0x61','or al,1','out 0x61,al','sti'if ifcase else'cli',label+':',f'mov eax,dword ptr [{ptr}]',f'call {head}','dec edi',f'jnz {label}','mov al,0x80','out 0x43,al','in al,0x42','mov dl,al','in al,0x42','mov dh,al','movzx eax,dx','mov ecx,65535','sub ecx,eax',f'mov dword ptr [{MAIL+32+n*4}],ecx']
code += ['cli',f'mov eax,dword ptr [{ptr}]',f'mov dword ptr [{MAIL+160}],eax',f'mov dword ptr [{MAIL+12}],1','finished:','hlt','jmp finished']
machine=bytes(K32.asm('; '.join(code),addr=MAIN)[0]);assert len(machine)<0x9000
payload=image.ljust(MAIN-BASE,b'\0')+machine;sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0');assert sectors<2800
drive=0x7de0;track=0x7de1;headvar=0x7de2;sector=0x7de3
bootcode=['cli','xor ax,ax','mov ss,ax','mov sp,0x7c00','mov ds,ax',f'mov byte ptr [{drive}],dl',f'mov byte ptr [{track}],0',f'mov byte ptr [{headvar}],0',f'mov byte ptr [{sector}],2','mov ax,0x1000','mov es,ax','xor bx,bx',f'mov si,{sectors}','sti','read_sector:','mov ah,2','mov al,1',f'mov ch,byte ptr [{track}]',f'mov cl,byte ptr [{sector}]',f'mov dh,byte ptr [{headvar}]',f'mov dl,byte ptr [{drive}]','push si','push bx','push es','int 0x13','pop es','pop bx','pop si','jc failed','add bx,512','jnc same_segment','mov ax,es','add ax,0x1000','mov es,ax','same_segment:',f'inc byte ptr [{sector}]',f'cmp byte ptr [{sector}],19','jb next_sector',f'mov byte ptr [{sector}],1',f'xor byte ptr [{headvar}],1','jnz next_sector',f'inc byte ptr [{track}]','next_sector:','dec si','jnz read_sector','jmp setup','failed:','cli','hlt','jmp failed','setup:','cli','in al,0x92','or al,2','and al,0xfe','out 0x92,al','lgdt [0x7dc0]','mov eax,cr0','or eax,1','mov cr0,eax']
boot=bytearray(512);bb=bytes(K16.asm('; '.join(bootcode),addr=0x7c00)[0])+b'\x66\xea'+struct.pack('<IH',MAIN,8);assert len(bb)<0x1a0;boot[:len(bb)]=bb
boot[0x1a0:0x1b8]=bytes(8)+bytes.fromhex('ffff0000009acf00ffff00000092cf00');struct.pack_into('<HI',boot,0x1c0,23,0x7da0);boot[510:512]=b'\x55\xaa'
disk=case/'micro.img';disk.write_bytes((boot+payload).ljust(1474560,b'\0'))
src=R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7'
if not(case/'nvr').exists():shutil.copytree(src/'nvr',case/'nvr')
nv=case/'nvr/asus386.nvr';cmos=bytearray(nv.read_bytes())
assert len(cmos)==128
# The timing VM intentionally has no HDD. Remove the old type-47 CMOS entry,
# including its standard AT checksum; the original installation's NVR is untouched.
cmos[0x12]=0;cmos[0x19]=0;cmos[0x1a]=0;cmos[0x2e:0x30]=(sum(cmos[0x10:0x2e])&65535).to_bytes(2,'big');nv.write_bytes(cmos)
cfg='''[General]
confirm_exit = 0
sound_gain = -100
vid_renderer = qt_software
[Machine]
cpu_family = am386dx
cpu_speed = 40000000
cpu_multi = 1
cpu_use_dynarec = 0
fpu_type = 387
machine = asus386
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
state=vm.launch(case,visible=False);c=vm.Client(case);info=c.command('info');result=None
try:
 for n in range(240):
  c.command('step 500');raw=bytes.fromhex(c.command(f'memr {MAIL} 164 bus 1')['data'])
  if n>=20 and n%20==0:
   # The reused CMOS still records an HDD; acknowledge that POST notice in this floppy-only test.
   c.command('key down 0x3b');c.command('key up 0x3b')
  if raw[:8]==b'W9XACPI6'and struct.unpack_from('<I',raw,12)[0]:result=raw;break
  if n%20==0:print(variant,'emulated ms',(n+1)*500,flush=True);c.command('screenshot '+str(case/'latest.png'));c.command('info');c.command('regs')
 if result is None:raise RuntimeError('Benchmark did not finish after 120 emulated seconds; see latest.png')
 ticks=list(struct.unpack_from('<32I',result,32));assert all(0<t<65535 for t in ticks),ticks;target=struct.unpack_from('<I',result,160)[0];assert target==0x12345678,hex(target)
 report={'variant':variant,'source':path,'source_sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest(),'info':info,'iterations_per_sample':ITERATIONS,'samples':[{'IF':bool(j//16),'trial':j%16,'PIT_ticks':v}for j,v in enumerate(ticks)],'final_target':target,'raw_floppy_sha256':hashlib.sha256(disk.read_bytes()).hexdigest(),'host_window_visible':False,'scope':'Actual Am386DX-40 in 86Box, protected-mode ring 0, paging disabled, IRQs masked, ordinary RAM. 500 calls per PIT channel-2 sample. Includes common harness/counter overhead. This is an isolated kernel-block microbenchmark, not a Windows boot or application speedup.'};(case/'results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
finally:
 try:c.command('quit')
 except Exception:pass
 c.close()
