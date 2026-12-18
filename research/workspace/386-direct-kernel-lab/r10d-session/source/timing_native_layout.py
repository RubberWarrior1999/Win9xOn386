"""Same-address PIT tests: A/A, ABBA/BAAB, unrolling, capture after timed work.

Measures emulator model costs, never Windows throughput or physical silicon.
"""
from pathlib import Path
import sys,json,struct,hashlib,types,shutil,statistics
from resources import require,sample
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r10d-session'
sys.path.insert(0,str(R/'nt4-386-audit/tools/python'));import keystone
K32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);K16=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
PROFILES={'386':('am386dx',40000000,1,'asus386'),'dx2':('i486dx2',66666666,2,'486sp3c'),'dx4':('idx4',100000000,3,'486sp3c'),'am5x86':('am5x86',133333333,4,'486sp3c'),'am5x86_160':('am5x86',160000000,4,'486sp3c')}
PAIRS=[('AA_2194', 16, '668bf06681e6000000e06681fe000000c0', '668bf06681e6000000e06681fe000000c0'), ('2194_compact16', 16, '668bf06681e6000000e06681fe000000c0', '66be000000e06621c66681fe000000c0'), ('2194_exact17_C7', 16, '668bf06681e6000000e06681fe000000c0', '66c7c6000000e06621c66681fe000000c0'), ('AA_NEG_09C3', 16, 'f7d86bc00603f0', 'f7d86bc00603f0'), ('NEG_compact_minus6', 16, 'f7d86bc00603f0', '6bc0fa03f0'), ('NEG_fast_ADD_LEA', 16, 'f7d86bc00603f0', 'f7d801c0678d044003f0')]
BASE=0x10000;MAIN=0x30000;MAIL=0x70000;COUNT=0x71000;DEST=0x11000;ITER=256
INPUTS=['mov eax,0x89abcdef','mov esi,0x80000','mov edi,0x82003','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov ebx,0x1234ffff','mov ebp,0x1337fffe']
def invoke(mode,target):
 return [f'call {target}'] if mode==32 else ['.byte '+','.join(hex(x) for x in b'\x9a'+struct.pack('<IH',target-BASE,24))]
def run(cpu):
 require('timing-ROM-'+cpu,8_000_000);family,hz,multi,board=PROFILES[cpu];case=O/'timing-native-layout'/cpu;assert not case.exists();case.mkdir(parents=True)
 image=bytearray(MAIL-BASE);functions={};at=0x4000
 for k,(name,mode,old,new) in enumerate(PAIRS):
  target=DEST+(3 if "NEG" in name else 0)
  asm=K32 if mode==32 else K16
  for unroll in [1,4,16]:
   for variant,raw in enumerate([old,new]):
    # Exact same initializer in both variants; no result capture in this body.
    body=bytes.fromhex(raw)+(b'\xc3' if mode==32 else b'\x66\xcb')
    functions[k,unroll,variant]=(BASE+at,len(body));image[at:at+len(body)]=body;at=(at+len(body)+15)&~15
 assert at<MAIN-BASE
 code=['cli','mov ax,16','mov ds,ax','mov es,ax','mov fs,ax','mov gs,ax','mov ss,ax','mov esp,0x90000','cld','mov al,0xff','out 0x21,al','out 0xa1,al','mov dword ptr [0x80000],0x89abcdef',f'mov dword ptr [{MAIL}],0x44543052',f'mov dword ptr [{MAIL+4}],0'];slots=[]
 for k,(name,mode,old,new) in enumerate(PAIRS):
  target=DEST+(3 if "NEG" in name else 0)
  for unroll in [1,4,16]:
   # ABBA followed by BAAB, twice. Every result and outlier is retained.
   order=[0,1,1,0,1,0,0,1]*2
   for trial,variant in enumerate(order):
    idx=len(slots);slots.append({'case':name,'mode':mode,'unroll':unroll,'body_address':target,'body_alignment_mod16':target&15,'trial':trial,'variant':variant});source,n=functions[k,unroll,variant];label=f'repeat_{idx}'
    code+=['cld',f'mov esi,{source}',f'mov edi,{target}',f'mov ecx,{n}','rep movsb byte ptr es:[edi], byte ptr [esi]',f'mov dword ptr [{COUNT}],{ITER}','std']+(INPUTS+invoke(mode,target))*2+['in al,0x61','and al,0xfc','out 0x61,al','mov al,0xb0','out 0x43,al','mov al,0xff','out 0x42,al','out 0x42,al','in al,0x61','or al,1','out 0x61,al',label+':']
    code+=(INPUTS+invoke(mode,target))*unroll
    code += [f'dec dword ptr [{COUNT}]',f'jnz {label}',
     # Stop/latch before any state capture, correctness comparison or mailbox store.
     'mov al,0x80','out 0x43,al','in al,0x42','mov dl,al','in al,0x42','mov dh,al','movzx eax,dx','mov ecx,65535','sub ecx,eax',f'mov dword ptr [{MAIL+32+idx*4}],ecx',f'mov dword ptr [{MAIL+8}],{idx+1}']
 code += [f'mov dword ptr [{MAIL+4}],1','finished:','cli','hlt','jmp finished']
 machinecode=bytes(K32.asm('; '.join(code),addr=MAIN)[0]);assert MAIN+len(machinecode)<MAIL;image[MAIN-BASE:MAIN-BASE+len(machinecode)]=machinecode;assert image[MAIN-BASE:MAIN-BASE+len(machinecode)]==machinecode;payload=bytes(image[:MAIN-BASE+len(machinecode)]);sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0')
 source=(P/'r6/source/win9x-r6-microbench.py').read_text();a=source.index('drive=0x7de0');z=source.index("src=R/'win98fe",a)
 loader=source[a:z].replace("boot[510:512]=b'\\x55\\xaa'","boot[0x1b8:0x1c0]=bytes.fromhex('ffff0000019a0000');struct.pack_into('<H',boot,0x1c0,31);boot[510:512]=b'\\x55\\xaa'")
 ns={'case':case,'payload':payload,'sectors':sectors,'MAIN':MAIN,'K16':K16,'struct':struct};exec(compile(loader,'private-ROM-loader','exec'),ns)
 (case/'assembly.txt').write_text(';\n'.join(code));(case/'protocol.json').write_text(json.dumps({'slots':slots,'pairs':PAIRS,'iterations_per_sample':ITER,'same_execution_address_by_case':{name:DEST+(3 if 'NEG' in name else 0) for name,mode,old,new in PAIRS},'register_preparation':'USE32 caller, outside actual USE16 body; identical in both variants','body_result_capture_inside_timed_loop':False,'PIT_latch_immediately_after_loop':True,'data_inputs_reset_each_unrolled_body':True,'DF':1,'AA_control':True,'warmup_calls_after_code_copy_before_timer':2,'alignment':'DIBENG2194 body mod16=0; NEG09C3 body mod16=3; no executed padding','order':'ABBA BAAB ABBA BAAB','unrolls':[1,4,16],'whole_system_prior_state_equivalent':False,'emulator_not_hardware':True,'no_Windows_speedup_claim':True},indent=2))
 if cpu=='386':
  src=R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7';shutil.copytree(src/'nvr',case/'nvr');path=case/'nvr/asus386.nvr';cm=bytearray(path.read_bytes());cm[0x12]=cm[0x19]=cm[0x1a]=0;cm[0x2e:0x30]=(sum(cm[0x10:0x2e])&65535).to_bytes(2,'big');path.write_bytes(cm)
 cfg=f'[General]\nconfirm_exit = 0\nsound_gain = -100\nvid_renderer = qt_software\n[Machine]\ncpu_family = {family}\ncpu_speed = {hz}\ncpu_multi = {multi}\ncpu_use_dynarec = 0\nfpu_type = {"387" if cpu=="386" else "internal"}\nmachine = {board}\nmem_size = 32768\ntime_sync = disabled\n[Video]\ngfxcard = vga\n[Input devices]\nkeyboard_type = keyboard_ps2\nmouse_type = none\n[Storage controllers]\nhdc_1 = none\n[Floppy and CD-ROM drives]\nfdd_01_type = 35_2hd\nfdd_01_fn = micro.img\nfdd_02_type = none\n';(case/'86box.cfg').write_text(cfg)
 vm=types.ModuleType('vm');vm.__file__=str(R/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS');exec(compile(s,vm.__file__,'exec'),vm.__dict__);vm.launch(case,False);client=vm.Client(case)
 try:
  info=client.command('info');assert abs(info['cpu_hz']-hz)<2;result=None
  for n in range(240):
   client.command('step 500');raw=bytes.fromhex(client.command(f'memr {MAIL} {32+len(slots)*4} bus 1')['data'])
   if raw[:4]==b'R0TD' and int.from_bytes(raw[4:8],'little')==1:
    ticks=struct.unpack_from('<'+'I'*len(slots),raw,32);assert all(0<t<65535 for t in ticks);rows=[dict(x,PIT_ticks=t) for x,t in zip(slots,ticks)];summary=[]
    for name,mode,old,new in PAIRS:
     for u in [1,4,16]:
      aa=[x['PIT_ticks'] for x in rows if x['case']==name and x['unroll']==u and x['variant']==0];bb=[x['PIT_ticks'] for x in rows if x['case']==name and x['unroll']==u and x['variant']==1];delta=statistics.median(aa)-statistics.median(bb);summary.append({'case':name,'mode':mode,'unroll':u,'old_median_ticks':statistics.median(aa),'new_median_ticks':statistics.median(bb),'cycles_saved_per_operation':delta*hz/1193182/ITER/u,'old_range':[min(aa),max(aa)],'new_range':[min(bb),max(bb)]})
    result={'cpu':cpu,'info':info,'rows':rows,'summary':summary,'capture_separate':True,'all_outliers_retained':True,'model_only':True,'host_window_visible':False};(case/'results.json').write_text(json.dumps(result,indent=2));print(cpu,[(x['case'],x['unroll'],round(x['cycles_saved_per_operation'],4)) for x in summary],flush=True);break
   if n>=20 and n%20==0:client.command('key down 0x3b');client.command('key up 0x3b')
   if n%40==0:print(cpu,'timing emulated ms',(n+1)*500,'completed samples',int.from_bytes(raw[8:12],'little'),flush=True)
  if result is None:(case/'pending.json').write_text(json.dumps({'result':'pending_ROM_or_instrument_timeout_not_Windows_failure','info':client.command('info'),'regs':client.command('regs')}))
 finally:
  try:client.command('quit')
  except Exception:pass
  client.close();sample('ROM-closed-'+cpu,scan=True)
if __name__=='__main__':run(sys.argv[1])
