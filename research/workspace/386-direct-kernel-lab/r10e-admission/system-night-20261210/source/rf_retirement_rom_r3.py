"""Prepared RF/debugger model control. Never launches from __main__. No Windows media."""
from pathlib import Path
import sys,json,struct,hashlib,secrets,types,shutil,time,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(D/'xp486-cpuid/tools/python'),str(D/'nt4-386-audit/tools/python'),str(N.parent/'source')]
from resources import require,sample
import keystone,capstone
K32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);K16=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
PROFILES={'386':('am386dx',40000000,1,'asus386'),'dx2':('i486dx2',66666666,2,'486sp3c'),
 'dx4':('idx4',100000000,3,'486sp3c'),'am5x86':('am5x86',133333333,4,'486sp3c'),'am5x86_160':('am5x86',160000000,4,'486sp3c')}
BASE=0x10000;CODE=0x11000;HANDLER=0x12000;FATAL=0x12100;SETUP=0x12200;IDT=0x13000;IDTR=0x14000;STUBS=0x15000;MAIN=0x50000;MAIL=0x70000
EXE=P/'r10e-admission/integration-round2/emulator-guid-bind/app/86Box-win9x-profiler.exe'
EXE_SHA='e8396f3342d5e0faab8b8ebdc785ae268790edc62e5202485a8ebbad43d2b7db'
VMCTL=D/'86box-eisa-master-local/vmctl.py';VMCTL_SHA='5177476e9bb99f7a7aeb3f905c1e018c8b011f5ab0295d3680ce6dfc0ba28b21'

def build():
 uid=secrets.token_bytes(16);image=bytearray(MAIN-BASE+4096);parts=[]
 def put(address,asm,label):
  b=bytes(K32.asm('; '.join(asm),addr=address)[0]);image[address-BASE:address-BASE+len(b)]=b;parts.append(dict(label=label,address=address,bytes=len(b),SHA256=hashlib.sha256(b).hexdigest(),assembly=asm));return b
 body=put(CODE,['mov eax,0x13579bdf','ret'],'tested_MOV_and_RET');assert len(body)==6
 handler=['pushad',f'mov edi,[{MAIL+8}]','shl edi,5',f'add edi,{MAIL+0x100}','inc dword ptr [edi]',
  'mov eax,[esp+32]','mov [edi+4],eax','mov eax,[esp+40]','mov [edi+8],eax','mov eax,dr6','mov [edi+12],eax',
  'mov eax,[esp+28]','mov [edi+20],eax','mov eax,[esp+12]','mov [edi+24],eax',
  'xor eax,eax','mov dr7,eax','mov dr6,eax','popad','iretd']
 assert len(put(HANDLER,handler,'DB_handler'))<0x100
 put(FATAL,[f'mov dword ptr [{MAIL+12}],1','pop eax',f'mov [{MAIL+0x20}],eax','fatal_halt:','cli','hlt','jmp fatal_halt'],'unexpected_exception')
 put(SETUP,['push eax','push 8',f'push {CODE}','iretd'],'seed_RF_with_IRETD')
 for vector in range(256):
  target=HANDLER if vector==1 else STUBS+16*(vector if vector<32 else 31)
  struct.pack_into('<HHBBH',image,IDT-BASE+vector*8,target&65535,8,0,0x8e,target>>16)
 for vector in range(32):
  stub=put(STUBS+16*vector,[f'push {vector}',f'jmp {FATAL}'],'fatal_vector_'+str(vector));assert len(stub)<=16
 struct.pack_into('<HI',image,IDTR-BASE,2047,IDT)
 main=['cli','mov ax,16','mov ds,ax','mov es,ax','mov fs,ax','mov gs,ax','mov ss,ax','mov esp,0x90000','cld',
  'mov al,0xff','out 0x21,al','out 0xa1,al',f'lidt [{IDTR}]',f'mov dword ptr [{MAIL}],0x31564652',
  f'mov dword ptr [{MAIL+4}],0',f'mov dword ptr [{MAIL+12}],0',f'mov edi,{MAIL+0x100}','mov ecx,32','xor eax,eax','rep stosd']
 for j,v in enumerate(struct.unpack('<4I',uid)):main.append(f'mov dword ptr [{MAIL+16+j*4}],{v}')
 cases=[(0,0,1),(1,0,0),(0,5,1),(1,5,1)]
 for index,(seed,offset,expected) in enumerate(cases):
  main += [f'mov dword ptr [{MAIL+8}],{index}','xor eax,eax','mov dr7,eax','mov dr6,eax',
   f'mov eax,{CODE+offset}','mov dr0,eax','mov eax,0x401','mov dr7,eax',f'mov eax,{2+(seed<<16)}',
   f'call {SETUP}','xor eax,eax','mov dr7,eax',f'mov dword ptr [{MAIL+0x100+index*32+16}],1']
 main += [f'mov dword ptr [{MAIL+4}],1','finished:','cli','hlt','jmp finished']
 mc=put(MAIN,main,'main_control');image=image[:MAIN-BASE+len(mc)]
 regions=[(p['label'],p['address'],p['address']+p['bytes']) for p in parts]+[('IDT',IDT,IDT+2048),('IDTR',IDTR,IDTR+6)]
 assert not [(a,b) for j,a in enumerate(regions) for b in regions[j+1:] if max(a[1],b[1])<min(a[2],b[2])]
 plan=dict(UID=uid.hex(),cases=[dict(seed_RF=seed,breakpoint_offset=offset,expected_DB_count=expected) for seed,offset,expected in cases],
  parts=parts,regions=regions,payload_bytes=len(image),no_overlap=True,not_a_timing_measurement=True,
  expected_contract='Counts [1,0,1,1]: RF suppresses an instruction breakpoint only until the first regular instruction completes. #DB fault frames carry RF=1; DR6 B0 set, BS clear.',
  interpretation='If seed/breakpoint controls pass but the last count is0, the model retained RF across MOV. This is an emulator/instrument result, not Windows failure or CPU-patch admission.')
 return bytes(image),plan

def run_native(cpu,owned_guard,guard):
 assert owned_guard is not None;guard.assert_host_vm_available();require('RF-retirement-ROM-'+cpu,8_000_000)
 case=N/'RF-retirement-ROM-r1'/cpu;assert not case.exists();payload,plan=build();case.mkdir(parents=True)
 sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0')
 source=(P/'r6/source/win9x-r6-microbench.py').read_text();a=source.index('drive=0x7de0');z=source.index("src=R/'win98fe",a)
 loader=source[a:z].replace("boot[510:512]=b'\\x55\\xaa'","boot[0x1b8:0x1c0]=bytes.fromhex('ffff0000019a0000');struct.pack_into('<H',boot,0x1c0,31);boot[510:512]=b'\\x55\\xaa'")
 exec(compile(loader,'same-qualified-bare-ROM-loader','exec'),dict(case=case,payload=payload,sectors=sectors,MAIN=MAIN,K16=K16,struct=struct))
 (case/'protocol.json').write_text(json.dumps(plan,indent=2));family,hz,multi,board=PROFILES[cpu]
 if cpu=='386':
  src=D/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7';shutil.copytree(src/'nvr',case/'nvr');p=case/'nvr/asus386.nvr';b=bytearray(p.read_bytes());b[0x12]=b[0x19]=b[0x1a]=0;b[0x2e:0x30]=(sum(b[0x10:0x2e])&65535).to_bytes(2,'big');p.write_bytes(b)
 cfg=f'[General]\nconfirm_exit = 0\nsound_gain = -100\nvid_renderer = qt_software\n[Machine]\ncpu_family = {family}\ncpu_speed = {hz}\ncpu_multi = {multi}\ncpu_use_dynarec = 0\ncpu_debug_regs_486 = 1\nfpu_type = {"387" if cpu=="386" else "internal"}\nmachine = {board}\nmem_size = 32768\ntime_sync = disabled\n[Video]\ngfxcard = vga\n[Input devices]\nkeyboard_type = keyboard_ps2\nmouse_type = none\n[Storage controllers]\nhdc_1 = none\n[Floppy and CD-ROM drives]\nfdd_01_type = 35_2hd\nfdd_01_fn = micro.img\nfdd_02_type = none\n'
 (case/'86box.cfg').write_text(cfg);assert hashlib.sha256(EXE.read_bytes()).hexdigest()==EXE_SHA
 text=VMCTL.read_text();assert hashlib.sha256(text.encode()).hexdigest()==VMCTL_SHA
 text=text.replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS').replace("exe=R/'app/86Box-EISA-master.exe'","exe=Path("+repr(str(EXE))+")")
 vm=types.ModuleType('rf_rom_vm');vm.__file__=str(VMCTL);exec(compile(text,str(VMCTL),'exec'),vm.__dict__);vm.launch(case,False);client=vm.Client(case)
 try:
  initial_info=client.command('info');assert abs(initial_info['cpu_hz']-hz)<2,initial_info
  result=None
  for tick in range(80):
   client.command('step 500');b=bytes.fromhex(client.command(f'memr {MAIL} 384 bus 1')['data'])
   if b[:4]==b'RFV1' and b[16:32].hex()==plan['UID'] and (struct.unpack_from('<I',b,4)[0] or struct.unpack_from('<I',b,12)[0]):
    records=[struct.unpack_from('<8I',b,0x100+j*32) for j in range(4)];counts=[r[0] for r in records]
    good=struct.unpack_from('<I',b,12)[0]==0 and counts==[1,0,1,1] and all(r[4]==1 for r in records)
    for j,r in enumerate(records):
     if r[0]:good=good and r[1]==CODE+plan['cases'][j]['breakpoint_offset'] and bool(r[2]&0x10000) and bool(r[3]&1) and not bool(r[3]&0x4000)
    info=client.command('info');epoch_ok=(info['hard_resets']==1 and info['soft_resets']==0)
    good=good and epoch_ok
    result=dict(reset_epoch_valid=epoch_ok,UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),cpu=cpu,UID=plan['UID'],records=records,counts=counts,
     expected_contract_passed=bool(good),fatal=struct.unpack_from('<I',b,12)[0],regs=client.command('regs'),info=client.command('info'),
     emulator_SHA256=EXE_SHA,host_window_visible=False,no_Windows_media=True,classification='Native model diagnostic, never a Windows failure or patch admission')
    (case/'results.json').write_text(json.dumps(result,indent=2));break
   if tick>=20 and tick%20==0:client.command('key down 0x3b');client.command('key up 0x3b')
  if result is None:(case/'pending.json').write_text(json.dumps(dict(classification='ROM/instrument timeout',regs=client.command('regs'))))
 finally:
  try:client.command('quit')
  except Exception:pass
  client.close();sample('RF-retirement-ROM-closed-'+cpu,True)
 return result

if __name__=='__main__':
 payload,plan=build();p=N/'RF-retirement-ROM-preparation-r3.json';assert not p.exists()
 p.write_text(json.dumps(dict(plan=plan,payload_SHA256=hashlib.sha256(payload).hexdigest(),source_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
  VM_or_images_created=False,launch_rule='Only after sole coordinator24240 exits, original guard acquired and closing budget checked. Do not modify active emulator or old proofs.'),indent=2))
 print(json.dumps(dict(payload_bytes=len(payload),cases=4,no_overlap=True,VM_started=False)))
