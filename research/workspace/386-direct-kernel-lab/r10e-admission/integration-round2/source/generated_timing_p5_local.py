"""PIT A/A and ABBA/BAAB with both body and caller at identical addresses.

Register preparation and calls are identical between variants. Captures and
validation are outside the timed loop. Body alignment matches native NE sites.
"""
from r2_cost_base import *
import secrets
PAIRS=[('AA_P5','6626890783c70281c770020000','6626890783c70281c770020000',9),('P5','6626890783c70281c770020000','66ab81c770020000',9),('AA_COPY7','f367a4','f367a4',3),('COPY7_to2','f367a4','f367a4',3)]
TIMER=0x30000;TICKS=0x72000;MAIN=0x50000

GEN_N=0x74000
P5_INPUTS=['mov eax,0x89abcdef','mov esi,0x80000','mov edi,0x82003','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov ebx,0x1234ffff','mov ebp,0x1337fffe']
COPY_INPUTS=['mov eax,0x89abcdef','mov esi,0xabcd3376','mov edi,0x12340979',f'mov ecx,[{GEN_N}]','mov edx,0x2468abcd','mov ebx,0x1234ffff','mov ebp,0x1337fffe']
def inputs_for(name):return COPY_INPUTS if 'COPY'in name else P5_INPUTS
def farcall(target):return f'call {target}'
def setup(name,variant):
 n=2 if name=='COPY7_to2'and variant else 7
 return [f'mov dword ptr [{GEN_N}],{0x13570000+n}','mov dword ptr [0x3376],0x07892666','mov dword ptr [0x337a],0x0002c783',f'mov word ptr [0x3376],{0xab66 if n==2 else 0x2666}','mov dword ptr [0x979],0xcccccccc','mov dword ptr [0x97d],0xcccccccc','mov word ptr [0x82003],0x1111']

def run_common(cpu):
 require('common-caller-ROM-'+cpu,8_000_000);case=O/'timing-P5-local-r1'/cpu;assert not case.exists();case.mkdir(parents=True);family,hz,multi,board=PROFILES[cpu];uid=secrets.token_bytes(16)
 image=bytearray(MAIL-BASE);at=0x4000;functions={};timers={};timer_sources={}
 for k,(name,old,new,alignment) in enumerate(PAIRS):
  inputs=inputs_for(name)
  target=DEST+alignment
  for variant,raw in enumerate([old,new]):
   b=bytes.fromhex(raw)+b'\xc3';image[at:at+len(b)]=b;functions[k,variant]=(BASE+at,len(b));at=(at+len(b)+15)&~15
  for unroll in [1,4,16]:
   tc=[f'mov dword ptr [{COUNT}],{ITER}','cld','in al,0x61','and al,0xfc','out 0x61,al','mov al,0xb0','out 0x43,al','mov al,0xff','out 0x42,al','out 0x42,al','in al,0x61','or al,1','out 0x61,al','measured_loop:']+(inputs+[farcall(target)])*unroll+[f'dec dword ptr [{COUNT}]','jnz measured_loop','mov al,0x80','out 0x43,al','in al,0x42','mov dl,al','in al,0x42','mov dh,al','movzx eax,dx','mov ecx,65535','sub ecx,eax',f'mov [{TICKS}],ecx','ret']
   timer=bytes(K32.asm('; '.join(tc),addr=TIMER)[0]);h=hashlib.sha256(timer).hexdigest()
   if h not in timer_sources:image[at:at+len(timer)]=timer;timer_sources[h]=(BASE+at,len(timer));at=(at+len(timer)+15)&~15
   timers[k,unroll]=(*timer_sources[h],h)
 assert BASE+at<TIMER
 code=['cli','mov ax,16','mov ds,ax','mov es,ax','mov fs,ax','mov gs,ax','mov ss,ax','mov esp,0x90000','cld','mov al,0xff','out 0x21,al','out 0xa1,al',f'mov dword ptr [{MAIL}],0x32545043',f'mov dword ptr [{MAIL+4}],0',f'mov dword ptr [{MAIL+8}],0']
 for j,v in enumerate(struct.unpack('<4I',uid)):code.append(f'mov dword ptr [{MAIL+16+4*j}],{v}')
 def copy(src,dest,n):return ['cld',f'mov esi,{src}',f'mov edi,{dest}',f'mov ecx,{n}','rep movsb byte ptr es:[edi], byte ptr [esi]']
 # Native untimed full-state controls are independent of the measurement loop.
 for k,(name,old,new,alignment) in enumerate(PAIRS):
  inputs=inputs_for(name)
  for variant in [0,1]:
   source,n=functions[k,variant];code+=setup(name,variant)+copy(source,DEST+alignment,n)+['cld']+inputs+[farcall(DEST+alignment),'pushfd','pushad','mov esi,esp',f'mov edi,{MAIL+0x3000+(k*2+variant)*64}','mov ecx,36','cld','rep movsb byte ptr es:[edi], byte ptr [esi]','popad','popfd']
   code += ['mov eax,[0x82003]',f'mov [{MAIL+0x3800+(k*2+variant)*12}],eax','mov eax,[0x979]',f'mov [{MAIL+0x3804+(k*2+variant)*12}],eax','mov eax,[0x97d]',f'mov [{MAIL+0x3808+(k*2+variant)*12}],eax']
 slots=[]
 for k,(name,old,new,alignment) in enumerate(PAIRS):
  inputs=inputs_for(name)
  for unroll in [1,4,16]:
   for trial,variant in enumerate([0,1,1,0,1,0,0,1]*2):
    index=len(slots);source,n=functions[k,variant];ts,tn,th=timers[k,unroll]
    code+=setup(name,variant)+copy(source,DEST+alignment,n)+copy(ts,TIMER,tn)+['cld']+(inputs+[farcall(DEST+alignment)])*2+[f'call {TIMER}',f'mov eax,[{TICKS}]',f'mov [{MAIL+32+index*4}],eax',f'mov dword ptr [{MAIL+8}],{index+1}']
    slots.append({'case':name,'mode':32,'body_address':DEST+alignment,'caller_address':TIMER,'caller_sha256':th,'unroll':unroll,'trial':trial,'variant':variant})
 code += [f'mov dword ptr [{MAIL+4}],1','finished:','cli','hlt','jmp finished']
 mc=bytes(K32.asm('; '.join(code),addr=MAIN)[0]);assert MAIN+len(mc)<MAIL;image[MAIN-BASE:MAIN-BASE+len(mc)]=mc;assert image[MAIN-BASE:MAIN-BASE+len(mc)]==mc
 regions=[('body',DEST,DEST+32),('source_code',BASE+0x4000,BASE+at),('timer',TIMER,TIMER+max(n for source,n,h in timers.values())),('main',MAIN,MAIN+len(mc)),('mailbox',MAIL,MAIL+32+4*len(slots)),('counter',COUNT,COUNT+4),('ticks',TICKS,TICKS+4),('snapshots',MAIL+0x3000,MAIL+0x3000+len(PAIRS)*2*64),('stack',0x8f000,0x90000),('copy_source',0x3376,0x337e),('copy_destination',0x979,0x981),('copy_count',GEN_N,GEN_N+4),('memory_controls',MAIL+0x3800,MAIL+0x3800+len(PAIRS)*24)]
 conflicts=[(a[0],b[0]) for i,a in enumerate(regions) for b in regions[i+1:] if max(a[1],b[1])<min(a[2],b[2])];assert not conflicts,conflicts
 (case/'memory-map.json').write_text(json.dumps({'regions':regions,'overlaps':conflicts,'old_snapshot_counter_collision_would_be_rejected':True},indent=2))
 payload=bytes(image[:MAIN-BASE+len(mc)]);sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0')
 source=(P/'r6/source/win9x-r6-microbench.py').read_text();a=source.index('drive=0x7de0');z=source.index("src=R/'win98fe",a);loader=source[a:z].replace("boot[510:512]=b'\\x55\\xaa'","boot[0x1b8:0x1c0]=bytes.fromhex('ffff0000019a0000');struct.pack_into('<H',boot,0x1c0,31);boot[510:512]=b'\\x55\\xaa'")
 exec(compile(loader,'private-common-caller-loader','exec'),{'case':case,'payload':payload,'sectors':sectors,'MAIN':MAIN,'K16':K16,'struct':struct})
 (case/'assembly.txt').write_text(';\n'.join(code));(case/'protocol.json').write_text(json.dumps({'run_id':uid.hex(),'slots':slots,'pairs':PAIRS,'iterations':ITER,'both_body_and_caller_address_equal_between_variants':True,'caller_bytes_equal_between_variants':True,'common_timer_address':TIMER,'data_preparation':'USE32 near-call body; P5 register initializers identical; REP uses identical caller with count/payload set outside timer; DF0; source3376/destination0979/address16.','captures_in_timed_loop':False,'latch_before_state_capture':True,'warmup_calls_outside_clock':2,'order':'ABBA BAAB ABBA BAAB','whole_system_prior_state_equivalent':False,'no_physical_hardware_or_Windows_throughput_claim':True},indent=2))
 if cpu=='386':
  src=R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7';shutil.copytree(src/'nvr',case/'nvr');path=case/'nvr/asus386.nvr';cm=bytearray(path.read_bytes());cm[0x12]=cm[0x19]=cm[0x1a]=0;cm[0x2e:0x30]=(sum(cm[0x10:0x2e])&65535).to_bytes(2,'big');path.write_bytes(cm)
 cfg=f'[General]\nconfirm_exit = 0\nsound_gain = -100\nvid_renderer = qt_software\n[Machine]\ncpu_family = {family}\ncpu_speed = {hz}\ncpu_multi = {multi}\ncpu_use_dynarec = 0\nfpu_type = {"387" if cpu=="386" else "internal"}\nmachine = {board}\nmem_size = 32768\ntime_sync = disabled\n[Video]\ngfxcard = vga\n[Input devices]\nkeyboard_type = keyboard_ps2\nmouse_type = none\n[Storage controllers]\nhdc_1 = none\n[Floppy and CD-ROM drives]\nfdd_01_type = 35_2hd\nfdd_01_fn = micro.img\nfdd_02_type = none\n';(case/'86box.cfg').write_text(cfg)
 vm=types.ModuleType('vm');vm.__file__=str(R/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS');exec(compile(s,vm.__file__,'exec'),vm.__dict__);vm.launch(case,False);c=vm.Client(case)
 def read(a,n):return bytes.fromhex(c.command(f'memr {a} {n} bus 1')['data'])
 try:
  result=None
  for tick in range(240):
   c.command('step 500');raw=read(MAIL,32+4*len(slots))
   if raw[:4]==b'CPT2' and raw[16:32]==uid and struct.unpack_from('<I',raw,4)[0]==1:
    assert struct.unpack_from('<I',raw,8)[0]==len(slots);ticks=struct.unpack_from('<'+'I'*len(slots),raw,32);assert all(0<t<65535 for t in ticks);snapshots=[]

    for k,(name,old,new,alignment) in enumerate(PAIRS):
     snaps=[struct.unpack('<9I',read(MAIL+0x3000+(k*2+v)*64,36))for v in [0,1]];mem=[read(MAIL+0x3800+(k*2+v)*12,12)for v in [0,1]]
     for v,state in enumerate(snaps):
      n=2 if name=='COPY7_to2'and v else 7
      if 'COPY'in name:
       expected=(0x12340979+n,0xabcd3376+n,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x13570000,0x89abcdef)
       payload=bytes.fromhex('66ab')if n==2 else bytes.fromhex('6626890783c702')
       assert mem[v][4:12]==payload+bytes([0xcc])*(8-n)
      else:
       expected=(0x82275,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x89abcdef);assert mem[v][:2]==bytes.fromhex('efcd')
      assert state[:8]==expected,(name,v,state,expected)
      assert not state[8]&0x400
     assert not(snaps[0][8]^snaps[1][8])&0xcd5
     snapshots.append({'case':name,'full_GPR_flags_pair_match':name!='COPY7_to2','expected_full_registers_and_memory_verified':True,'DF0_verified':True,'different_generation_count_is_intentional':name=='COPY7_to2','snapshots':snaps,'memory':[m.hex()for m in mem]})
    rows=[dict(x,PIT_ticks=t) for x,t in zip(slots,ticks)];summary=[]
    for name,old,new,alignment in PAIRS:
     for u in [1,4,16]:
      aa=[x['PIT_ticks'] for x in rows if x['case']==name and x['unroll']==u and x['variant']==0];bb=[x['PIT_ticks'] for x in rows if x['case']==name and x['unroll']==u and x['variant']==1];factor=hz/1193182/ITER/u
      summary.append({'case':name,'unroll':u,'old_median_ticks':statistics.median(aa),'new_median_ticks':statistics.median(bb),'cycles_saved_per_operation':(statistics.median(aa)-statistics.median(bb))*factor,'empirical_cycle_range':[(min(aa)-max(bb))*factor,(max(aa)-min(bb))*factor],'not_a_statistical_confidence_interval':True})
    result={'cpu':cpu,'run_id':uid.hex(),'info':c.command('info'),'rows':rows,'summary':summary,'untimed_native_full_state_controls':snapshots,'same_caller_and_body':True,'captures_outside_timer':True,'all_outliers_retained':True,'model_only':True,'Windows_performance_or_full_generator_cost':False,'body_mode':32,'DF':0,'REP_address_size':16,'P5_RAM_store_alignment':3,'host_window_visible':False};(case/'results.json').write_text(json.dumps(result,indent=2));print(cpu,[(x['case'],x['unroll'],round(x['cycles_saved_per_operation'],4)) for x in summary],flush=True);break
   if tick>=20 and tick%20==0:c.command('key down 0x3b');c.command('key up 0x3b')
   if tick%40==0:print(cpu,'common-caller emulated ms',(tick+1)*500,flush=True)
  if result is None:(case/'pending.json').write_text(json.dumps({'classification':'ROM_or_instrument_timeout','regs':c.command('regs')}))
 finally:
  try:c.command('quit')
  except Exception:pass
  c.close();sample('common-caller-ROM-closed-'+cpu,True)
if __name__=='__main__':run_common(sys.argv[1])
