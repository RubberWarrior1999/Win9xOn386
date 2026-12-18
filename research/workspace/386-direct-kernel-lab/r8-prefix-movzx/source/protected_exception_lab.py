"""Private bare-metal 86Box experiment: actual IDT, paging and debug registers."""
from pathlib import Path
import json,sys,struct,hashlib,shutil,types
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx';D=O/'protected-lab';D.mkdir(exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import pefile,keystone
K32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);K16=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
BASE=0x10000;MODULE=0x20000;CODE=0x30000;MAIN=0x50000;GDT=0x74000;IDT=0x75000;PD=0x76000;PT=0x77000;MAIL=0x78000;EVENTS=0x79000;DATA=0x200000
PTECODE=PT+(CODE>>12)*4;PTEDATA=PT+(DATA>>12)*4;PTECROSS=PT+((DATA>>12)+1)*4
PROFILES={'386':('am386dx',40000000,1,'asus386'),'dx2':('i486dx2',66666666,2,'486sp3c'),'dx4':('idx4',100000000,3,'486sp3c'),'am5x86':('am5x86',133333333,4,'486sp3c')}
def descriptor(limit,access=0x92,gran=False):return struct.pack('<HHBBBB',limit&65535,0,0,access,0x40|(0x80 if gran else 0)|((limit>>16)&15),0)
def build():
 r=json.loads((O/'build.json').read_text())[0];pe=pefile.PE(r['output']);driver=bytearray(pe.get_memory_mapped_image());delta=MODULE-pe.OPTIONAL_HEADER.ImageBase
 for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]):
  for e in block.entries:
   if e.type==3:struct.pack_into('<I',driver,e.rva,(int.from_bytes(driver[e.rva:e.rva+4],'little')+delta)&0xffffffff)
 driver[r['original_entry_rva']]=0xcc
 modes=[('reg-TF',1,'reg'),('reg-exec-BP',2,'reg'),('memory-TF',3,'mem'),('memory-data-BP',4,'mem'),('memory-not-present',5,'mem'),('memory-readonly',6,'mem'),('memory-cross-page',7,'mem'),('memory-GP',8,'mem'),('memory-SS',9,'ss'),('code-fetch-PF-with-TF',10,'mem'),('kernel-initializer',11,'init')]
 variants={'reg':[bytes.fromhex('33c9668bc8'),bytes.fromhex('33c90fb7c8')],'mem':[bytes.fromhex('33c9668b0b'),bytes.fromhex('33c90fb70b')],'ss':[bytes.fromhex('33c9668b4d00'),bytes.fromhex('33c90fb74d00')]}
 c=['cli','cld','mov ax,16','mov ds,ax','mov es,ax','mov fs,ax','mov gs,ax','mov ss,ax','mov esp,0x90000',f'lgdt [gdtr]','mov al,0xff','out 0x21,al','out 0xa1,al',f'mov dword ptr [{MAIL}],0x38584557',f'mov dword ptr [{MAIL+4}],0',f'mov eax,fatal','call vector',f'mov edi,{IDT}','mov ecx,256','idtloop:','mov [edi],eax','mov [edi+4],edx','add edi,8','loop idtloop']
 for vector,label in[(1,'debug'),(3,'breakpoint'),(12,'stackfault'),(13,'general'),(14,'pagefault')]:c += [f'mov eax,{label}','call vector',f'mov [{IDT+vector*8}],eax',f'mov [{IDT+vector*8+4}],edx']
 c += ['lidt [idtr]','xor eax,eax',f'mov edi,{PD}','mov ecx,1024','rep stosd',f'mov dword ptr [{PD}],{PT|3}',f'mov edi,{PT}','mov eax,3','mov ecx,1024','ptloop:','stosd','add eax,4096','loop ptloop',f'mov eax,{PD}','mov cr3,eax','mov eax,cr0','or eax,0x80000000','mov cr0,eax','jmp paging','paging:','pushfd','pop ecx','mov edx,ecx','xor edx,0x40000','push edx','popfd','pushfd','pop edx','push ecx','popfd','xor edx,ecx','and edx,0x40000',f'mov [{MAIL+80}],edx']
 cases=[]
 for title,mode,family in modes:
  for variant in[0,1]:
   n=len(cases);buffer=EVENTS+n*0x400;raw=(variants[family][variant]+b'\xc3')if family!='init'else b'\x90\xc3';padded=raw.ljust(8,b'\0');end=CODE+len(raw)-1
   entry=CODE if family!='init'else MODULE+(r['original_entry_rva']if variant==0 else r['initializer_rva']);normal=CODE if family!='init'else MODULE+r['original_entry_rva']
   c += [f'mov dword ptr [{MAIL+8}],{mode}',f'mov dword ptr [{MAIL+12}],{variant}',f'mov dword ptr [{MAIL+16}],{buffer}',f'mov dword ptr [{MAIL+20}],0',f'mov dword ptr [{MAIL+24}],{end}',f'mov dword ptr [{MAIL+28}],continue_{n}',f'mov dword ptr [{MAIL+32}],{entry}',f'mov dword ptr [{MAIL+36}],{normal}',f'mov dword ptr [{MAIL+40}],{buffer+0x300}',f'mov dword ptr [{MAIL+44}],{buffer+0x3f0}',f'mov dword ptr [{CODE}],{int.from_bytes(padded[:4],"little")}',f'mov dword ptr [{CODE+4}],{int.from_bytes(padded[4:],"little")}',f'mov byte ptr [{CODE+32}],0xc3','jmp run_case',f'continue_{n}:']
   cases.append({'name':title,'mode':mode,'variant':variant,'family':family,'buffer':buffer,'counter':buffer+0x3f0,'final':buffer+0x300})
 c += [f'mov dword ptr [{MAIL+4}],1','complete:','cli','hlt','jmp complete','run_case:','cli','cld','mov ax,16','mov ds,ax','mov es,ax','mov ss,ax','mov esp,0x90000','xor eax,eax','mov dr6,eax','mov dr7,eax','mov cr2,eax','mov eax,cr0','and eax,0xfffeffff','mov cr0,eax',f'mov dword ptr [{PTECODE}],{CODE|3}',f'mov dword ptr [{PTEDATA}],{DATA|3}',f'mov dword ptr [{PTECROSS}],{(DATA+4096)|3}']
 for page in range(MODULE>>12,(MODULE+len(driver)+4095)>>12):c.append(f'mov dword ptr [{PT+page*4}],{page*4096|3}')
 c += [f'mov eax,{PD}','mov cr3,eax',f'mov word ptr [{DATA}],0xa55a',f'mov word ptr [{DATA+4095}],0x5aa5',f'mov dword ptr [{GDT+24}],0x00000fff',f'mov dword ptr [{GDT+28}],0x00409200',f'mov dword ptr [{GDT+32}],0x0000ffff',f'mov dword ptr [{GDT+36}],0x00499200']
 for site in r['sites']:
  original=bytes.fromhex(site['original_instruction']+site['unchanged_adjacent_byte']);c.append(f'mov dword ptr [{MODULE+site["instruction_rva"]}],{int.from_bytes(original,"little")}')
 c += [f'and dword ptr [{PTEDATA}],0xffffff9f',f'and dword ptr [{PTECROSS}],0xffffff9f',f'cmp dword ptr [{MAIL+8}],5','jne not_np',f'and dword ptr [{PTEDATA}],0xfffffffe','not_np:',f'cmp dword ptr [{MAIL+8}],6','jne not_ro',f'and dword ptr [{PTEDATA}],0xfffffffd','not_ro:',f'cmp dword ptr [{MAIL+8}],7','jne not_cross',f'and dword ptr [{PTECROSS}],0xfffffffe','not_cross:',f'cmp dword ptr [{MAIL+8}],11','jne not_init']
 for page in range(MODULE>>12,(MODULE+len(driver)+4095)>>12):c.append(f'and dword ptr [{PT+page*4}],0xffffff9d')
 c += [f'cmp dword ptr [{MAIL+80}],0','je not_init','mov eax,cr0','or eax,0x10000','mov cr0,eax','not_init:',f'mov eax,{PD}','mov cr3,eax',f'cmp dword ptr [{MAIL+8}],2','jne not_exec_bp',f'mov eax,{CODE+2}','mov dr0,eax','mov eax,0x301','mov dr7,eax','not_exec_bp:',f'cmp dword ptr [{MAIL+8}],4','jne not_data_bp',f'mov eax,{DATA}','mov dr0,eax','mov eax,0x70301','mov dr7,eax','not_data_bp:',f'cmp dword ptr [{MAIL+8}],8','jne not_ds_gp','mov ax,24','mov ds,ax','not_ds_gp:']
 # MAIL must remain reachable after DS is restricted. Branch selection is
 # finished with flat ES overrides; record writes use a flat DS in handlers.
 c += [f'cmp dword ptr es:[{MAIL+8}],9','jne not_ss','mov ax,32','mov ss,ax','not_ss:',f'mov ebx,{DATA}',f'mov ebp,0x23456789',f'cmp dword ptr es:[{MAIL+8}],7','jne not_cross_pointer','add ebx,4095','not_cross_pointer:',f'cmp dword ptr es:[{MAIL+8}],9','jne not_ss_pointer',f'mov ebp,{DATA}','not_ss_pointer:','mov eax,0x12345678','mov ecx,0x891abcde','mov edx,0x76543210','mov esi,0x87654321','mov edi,0x3456789a',f'cmp dword ptr es:[{MAIL+8}],1','je use_tf',f'cmp dword ptr es:[{MAIL+8}],3','je use_tf',f'cmp dword ptr es:[{MAIL+8}],10','je use_tf','push 0xcd7','jmp flags_ready','use_tf:','push 0xdd7','flags_ready:','popfd',f'call dword ptr es:[{MAIL+32}]','after_body:','pushfd','pushad','push ds','mov ax,16','mov ds,ax','cld',f'mov edi,[{MAIL+40}]']
 # Final state uses the same layout as exception records (vector zero).
 c += ['mov dword ptr [edi],0','mov dword ptr [edi+4],0','mov eax,[esp+36]','mov [edi+8],eax','mov eax,cr2','mov [edi+12],eax','mov dword ptr [edi+16],0','mov eax,dr6','mov [edi+20],eax']
 c += record_gprs(final=True)
 for index,site in enumerate(r['sites']):c += [f'mov eax,[{MODULE+site["instruction_rva"]}]',f'mov [edi+{0x80+index*4}],eax']
 c += [f'mov eax,[{PTEDATA}]','mov [edi+0x90],eax',f'mov eax,[{PT+(MODULE+r["sites"][0]["instruction_rva"]>>12)*4}]','mov [edi+0x94],eax',f'mov eax,cr0','mov [edi+0x98],eax',f'mov eax,[{MAIL+20}]',f'mov edi,[{MAIL+44}]','mov [edi],eax','pop ds','popad','popfd','cli','cld','mov ax,16','mov ds,ax','mov ss,ax',f'jmp dword ptr [{MAIL+28}]','vector:','mov edx,eax','and eax,65535','or eax,0x80000','and edx,0xffff0000','or edx,0x8e00','ret']
 for number,label,error in[(1,'debug',False),(3,'breakpoint',False),(12,'stackfault',True),(13,'general',True),(14,'pagefault',True)]:
  ip=40 if error else 36;fl=48 if error else 44
  c += [label+':','pushad','push ds','mov ax,16','mov ds,ax','cld',f'mov edi,[{MAIL+16}]',f'mov dword ptr [edi],{number}',f'mov eax,[esp+{ip}]',f'sub eax,[{MAIL+36}]','mov [edi+4],eax',f'mov eax,[esp+{fl}]','mov [edi+8],eax','mov eax,cr2','mov [edi+12],eax','mov eax,[esp+36]'if error else'xor eax,eax','mov [edi+16],eax','mov eax,dr6','mov [edi+20],eax']
  c += record_gprs(error=error)
  c += [f'add dword ptr [{MAIL+16}],80',f'inc dword ptr [{MAIL+20}]',f'cmp dword ptr [{MAIL+20}],8','ja fatal','xor eax,eax','mov dr6,eax','mov dr7,eax']
  if number==1:
   c += [f'mov eax,[esp+{ip}]',f'cmp eax,[{MAIL+24}]','jb keep_tf',f'and dword ptr [esp+{fl}],0xfffffeff','keep_tf:',f'cmp dword ptr [{MAIL+8}],10','jne debug_exit',f'cmp dword ptr [esp+{ip}],{CODE+2}','jne debug_exit',f'and dword ptr [{PTECODE}],0xfffffffe',f'mov eax,{PD}','mov cr3,eax','debug_exit:']
  elif number==3:c += [f'cmp dword ptr [{MAIL+8}],11','jne fatal',f'mov dword ptr [esp+{ip}],{CODE+32}']
  elif number==14:c += [f'cmp dword ptr [{MAIL+8}],11','je fatal',f'or dword ptr [{PTECODE}],1',f'or dword ptr [{PTEDATA}],1',f'or dword ptr [{PTECROSS}],1',f'mov eax,{PD}','mov cr3,eax']
  elif number==13:c += [f'mov dword ptr [{GDT+24}],0x0000ffff',f'mov dword ptr [{GDT+28}],0x00cf9200']
  elif number==12:c += [f'mov dword ptr [{GDT+32}],0x0000ffff',f'mov dword ptr [{GDT+36}],0x00cf9200','mov ax,32','mov ss,ax']
  c += ['pop ds','popad']+(['add esp,4']if error else[])+['iretd']
 c += ['fatal:','mov ax,16','mov ds,ax',f'mov dword ptr [{MAIL+4}],2','mov eax,cr2',f'mov [{MAIL+84}],eax','cli','hlt','jmp fatal','gdtr:','.word 39',f'.long {GDT}','idtr:','.word 2047',f'.long {IDT}']
 # Keystone inserts 66 on segment-register PUSH/POP in USE32. Use documented
 # native opcodes so these records really reserve a four-byte stack slot.
 c=[('.byte 0x1e'if x=='push ds'else'.byte 0x1f'if x=='pop ds'else x)for x in c]
 machine=bytes(K32.asm('; '.join(c),addr=MAIN)[0]);assert len(machine)<0x20000
 payload=bytearray(GDT+40-BASE);payload[MODULE-BASE:MODULE-BASE+len(driver)]=driver;payload[MAIN-BASE:MAIN-BASE+len(machine)]=machine
 gdt=bytes(8)+descriptor(0xfffff,0x9a,True)+descriptor(0xfffff,0x92,True)+descriptor(0xfff)+descriptor(0x9ffff);payload[GDT-BASE:GDT-BASE+len(gdt)]=gdt
 (D/'payload.bin').write_bytes(payload);(D/'assembly.txt').write_text(';\n'.join(c));(D/'manifest.json').write_text(json.dumps({'cases':cases,'driver':r,'code_bytes':len(machine),'payload_sha256':hashlib.sha256(payload).hexdigest(),'MAIL':MAIL,'record_fields':['vector','EIP-relative','EFLAGS','CR2','error','DR6','EAX','ECX','EDX','EBX','ESP','EBP','ESI','EDI','CS','SS','DS','ES','FS','GS'],'scope':'Actual protected-mode IDT handlers, TF/execute/data breakpoints, operand/fetch PF, GP/SS and transparent retry; actual SMC initializer on four CPUs, native text readonly with CR0.WP on 486+.'},indent=2));print('Protected payload',len(machine),'bytes;',len(cases),'cases',flush=True)
def record_gprs(error=False,final=False):
 c=[]
 for offset,source in[(24,32),(28,28),(32,24),(36,20),(44,12),(48,8),(52,4)]:c += [f'mov eax,[esp+{source}]',f'mov [edi+{offset}],eax']
 c += ['mov eax,[esp+16]',f'add eax,{4 if final else 16 if error else 12}','mov [edi+40],eax']
 if final:c += ['xor eax,eax','mov ax,cs','mov [edi+56],eax']
 else:c += [f'mov eax,[esp+{44 if error else 40}]','mov [edi+56],eax']
 for offset,reg in[(60,'ss'),(68,'es'),(72,'fs'),(76,'gs')]:c += ['xor eax,eax',f'mov ax,{reg}',f'mov [edi+{offset}],eax']
 c += ['movzx eax,word ptr [esp]','mov [edi+64],eax'];return c
def run(cpu):
 family,hz,multi,machine=PROFILES[cpu];case=D/cpu;assert not(case/'results.json').exists(),'Preserve earlier run';case.mkdir(exist_ok=True);payload=(D/'payload.bin').read_bytes();sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0')
 source=(P/'r6/source/win9x-r6-microbench.py').read_text();a=source.index('drive=0x7de0');z=source.index("src=R/'win98fe",a);namespace={'case':case,'payload':payload,'sectors':sectors,'MAIN':MAIN,'K16':K16,'struct':struct};exec(compile(source[a:z],'retained-hidden-floppy-loader','exec'),namespace)
 if cpu=='386':
  src=R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7'
  if not(case/'nvr').exists():shutil.copytree(src/'nvr',case/'nvr')
  nv=case/'nvr/asus386.nvr';cm=bytearray(nv.read_bytes());cm[0x12]=cm[0x19]=cm[0x1a]=0;cm[0x2e:0x30]=(sum(cm[0x10:0x2e])&65535).to_bytes(2,'big');nv.write_bytes(cm)
 cfg=f'[General]\nconfirm_exit = 0\nsound_gain = -100\nvid_renderer = qt_software\n[Machine]\ncpu_family = {family}\ncpu_speed = {hz}\ncpu_multi = {multi}\ncpu_use_dynarec = 0\nfpu_type = {"387"if cpu=="386"else"internal"}\nmachine = {machine}\nmem_size = 32768\ntime_sync = disabled\n[Video]\ngfxcard = vga\n[Input devices]\nkeyboard_type = keyboard_ps2\nmouse_type = none\n[Storage controllers]\nhdc_1 = none\n[Floppy and CD-ROM drives]\nfdd_01_type = 35_2hd\nfdd_01_fn = micro.img\nfdd_02_type = none\n';(case/'86box.cfg').write_text(cfg)
 vm=types.ModuleType('vm');vm.__file__=str(R/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')");exec(compile(s,vm.__file__,'exec'),vm.__dict__);vm.launch(case,visible=False);client=vm.Client(case);meta=json.loads((D/'manifest.json').read_text());result=None
 try:
  info=client.command('info')
  for n in range(240):
   client.command('step 500');head=bytes.fromhex(client.command(f'memr {MAIL} 88 bus 1')['data'])
   if head[:4]==bytes.fromhex('57455838')and int.from_bytes(head[4:8],'little'):
    raw=bytes.fromhex(client.command(f'memr {MAIL} {0x8000} bus 1')['data']);result={'cpu':cpu,'info':info,'status':int.from_bytes(head[4:8],'little'),'AC_writable':bool(int.from_bytes(head[80:84],'little')),'fatal_CR2':int.from_bytes(head[84:88],'little'),'cases':[]}
    for c in meta['cases']:
     count=int.from_bytes(raw[c['counter']-MAIL:c['counter']-MAIL+4],'little');assert count<=8
     events=[list(struct.unpack_from('<20I',raw,c['buffer']-MAIL+j*80))for j in range(count)];final=list(struct.unpack_from('<20I',raw,c['final']-MAIL));sites=list(struct.unpack_from('<2I',raw,c['final']-MAIL+0x80));pte=list(struct.unpack_from('<3I',raw,c['final']-MAIL+0x90));result['cases'].append({**c,'events':events,'final_state':final,'site_dwords':sites,'data_PTE_module_PTE_CR0':pte})
    if result['status']!=1:result['failure_registers']=client.command('regs');result['failure_mailbox']=[hex(x)for x in struct.unpack('<22I',head)]
    result.update(host_window_visible=False,emulator_sha256=hashlib.sha256((R/'86box-eisa-master-local/app/86Box-EISA-master.exe').read_bytes()).hexdigest());(case/'results.json').write_text(json.dumps(result,indent=2));print(cpu,'status',result['status'],'events',[len(c['events'])for c in result['cases']],flush=True);break
   if n>=20 and n%20==0:client.command('key down 0x3b');client.command('key up 0x3b')
   if n%40==0:print(cpu,'emulated ms',(n+1)*500,flush=True)
  if result is None:client.command('screenshot '+str(case/'failure.png'));raise RuntimeError('Protected exception test did not finish')
  assert result['status']==1,result['fatal_CR2']
 finally:
  try:client.command('quit')
  except Exception:pass
  client.close()
if __name__=='__main__':
 if len(sys.argv)>2:D=O/('protected-lab-'+sys.argv[2]);D.mkdir(exist_ok=True)
 if len(sys.argv)==1 or sys.argv[1]=='build':build()
 else:run(sys.argv[1])
