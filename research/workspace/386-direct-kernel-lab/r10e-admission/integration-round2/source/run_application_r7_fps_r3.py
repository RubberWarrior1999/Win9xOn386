"""One offscreen Am386 run: observe the original internal FPS counter, no guest hooks."""
from pathlib import Path
import sys, types, socket, struct, time, re, traceback
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
R=E/'integration-round2';tag='me-apps-11';case=E/'windows'/tag
prep=read(f'windows/{tag}/preparation.json');uid=bytes.fromhex(prep['run_id'])
assert uid.hex()=='b6c909e32ffb44c78c293b3b318f5d7a'
assert read(f'windows/{tag}/run-started.json')['UID']==uid.hex()
assert not(case/'controller-recovery2-started.json').exists()
require('Me11-internal-FPS-launch',30_000_000)
write(f'windows/{tag}/controller-recovery2-started.json',{'UTC':now(),'UID':uid.hex(),'controller_SHA256':sha(Path(__file__)),'one_VM':True,'one_controller':True,'offscreen':True,'guest_hooks':False,'purpose':'Original internal FPS on Am386; previous accepted validations not repeated as benchmarks.'})
vm=types.ModuleType('fps_vm');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py')
s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(R/'emulator-guid-bind/app/86Box-win9x-profiler.exe'))+')').replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.NORMAL_PRIORITY_CLASS').replace('env=os.environ.copy()','env=os.environ.copy();env["PATH"]='+repr(str(D/'emulator/app')+';')+'+env["PATH"];env["QT_PLUGIN_PATH"]='+repr(str(D/'emulator/app/plugins'))).replace('range(120)','range(600)')
exec(compile(s,vm.__file__,'exec'),vm.__dict__)
mailmod=types.ModuleType('fps_mail');sys.modules[mailmod.__name__]=mailmod
exec(compile((D/'source/mailbox_r10d.py').read_text(),'preserved-signed-mailbox','exec'),mailmod.__dict__)
c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
def rpc(cmd):
    c.f.write((cmd+'\n').encode());c.f.flush();v=json.loads(c.f.readline());assert v.get('ok'),v;return v
class Back:
    def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
    def step(self,ms):return c.command(f'step {ms}')
b=Back();loc=mailmod.Locator(b,uid);mail=None;seen=0;rows=[];stage='boot';counter_armed=False;last_state_key=None
shutdown=False;failure=None;phases=[];start_wall=time.monotonic();last_step_ms=0
def screen(name):
    assert re.fullmatch('[A-Za-z0-9_-]{1,90}',name)
    c.command('screenshot '+str(case/(name+'.png')))
def physical32(a):return struct.unpack('<I',b.read_phys(a,4))[0]
def linear(cr3,addr,n):
    assert 1<=n<=128
    out=bytearray();walk=[]
    while n:
        pde=physical32((cr3&0xfffff000)+4*(addr>>22));assert pde&1,('PDE not present',hex(addr),hex(pde))
        pte=physical32((pde&0xfffff000)+4*((addr>>12)&1023));assert pte&1,('PTE not present',hex(addr),hex(pte))
        size=min(n,4096-(addr&4095));pa=(pte&0xfffff000)+(addr&4095)
        out.extend(b.read_phys(pa,size));walk.append({'linear':addr,'PDE':pde,'PTE':pte,'physical':pa,'bytes':size})
        addr+=size;n-=size
    return bytes(out),walk
def harvest():
    global seen,last_state_key,counter_armed
    meta=rpc('eapi metadata');assert meta['dropped']==0,('Instrument capacity loss, not Windows failure',meta)
    fresh=[]
    for at in range(seen,meta['records'],16):fresh+=rpc(f'eapi records {at} 16')['records']
    if fresh:
        with(case/'API-entry-events.jsonl').open('a',encoding='utf-8')as f:
            for row in fresh:
                row.update(stage_at_observation=stage,host_observed_UTC=now(),UID=uid.hex());f.write(json.dumps(row)+'\n')
        rows.extend(fresh);seen=meta['records']
    producers=[x for x in rows if x['id']==21]
    if producers:
        r=producers[-1];v=r['before'];timer=v[28];guest_tick=v[25];key=(r['index'],timer,guest_tick)
        if key!=last_state_key:
            try:
                raw,walk=linear(r['cr3'],timer,96);words=struct.unpack('<24I',raw)
                assert words[0]==0x4464fc,('Not original TDXTimer',hex(words[0]))
                committed=words[16]==guest_tick
                obj={'UTC':now(),'UID':uid.hex(),'producer_index':r['index'],'stage_at_read':stage,
                     'timer_address':timer,'CR3':r['cr3'],'FS_base':r['fs_base'],'read_only_explicit_CR3_walk':True,
                     'timer_bytes':raw.hex(),'walk':walk,'VMT_matches_original_TDXTimer':True,
                     'counter_commit_tick_matches_producer_EBX':committed,'native_FPS_integer':words[10],
                     'producer_scaled_count_EAX':v[22],'producer_elapsed_EBP_ms':v[27],
                     'producer_clock_EBX_ms':guest_tick,'no_debug_traps_or_guest_writes':True}
                with(case/'FPS-timer-states.jsonl').open('a',encoding='utf-8')as f:f.write(json.dumps(obj)+'\n')
                if committed:last_state_key=key
            except AssertionError as ex:
                write(f'windows/{tag}/FPS-read-pending.json',{'UID':uid.hex(),'UTC':now(),'reason':str(ex),'no_sample_admission':True})
    if meta['pending']>=100 and counter_armed:
        rpc('eapi target 21 0 0 -1 -1 -1');counter_armed=False
        write(f'windows/{tag}/counter-capacity-safe-hold.json',{'UID':uid.hex(),'UTC':now(),'metadata':meta,'no_records_dropped':True})
    return meta
def step(ms):
    global last_step_ms
    ans=b.step(ms);last_step_ms=ans['ms'];harvest();return ans
def progress(label):
    write(f'windows/{tag}/progress.json',{'UTC':now(),'UID':uid.hex(),'stage':stage,'label':label,
      'info':c.command('info'),'API':rpc('eapi metadata'),'host_elapsed_seconds':time.monotonic()-start_wall,
      'no_game_FPS_inferred_from_86Box_frames':True})
def service():
    global stage,counter_armed
    qfile=case/'control-request.json'
    if not qfile.exists():return
    q=json.loads(qfile.read_text());assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
    if 'stage' in q:
        assert re.fullmatch('[a-z0-9_-]{1,48}',q['stage']);stage=q['stage']
    if q.get('arm_internal_counter'):
        assert not counter_armed and not(case/'counter-armed.json').exists()
        rpc('eapi target 16 0 0 -1 -1 -1')
        rpc('eapi target 21 0x446b06 0 -1 -1 -1');counter_armed=True
        write(f'windows/{tag}/counter-armed.json',{'UID':uid.hex(),'UTC':now(),'stage':stage,'info':c.command('info'),
           'site':'Original 446B06 before MOV[ESP],EAX; EAX=count*1000, EBP=elapsed, EBX=timeGetTime, ESI=TDXTimer',
           'entry_marker_only_no_fake_function_return_claim':True,'max_pending_safe_hold':100})
    answers=[]
    for command in q.get('commands',[]):
        if command=='screenshot':screen('control-screen');answers.append({'ok':True})
        elif re.fullmatch(r'step (?:[1-9][0-9]{0,2}|1000)',command):answers.append(step(int(command.split()[1])))
        elif command in ['info','regs'] or re.fullmatch(r'key (?:down|up) 0x[0-9a-fA-F]{1,3}',command) or re.fullmatch(r'mouse -?[0-9]{1,3} -?[0-9]{1,3} [0-7]',command):answers.append(c.command(command))
        else:raise AssertionError(('Unsupported request',command))
    harvest();progress('request-'+q['id'])
    write(f'windows/{tag}/control-response-'+q['id']+'.json',{'UID':uid.hex(),'UTC':now(),'stage':stage,'commands':q.get('commands',[]),'responses':answers})
    qfile.rename(case/('control-processed-'+q['id']+'.json'))
try:
    initial=c.command('info');assert initial['cpu_family']=='Am386DX' and initial['cpu_hz']==40000000 and initial['mem_kb']==32768
    assert initial['ms']>0 and initial['hard_resets']==1 and initial['soft_resets']==0, 'Recovery must preserve existing VM execution'
    rpc('ml on');assert rpc('ml stats')['enabled']==1
    rpc('w9p off')
    write(f'windows/{tag}/initial-info.json',initial)
    # Existing helper is already waiting for phase8; never replay native phases or launch the game again.
    for attempt in range(3):
        mail=loc.locate(8)
        if mail is not None:break
    assert mail is not None and loc.valid(mail,8), 'Fresh signed phase8 mailbox required for attach recovery'
    data=b.read_phys(mail,4096);(case/'recovery-phase8-mailbox.bin').write_bytes(data)
    for p in [1,2,3,7]:
        previous=(case/f'phase{p}-mailbox.bin').read_bytes();h=mailmod.header(previous,uid)
        assert h and h.done>=p
        phases.append({'phase':p,'native_errors':struct.unpack_from('<I',previous,24)[0],'completed_before_controller_recovery':True})
    assert all(p['native_errors']==0 for p in phases)
    write(f'windows/{tag}/observer-enabled.json',{'UID':uid.hex(),'UTC':now(),'info':c.command('info'),'ml':rpc('ml stats'),'API':rpc('eapi metadata'),'native_phases_not_replayed':True,'same_VM_no_reset':True})
    stage='initialization'
    for tick in range(1800):
        step(1000)
        if tick%30==0:progress('waiting-first-original-timer');screen('initialization-current')
        if tick%60==0:require('Me11-initialization',0);print('Me11 initialization',last_step_ms,'API',seen,flush=True)
        if any(x['id']==16 for x in rows):break
    assert any(x['id']==16 for x in rows),'First original game timer not observed within bounded init; preserve pending.'
    stage='video-menu-inspection'
    for _ in range(3):step(1000)
    screen('first-timer-menu');progress('awaiting-original-game-input')
    write(f'windows/{tag}/inspection-needed.json',{'UID':uid.hex(),'UTC':now(),'one_controller':True,'no_automatic_CPU_advance':True})
    while not(case/'inspected.json').exists():
        service();time.sleep(.2)
    assert read(f'windows/{tag}/inspected.json')['UID']==uid.hex()
    harvest();screen('before-native-shutdown')
    meta=rpc('eapi metadata');events=[]
    for at in range(0,meta['records'],16):events+=rpc(f'eapi records {at} 16')['records']
    write(f'windows/{tag}/API-final.json',{'UID':uid.hex(),'metadata':meta,'records':events});rpc('eapi off')
    assert loc.valid(mail,8);rpc(f'w9ram phase {mail} {uid.hex()} 8');stage='native-shutdown'
    ref=read('Me-native-shutdown-reference.json')
    for tick in range(240):
        b.step(1000)
        if tick%5==0:
            screen('shutdown-current')
            if sha(case/'shutdown-current.png')==ref['screenshot_sha256']:shutdown=True;break
    assert shutdown,'Native shutdown requested; exact reference not yet observed.'
except Exception as ex:
    failure={'UTC':now(),'type':type(ex).__name__,'error':str(ex),'traceback':traceback.format_exc()}
    write(f'windows/{tag}/instrument-error-r3.json',failure)
finally:
    try:screen('final')
    except Exception:pass
    write(f'windows/{tag}/results.json',{'UTC':now(),'UID':uid.hex(),'failure':failure,'native_shutdown_verified':shutdown,'phases':phases,'window_visible':False,'one_VM_one_controller':True,'game_binary_modified':False,'Windows_optimizations_applied':False,'ISO_modified':False})
    if shutdown:
        c.command('quit');c.close()
    else:
        write(f'windows/{tag}/interrupted-live-state.json',{'UID':uid.hex(),'UTC':now(),'not_automatically_terminated':True,'do_not_duplicate_VM':True})
        print('Evidence held, same controller available for recovery; no quit/reset.',flush=True)
        while True:service();time.sleep(.2)
    sample('Me11-FPS-native-trial-closed',True)
print('Me11 closed; native shutdown',shutdown,'failure',failure,flush=True)
