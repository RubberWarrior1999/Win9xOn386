"""PIT A/A and ABBA/BAAB with both body and caller at identical addresses.

Register preparation and calls are identical between variants. Captures and
validation are outside the timed loop. Body alignment matches native NE sites.
"""
from pathlib import Path
import sys,json,struct,hashlib,types,shutil,statistics
R=Path('C:\\Users\\user\\Downloads');P=R/'386-direct-kernel-lab';O=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10e-admission\\system-night-20261210')
sys.path.insert(0,str(P/'r10e-admission/source'))
from resources import require,sample
sys.path.insert(0,str(R/'nt4-386-audit/tools/python'))
import keystone
K32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
K16=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
PROFILES={'386': ('am386dx', 40000000, 1, 'asus386'), 'dx2': ('i486dx2', 66666666, 2, '486sp3c'), 'dx4': ('idx4', 100000000, 3, '486sp3c'), 'am5x86': ('am5x86', 133333333, 4, '486sp3c'), 'am5x86_160': ('am5x86', 160000000, 4, '486sp3c')}
BASE=0x10000;MAIN=0x50000;MAIL=0x70000;COUNT=0x71000;DEST=0x11000;ITER=256
PINNED_EXE=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10e-admission\\integration-round2\\emulator-guid-bind\\app\\86Box-win9x-profiler.exe');PINNED_EXE_SHA256='e8396f3342d5e0faab8b8ebdc785ae268790edc62e5202485a8ebbad43d2b7db'
PINNED_VMCTL_SHA256='5177476e9bb99f7a7aeb3f905c1e018c8b011f5ab0295d3680ce6dfc0ba28b21'

import secrets
PAIRS=[('AA_original_NONZERO_align0', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 0), ('BB_alternative_NONZERO_align0', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 0), ('AB_loop_NONZERO_align0', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 0), ('AA_original_NONZERO_align3', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 3), ('BB_alternative_NONZERO_align3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 3), ('AB_loop_NONZERO_align3', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 3), ('AA_original_ZERO_align0', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 0), ('BB_alternative_ZERO_align0', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 0), ('AB_loop_ZERO_align0', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 0), ('AA_original_ZERO_align3', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 3), ('BB_alternative_ZERO_align3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 3), ('AB_loop_ZERO_align3', '8bc74f85c0742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', '85ff8d7fff742fb8efcdab89c3ccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccb8efcdab89c3', 3)]
TIMER=0x30000;TICKS=0x72000;MAIN=0x50000
BASE_INPUTS=['mov eax,0x89abcdef','mov esi,0x80000','mov edi,0x82003','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov ebx,0x1234ffff','mov ebp,0x1337fffe','push 0x8d7','popfd']
def farcall(target):return f'call {target}'

def run_common(cpu):
 require('common-caller-ROM-'+cpu,8_000_000);case=O/'timing-pressure-loop-r2'/cpu;assert not case.exists();case.mkdir(parents=True);family,hz,multi,board=PROFILES[cpu];uid=secrets.token_bytes(16)
 image=bytearray(MAIL-BASE);at=0x4000;functions={};timers={};timer_sources={}
 for k,(name,old,new,alignment) in enumerate(PAIRS):
  INPUTS=BASE_INPUTS+(["mov edi,0"] if "_ZERO_" in name else [])
  target=DEST+alignment
  for variant,raw in enumerate([old,new]):
   b=bytes.fromhex(raw)+b'\xc3';image[at:at+len(b)]=b;functions[k,variant]=(BASE+at,len(b));at=(at+len(b)+15)&~15
  for unroll in [1,4,16]:
   tc=[f'mov dword ptr [{COUNT}],{ITER}','cld','in al,0x61','and al,0xfc','out 0x61,al','mov al,0xb0','out 0x43,al','mov al,0xff','out 0x42,al','out 0x42,al','in al,0x61','or al,1','out 0x61,al','measured_loop:']+(INPUTS+[farcall(target)])*unroll+[f'dec dword ptr [{COUNT}]','jnz measured_loop','mov al,0x80','out 0x43,al','in al,0x42','mov dl,al','in al,0x42','mov dh,al','movzx eax,dx','mov ecx,65535','sub ecx,eax',f'mov [{TICKS}],ecx','ret']
   timer=bytes(K32.asm('; '.join(tc),addr=TIMER)[0]);h=hashlib.sha256(timer).hexdigest()
   if h not in timer_sources:image[at:at+len(timer)]=timer;timer_sources[h]=(BASE+at,len(timer));at=(at+len(timer)+15)&~15
   timers[k,unroll]=(*timer_sources[h],h)
 assert BASE+at<TIMER
 code=['cli','mov ax,16','mov ds,ax','mov es,ax','mov fs,ax','mov gs,ax','mov ss,ax','mov esp,0x90000','cld','mov al,0xff','out 0x21,al','out 0xa1,al',f'mov dword ptr [{MAIL}],0x32545043',f'mov dword ptr [{MAIL+4}],0',f'mov dword ptr [{MAIL+8}],0']
 for j,v in enumerate(struct.unpack('<4I',uid)):code.append(f'mov dword ptr [{MAIL+16+4*j}],{v}')
 def copy(src,dest,n):return ['cld',f'mov esi,{src}',f'mov edi,{dest}',f'mov ecx,{n}','rep movsb byte ptr es:[edi], byte ptr [esi]']
 # Native untimed full-state controls are independent of the measurement loop.
 for k,(name,old,new,alignment) in enumerate(PAIRS):
  INPUTS=BASE_INPUTS+(["mov edi,0"] if "_ZERO_" in name else [])
  for variant in [0,1]:
   source,n=functions[k,variant];code+=copy(source,DEST+alignment,n)+['cld']+INPUTS+[farcall(DEST+alignment),'pushfd','pushad','mov esi,esp',f'mov edi,{MAIL+0x3000+(k*2+variant)*64}','mov ecx,36','cld','rep movsb byte ptr es:[edi], byte ptr [esi]','popad','popfd']
 slots=[]
 for k,(name,old,new,alignment) in enumerate(PAIRS):
  INPUTS=BASE_INPUTS+(["mov edi,0"] if "_ZERO_" in name else [])
  for unroll in [1,4,16]:
   for trial,variant in enumerate([0,1,1,0,1,0,0,1]*2):
    index=len(slots);source,n=functions[k,variant];ts,tn,th=timers[k,unroll]
    code+=copy(source,DEST+alignment,n)+copy(ts,TIMER,tn)+['cld']+(INPUTS+[farcall(DEST+alignment)])*2+[f'call {TIMER}',f'mov eax,[{TICKS}]',f'mov [{MAIL+32+index*4}],eax',f'mov dword ptr [{MAIL+8}],{index+1}']
    slots.append({'case':name,'mode':32,'body_address':DEST+alignment,'caller_address':TIMER,'caller_sha256':th,'unroll':unroll,'trial':trial,'variant':variant})
 code += [f'mov dword ptr [{MAIL+4}],1','finished:','cli','hlt','jmp finished']
 mc=bytes(K32.asm('; '.join(code),addr=MAIN)[0]);assert MAIN+len(mc)<MAIL;image[MAIN-BASE:MAIN-BASE+len(mc)]=mc;assert image[MAIN-BASE:MAIN-BASE+len(mc)]==mc
 regions=[('body',DEST,DEST+160),('source_code',BASE+0x4000,BASE+at),('timer',TIMER,TIMER+max(n for source,n,h in timers.values())),('main',MAIN,MAIN+len(mc)),('mailbox',MAIL,MAIL+32+4*len(slots)),('counter',COUNT,COUNT+4),('ticks',TICKS,TICKS+4),('snapshots',MAIL+0x3000,MAIL+0x3000+len(PAIRS)*2*64),('stack',0x8f000,0x90000)]
 conflicts=[(a[0],b[0]) for i,a in enumerate(regions) for b in regions[i+1:] if max(a[1],b[1])<min(a[2],b[2])];assert not conflicts,conflicts
 (case/'memory-map.json').write_text(json.dumps({'regions':regions,'overlaps':conflicts,'old_snapshot_counter_collision_would_be_rejected':True},indent=2))
 payload=bytes(image[:MAIN-BASE+len(mc)]);sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0')
 source=(P/'r6/source/win9x-r6-microbench.py').read_text();a=source.index('drive=0x7de0');z=source.index("src=R/'win98fe",a);loader=source[a:z].replace("boot[510:512]=b'\\x55\\xaa'","boot[0x1b8:0x1c0]=bytes.fromhex('ffff0000019a0000');struct.pack_into('<H',boot,0x1c0,31);boot[510:512]=b'\\x55\\xaa'")
 exec(compile(loader,'private-common-caller-loader','exec'),{'case':case,'payload':payload,'sectors':sectors,'MAIN':MAIN,'K16':K16,'struct':struct})
 (case/'assembly.txt').write_text(';\n'.join(code));(case/'protocol.json').write_text(json.dumps({'run_id':uid.hex(),'slots':slots,'pairs':PAIRS,'iterations':ITER,'both_body_and_caller_address_equal_between_variants':True,'caller_bytes_equal_between_variants':True,'common_timer_address':TIMER,'data_preparation':'USE32 caller inside timed loop, identical between variants; USE32 loop fragment, same native short-JZ displacement2Fh, identical common terminal MOV/RET at+7/+36h, unexecuted INT3 gap, align0/3, zero/nonzero input, EAX reconverged; no provider or real memory-pressure timing','captures_in_timed_loop':False,'latch_before_state_capture':True,'warmup_calls_outside_clock':2,'order':'ABBA BAAB ABBA BAAB','whole_system_prior_state_equivalent':False,'no_physical_hardware_or_Windows_throughput_claim':True},indent=2))
 if cpu=='386':
  src=R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7';shutil.copytree(src/'nvr',case/'nvr');path=case/'nvr/asus386.nvr';cm=bytearray(path.read_bytes());cm[0x12]=cm[0x19]=cm[0x1a]=0;cm[0x2e:0x30]=(sum(cm[0x10:0x2e])&65535).to_bytes(2,'big');path.write_bytes(cm)
 cfg=f'[General]\nconfirm_exit = 0\nsound_gain = -100\nvid_renderer = qt_software\n[Machine]\ncpu_family = {family}\ncpu_speed = {hz}\ncpu_multi = {multi}\ncpu_use_dynarec = 0\nfpu_type = {"387" if cpu=="386" else "internal"}\nmachine = {board}\nmem_size = 32768\ntime_sync = disabled\n[Video]\ngfxcard = vga\n[Input devices]\nkeyboard_type = keyboard_ps2\nmouse_type = none\n[Storage controllers]\nhdc_1 = none\n[Floppy and CD-ROM drives]\nfdd_01_type = 35_2hd\nfdd_01_fn = micro.img\nfdd_02_type = none\n';(case/'86box.cfg').write_text(cfg)
 vm=types.ModuleType('vm');vm.__file__=str(R/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS');assert hashlib.sha256(Path(vm.__file__).read_text().encode()).hexdigest()==PINNED_VMCTL_SHA256;assert hashlib.sha256(PINNED_EXE.read_bytes()).hexdigest()==PINNED_EXE_SHA256;s=s.replace("exe=R/'app/86Box-EISA-master.exe'","exe=Path("+repr(str(PINNED_EXE))+")");exec(compile(s,vm.__file__,'exec'),vm.__dict__);vm.launch(case,False);c=vm.Client(case)
 info=c.command('info');assert abs(info['cpu_hz']-hz)<2,info
 def read(a,n):return bytes.fromhex(c.command(f'memr {a} {n} bus 1')['data'])
 try:
  result=None
  for tick in range(240):
   c.command('step 500');raw=read(MAIL,32+4*len(slots))
   if raw[:4]==b'CPT2' and raw[16:32]==uid and struct.unpack_from('<I',raw,4)[0]==1:
    assert struct.unpack_from('<I',raw,8)[0]==len(slots);ticks=struct.unpack_from('<'+'I'*len(slots),raw,32);assert all(0<t<65535 for t in ticks);snapshots=[]

    for k,(name,old,new,alignment) in enumerate(PAIRS):
     snaps=[struct.unpack('<9I',read(MAIL+0x3000+(k*2+v)*64,36)) for v in [0,1]]
     expected=(0xffffffff if "_ZERO_" in name else 0x82002,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x89abcdef)
     assert snaps[0][:8]==snaps[1][:8]==expected,(name,snaps)
     assert (snaps[0][8]&0xffffffef)==(snaps[1][8]&0xffffffef)==(0x46 if '_ZERO_' in name else 6),(name,snaps)
     snapshots.append({'case':name,'full_GPR_and_defined_FLAGS_checked':True,'undefined_AF_observed':[(x[8]>>4)&1 for x in snaps],'snapshots':snaps})
    rows=[dict(x,PIT_ticks=t) for x,t in zip(slots,ticks)];summary=[]
    for name,old,new,alignment in PAIRS:
     for u in [1,4,16]:
      aa=[x['PIT_ticks'] for x in rows if x['case']==name and x['unroll']==u and x['variant']==0];bb=[x['PIT_ticks'] for x in rows if x['case']==name and x['unroll']==u and x['variant']==1];factor=hz/1193182/ITER/u
      summary.append({'case':name,'unroll':u,'old_median_ticks':statistics.median(aa),'new_median_ticks':statistics.median(bb),'cycles_saved_per_operation':(statistics.median(aa)-statistics.median(bb))*factor,'empirical_cycle_range':[(min(aa)-max(bb))*factor,(max(aa)-min(bb))*factor],'not_a_statistical_confidence_interval':True})
    result={'cpu':cpu,'run_id':uid.hex(),'info':c.command('info'),'rows':rows,'summary':summary,'untimed_native_full_state_controls':snapshots,'same_caller_and_body':True,'captures_outside_timer':True,'all_outliers_retained':True,'model_only':True,'body_mode':32,'pressure_loop_local_encoding_cost_not_whole_worker_or_Windows_admission':True,'original_VMM_loop_bytes':True,'common_terminal_adapted_to_local_RET':True,'full_service_dispatch_cost_measured':False,'pinned_emulator_sha256':PINNED_EXE_SHA256,'host_window_visible':False};(case/'results.json').write_text(json.dumps(result,indent=2));print(cpu,[(x['case'],x['unroll'],round(x['cycles_saved_per_operation'],4)) for x in summary],flush=True);break
   if tick>=20 and tick%20==0:c.command('key down 0x3b');c.command('key up 0x3b')
   if tick%40==0:print(cpu,'common-caller emulated ms',(tick+1)*500,flush=True)
  if result is None:(case/'pending.json').write_text(json.dumps({'classification':'ROM_or_instrument_timeout','regs':c.command('regs')}))
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close();sample('common-caller-ROM-closed-'+cpu,True)
if __name__=='__main__':raise RuntimeError('Use the original shared-guard coordinator; no direct VM launch.')
