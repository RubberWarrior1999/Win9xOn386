"""Hidden PIT calibration, same-length LEA pairs. No OS files are changed."""
from pathlib import Path
import sys,json,struct,shutil,hashlib,types,statistics
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx/lea67/timing';O.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(R/'nt4-386-audit/tools/python'));import keystone
K32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);K16=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
PROFILES={'386':('am386dx',40000000,1,'asus386'),'dx2':('i486dx2',66666666,2,'486sp3c'),'dx4':('idx4',100000000,3,'486sp3c'),'am5x86':('am5x86',133333333,4,'486sp3c')}
PAIRS=[('BX+SI','66678d00','668d0433',0x89ab0000),('BX','66678d07','668d4300',0x89abffff),('BP+SI','66678d02','668d042e',0x89abffff),('BX+SI+disp8','66678d407f','668d44337f',0x89ab007f)]
BASE=0x10000;MAIN=0x50000;MAIL=0x60000;ITERATIONS=1000
WIDE=False
CUSTOM_SCOPE=None
CUSTOM_COSTS={}

def run(cpu):
 family,hz,multi,motherboard=PROFILES[cpu];case=O/cpu;assert not(case/'results.json').exists(),'Preserve earlier run';case.mkdir(exist_ok=True)
 image=bytearray(4096);tests=[]
 for k,(name,old,new,expected)in enumerate(PAIRS):
  for v,raw in enumerate([old,new]):
   at=0x100+k*0x80+v*0x40;code=bytes.fromhex(raw)+b'\xc3';image[at:at+len(code)]=code
  tests.append({'name':name,'old_bytes':old,'new_bytes':new,'expected_eax':expected,'old_PIT_ticks':[],'new_PIT_ticks':[]})
 code=['cli','mov ax,16','mov ds,ax','mov es,ax','mov fs,ax','mov gs,ax','mov ss,ax','mov esp,0x90000','cld','mov al,0xff','out 0x21,al','out 0xa1,al',f'mov dword ptr [{MAIL}],0x3841454c',f'mov dword ptr [{MAIL+4}],0']
 slots=[]
 for k,(_,old,new,expected)in enumerate(PAIRS):
  # Alternate A/B, reverse order on each next pair of trials.
  for trial in range(16):
   for variant in ([0,1]if trial%2==0 else[1,0]):
    index=len(slots);slots.append((k,variant));head=BASE+0x100+k*0x80+variant*0x40;label='repeat_'+str(index)
    code += [f'mov edi,{ITERATIONS}','in al,0x61','and al,0xfc','out 0x61,al','mov al,0xb0','out 0x43,al','mov al,0xff','out 0x42,al','out 0x42,al','in al,0x61','or al,1','out 0x61,al',label+':','mov eax,0x89abcdef',('mov ebx,0xff00'if WIDE else'mov ebx,0x1234ffff'),('mov esi,0x80'if WIDE else'mov esi,0x87650001'),('mov ebp,0x23'if WIDE else'mov ebp,0x1337fffe'),f'call {head}','dec edi',f'jnz {label}',f'cmp eax,{expected}','jne bad','mov al,0x80','out 0x43,al','in al,0x42','mov dl,al','in al,0x42','mov dh,al','movzx eax,dx','mov ecx,65535','sub ecx,eax',f'mov dword ptr [{MAIL+32+index*4}],ecx']
 code += [f'mov dword ptr [{MAIL+4}],1','finished:','cli','hlt','jmp finished','bad:',f'mov dword ptr [{MAIL+4}],2','cli','hlt','jmp bad']
 machinecode=bytes(K32.asm('; '.join(code),addr=MAIN)[0]);payload=image.ljust(MAIN-BASE,b'\0')+machinecode;sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0')
 source=(P/'r6/source/win9x-r6-microbench.py').read_text();a=source.index('drive=0x7de0');z=source.index("src=R/'win98fe",a);ns={'case':case,'payload':payload,'sectors':sectors,'MAIN':MAIN,'K16':K16,'struct':struct};exec(compile(source[a:z],'reviewed-hidden-floppy-loader','exec'),ns)
 (case/'payload.bin').write_bytes(payload);(case/'assembly.txt').write_text(';\n'.join(code))
 if cpu=='386':
  src=R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7'
  if not(case/'nvr').exists():shutil.copytree(src/'nvr',case/'nvr')
  path=case/'nvr/asus386.nvr';cm=bytearray(path.read_bytes());cm[0x12]=cm[0x19]=cm[0x1a]=0;cm[0x2e:0x30]=(sum(cm[0x10:0x2e])&65535).to_bytes(2,'big');path.write_bytes(cm)
 cfg=f'[General]\nconfirm_exit = 0\nsound_gain = -100\nvid_renderer = qt_software\n[Machine]\ncpu_family = {family}\ncpu_speed = {hz}\ncpu_multi = {multi}\ncpu_use_dynarec = 0\nfpu_type = {"387"if cpu=="386"else"internal"}\nmachine = {motherboard}\nmem_size = 32768\ntime_sync = disabled\n[Video]\ngfxcard = vga\n[Input devices]\nkeyboard_type = keyboard_ps2\nmouse_type = none\n[Storage controllers]\nhdc_1 = none\n[Floppy and CD-ROM drives]\nfdd_01_type = 35_2hd\nfdd_01_fn = micro.img\nfdd_02_type = none\n';(case/'86box.cfg').write_text(cfg)
 vm=types.ModuleType('vm');vm.__file__=str(R/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')");exec(compile(s,vm.__file__,'exec'),vm.__dict__);vm.launch(case,visible=False);client=vm.Client(case)
 try:
  info=client.command('info');assert abs(info['cpu_hz']-hz)<2
  result=None
  for n in range(240):
   client.command('step 500');raw=bytes.fromhex(client.command(f'memr {MAIL} {32+len(slots)*4} bus 1')['data'])
   if raw[:4]==b'LEA8'and int.from_bytes(raw[4:8],'little'):
    assert int.from_bytes(raw[4:8],'little')==1,'Full EAX result mismatch'
    ticks=struct.unpack_from('<'+str(len(slots))+'I',raw,32);assert all(0<x<65535 for x in ticks)
    for(k,v),t in zip(slots,ticks):tests[k]['new_PIT_ticks'if v else'old_PIT_ticks'].append(t)
    for t in tests:
     old=statistics.median(t['old_PIT_ticks']);new=statistics.median(t['new_PIT_ticks']);t.update(old_median=old,new_median=new,PIT_ticks_saved=old-new,harness_percent_reduction=100*(old-new)/old,approx_interpreter_cycles_saved_per_call=(old-new)*hz/1193182/ITERATIONS,Intel_80386_documented_LEA_execution_cycles={'old':2,'new':2,'prefix_fetch_decode_and_SIB_total_not_claimed_from_this_table':True})
    for t in tests:
     if t['name']in CUSTOM_COSTS:t['Intel_80386_documented_LEA_execution_cycles']=CUSTOM_COSTS[t['name']]
    result={'cpu':cpu,'info':info,'tests':tests,'iterations_per_sample':ITERATIONS,'samples_per_variant':16,'order':'alternating AB/BA','host_window_visible':False,'emulator_sha256':hashlib.sha256((R/'86box-eisa-master-local/app/86Box-EISA-master.exe').read_bytes()).hexdigest(),'scope':CUSTOM_SCOPE or ('Bare-metal protected USE32, paging disabled, interrupts masked, identical call/RET/input/loop overhead. Destination32 inputs satisfy explicit nonnegative bounded-sum preconditions; no per-operation selector.'if WIDE else'Bare-metal protected USE32, paging disabled, interrupts masked, identical call/RET/input/loop overhead, destination16 with nonzero upper source halves and wraparound.')+' PIT measures 86Box interpreter, not physical CPU and not Windows throughput.'};(case/'results.json').write_text(json.dumps(result,indent=2));print(cpu,[(x['name'],x['old_median'],x['new_median'])for x in tests],flush=True);break
   if n>=20 and n%20==0:client.command('key down 0x3b');client.command('key up 0x3b')
   if n%40==0:print(cpu,'LEA emulated ms',(n+1)*500,flush=True)
  assert result is not None,'Timing did not finish'
 finally:
  try:client.command('quit')
  except Exception:pass
  client.close()

if __name__=='__main__':
 if len(sys.argv)>2 and sys.argv[2]=='wide':
  WIDE=True;O=O.parent/'timing32';O.mkdir(exist_ok=True)
  PAIRS=[(name,old.replace('66','',1),new.replace('66','',1),expected)for(name,old,new,_),expected in zip(PAIRS,[0xff80,0xff00,0xa3,0xffff])]
 run(sys.argv[1])
