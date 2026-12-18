"""Private Ring0 ROM: compare full raster kernels across four demand-page boundaries.

Own page tables only. No Windows memory, handlers, images or MMIO are modified.
"""
from timing_v2 import *
def run_fault(cpu):
 require('bounded-fault-ROM-'+cpu,6_000_000);family,hz,multi,board=PROFILES[cpu];case=O/'fault-boundary-r3'/cpu;assert not case.exists();case.mkdir(parents=True)
 old=bytes.fromhex('8b0683c60426890783c70481c6f8ffffff36ff0d0000000075e6c3')
 new=bytes.fromhex('8b0683c604ab81c6f8ffffff36ff0d0000000075ebc3')
 image=bytearray(MAIL-BASE);image[0x100:0x100+len(old)]=old;image[0x200:0x200+len(new)]=new
 mail=0x60000;handler=0x58000;pt=0x69000;pd=0x68000;idt=0x6a000;tests=[]
 code=['cli','mov ax,16','mov ds,ax','mov es,ax','mov fs,ax','mov gs,ax','mov ax,24','mov ss,ax','mov esp,0x20000','cld','mov al,0xff','out 0x21,al','out 0xa1,al',f'mov dword ptr [{mail}],0x44544346',f'mov dword ptr [{mail+4}],0',f'mov dword ptr [{mail+8}],0','mov edi,0x80000','mov eax,0x01020304','mov ecx,64','source_init:','stosd','add eax,0x10101','dec ecx','jnz source_init',f'mov edi,{pd}','xor eax,eax','mov ecx,1024','rep stosd',f'mov edi,{pt}','mov eax,3','mov ecx,1024','pt_init:','stosd','add eax,0x1000','dec ecx','jnz pt_init',f'mov dword ptr [{pd}],{pt|3}',f'mov dword ptr [{idt+14*8}],0x00088000',f'mov dword ptr [{idt+14*8+4}],0x00058e00',f'mov word ptr [{idt+0x800}],127',f'mov dword ptr [{idt+0x802}],{idt}',f'lidt [{idt+0x800}]',f'mov eax,{pd}','mov cr3,eax','mov eax,cr0','or eax,0x80000000','mov cr0,eax']
 for off in [0,-3,-2,-1]:
  for variant,raw in enumerate([old,new]):
   index=len(tests);dest=0x82000+off;tests.append({'index':index,'variant':variant,'destination':dest,'missing_page':0x82000,'mode':32,'ring':0})
   code+=['cld',f'mov esi,{BASE+0x100+variant*0x100}',f'mov edi,{DEST}',f'mov ecx,{len(raw)}','rep movsb byte ptr es:[edi], byte ptr [esi]',f'mov dword ptr [{pt+0x82*4}],0x82003','mov eax,cr3','mov cr3,eax',f'mov edi,{dest}','mov eax,0xcccccccc','mov ecx,32','rep stosd',f'mov dword ptr [{dest-4}],0xdeadbeef',f'mov dword ptr [{dest+128}],0xdeadbeef','mov eax,[0x81ffc]',f'mov [{mail+0x1800+index*4}],eax',f'mov dword ptr [{mail+12}],{index}',f'mov dword ptr [{pt+0x82*4}],0x82002','mov eax,cr3','mov cr3,eax','mov edi,0x8ff80','xor eax,eax','mov ecx,32','rep stosd','mov eax,0x89abcdef','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov ebx,0x1234ffff','mov ebp,0x1337fffe','mov esi,0x80080',f'mov edi,{dest}','mov dword ptr ss:[0],32','push 2','popfd',f'call {DEST}',
    'pushfd','pushad','lea esi,[esp+0x70000]',f'mov edi,{mail+0x1000+index*64}','mov ecx,36','rep movsb byte ptr es:[edi], byte ptr [esi]','popad','popfd','pushad',f'mov esi,{dest}',f'mov edi,{mail+0x2000+index*256}','mov ecx,128','rep movsb byte ptr es:[edi], byte ptr [esi]',f'mov eax,[{dest-4}]',f'mov [{mail+0x1900+index*8}],eax',f'mov eax,[{dest+128}]',f'mov [{mail+0x1904+index*8}],eax','popad']
 code += [f'mov dword ptr [{mail+4}],1','finished:','cli','hlt','jmp finished']
 hc=['pushad','mov eax,cr2','and eax,0xfffff000','cmp eax,0x82000','jne bad',f'mov ebx,[{mail+12}]','cmp ebx,8','jae bad','shl ebx,7',f'add ebx,{mail+0x400}','lea esi,[esp+0x70000]','mov edi,ebx','mov ecx,48','cld','rep movsb byte ptr es:[edi], byte ptr [esi]','mov eax,cr2','mov [ebx+48],eax','mov eax,cr3','mov [ebx+52],eax',f'mov eax,[{pt+0x82*4}]','mov [ebx+56],eax','mov eax,[0x81ffc]','mov [ebx+60],eax',f'mov dword ptr [{pt+0x82*4}],0x82003','mov eax,cr3','mov cr3,eax',f'inc dword ptr [{mail+8}]','popad','add esp,4','iretd','bad:',f'mov dword ptr [{mail+4}],3','cli','hlt','jmp bad']
 mc=bytes(K32.asm('; '.join(code),addr=MAIN)[0]);h=bytes(K32.asm('; '.join(hc),addr=handler)[0]);assert MAIN+len(mc)<handler;image[MAIN-BASE:MAIN-BASE+len(mc)]=mc;image[handler-BASE:handler-BASE+len(h)]=h;payload=bytes(image[:handler-BASE+len(h)]);sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0')
 source=(P/'r6/source/win9x-r6-microbench.py').read_text();a=source.index('drive=0x7de0');z=source.index("src=R/'win98fe",a);loader=source[a:z].replace("boot[510:512]=b'\\x55\\xaa'","boot[0x1b8:0x1c0]=bytes.fromhex('ffff000007924200');struct.pack_into('<H',boot,0x1c0,31);boot[510:512]=b'\\x55\\xaa'")
 exec(compile(loader,'private-demand-page-loader','exec'),{'case':case,'payload':payload,'sectors':sectors,'MAIN':MAIN,'K16':K16,'struct':struct})
 (case/'assembly.txt').write_text(';\n'.join(code)+'\nHANDLER\n'+';\n'.join(hc));(case/'tests.json').write_text(json.dumps(tests,indent=2))
 if cpu=='386':
  src=R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7';shutil.copytree(src/'nvr',case/'nvr');path=case/'nvr/asus386.nvr';cm=bytearray(path.read_bytes());cm[0x12]=cm[0x19]=cm[0x1a]=0;cm[0x2e:0x30]=(sum(cm[0x10:0x2e])&65535).to_bytes(2,'big');path.write_bytes(cm)
 cfg=f'[General]\nconfirm_exit = 0\nsound_gain = -100\nvid_renderer = qt_software\n[Machine]\ncpu_family = {family}\ncpu_speed = {hz}\ncpu_multi = {multi}\ncpu_use_dynarec = 0\nfpu_type = {"387" if cpu=="386" else "internal"}\nmachine = {board}\nmem_size = 32768\ntime_sync = disabled\n[Video]\ngfxcard = vga\n[Input devices]\nkeyboard_type = keyboard_ps2\nmouse_type = none\n[Storage controllers]\nhdc_1 = none\n[Floppy and CD-ROM drives]\nfdd_01_type = 35_2hd\nfdd_01_fn = micro.img\nfdd_02_type = none\n';(case/'86box.cfg').write_text(cfg)
 vm=types.ModuleType('vm');vm.__file__=str(R/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS');exec(compile(s,vm.__file__,'exec'),vm.__dict__);vm.launch(case,False);c=vm.Client(case)
 def read(a,n):return bytes.fromhex(c.command(f'memr {a} {n} bus 1')['data'])
 try:
  result=None
  for tick in range(240):
   c.command('step 500');head=read(mail,16)
   if head[:4]==b'FCTD' and struct.unpack_from('<I',head,4)[0]:
    assert struct.unpack_from('<2I',head,4)==(1,8),head.hex();frames=[];snaps=[];prefix=[];observations=[]
    expected=b''.join(struct.pack('<I',0x01020304+j*0x10101) for j in range(32,0,-1))
    for t in tests:
     i=t['index'];frame=struct.unpack('<16I',read(mail+0x400+i*128,64));snap=struct.unpack('<9I',read(mail+0x1000+i*64,36));data=read(mail+0x2000+i*256,128);guards=struct.unpack('<2I',read(mail+0x1900+i*8,8));before=struct.unpack('<I',read(mail+0x1800+i*4,4))[0]
     observations.append({'test':t,'frame':frame,'snapshot':snap,'output_hex':data.hex(),'guards':guards,'prefix_before':before});(case/'observations.json').write_text(json.dumps(observations,indent=2))
     assert data==expected and guards==(0xdeadbeef,0xdeadbeef);assert frame[8]==2 and frame[9]==DEST+5 and (frame[12]&0xfffff000)==0x82000 and frame[13]==pd and frame[14]==0x82002
     assert snap[:8]==(t['destination']+128,0x80000,0x1337fffe,0x1fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x01030405) and snap[8]&0x8d5==0x45
     frames.append(frame);snaps.append(snap);prefix.append({'before':hex(before),'at_fault':hex(frame[15]),'partial_write_visible':before!=frame[15]})
    for i in range(0,8,2):assert frames[i]==frames[i+1] and snaps[i]==snaps[i+1]
    result={'cpu':cpu,'eight_faults_and_retries':True,'full_fault_frames_equal_per_pair':True,'full_final_GPR_defined_flags_equal':True,'all_32_pixels_exact':True,'guards_unchanged':True,'first_page_prefix':prefix,'frames':frames,'snapshots':snaps,'ring':0,'paging':True,'not_a_Ring3_or_MMIO_or_Windows_certificate':True,'host_window_visible':False};(case/'results.json').write_text(json.dumps(result,indent=2));print(cpu,'eight faults verified; partial prefix',prefix,flush=True);break
   if tick>=20 and tick%20==0:c.command('key down 0x3b');c.command('key up 0x3b')
  if result is None:(case/'pending.json').write_text(json.dumps({'classification':'instrument_or_ROM_timeout','regs':c.command('regs')}))
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close();sample('fault-ROM-closed-'+cpu,True)
if __name__=='__main__':run_fault(sys.argv[1])
