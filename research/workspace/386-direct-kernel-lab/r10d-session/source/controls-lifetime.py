import sys
sys.path.insert(0,'C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10b-sign-hybrid-audit\\source')
"""Signed live mailbox, raw-RAM discovery and read-only Windows PF lifetime trace."""
from lab import *
O=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10d-session')
def save(name,data):
 p=O/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,indent=2),encoding="utf-8")

from mailbox_r10d import Locator,header,SIZE
from display_watchpoints import targets,qualify
import types,sys,socket,struct,gzip,time
from resources import require,sample
require("before-hidden-launch",100_000_000)
tag=sys.argv[1];assert tag in ['fe-A1','fe-A2','fe-B1','me-A1','me-A2','fe-A3','me-A3','me-A4','me-A5'];case=O/'windows'/tag
prep=json.loads((case/'preparation.json').read_text());uid=bytes.fromhex(prep['run_id']);assert len(uid)==16
attach='--attach' in sys.argv[2:]
if attach:
    assert json.loads((case/'run-started.json').read_text())['run_id']==uid.hex() and not (case/'results.json').exists()
else:
    with (case/'run-started.json').open('x',encoding='utf-8') as f:json.dump({'run_id':uid.hex(),'single_use':True,'observer_sha256':sha(O/'emulator-v3/app/86Box-win9x-profiler.exe')},f)
vm=types.ModuleType('memory_private');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text(encoding='utf-8').replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(O/'emulator-v3/app/86Box-win9x-profiler.exe'))+')');s=s.replace('creationflags=subprocess.CREATE_NO_WINDOW','creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS').replace('env=os.environ.copy()', 'env=os.environ.copy();env[\"PATH\"]='+repr(str(O/'emulator/app')+';')+'+env[\"PATH\"];env[\"QT_PLUGIN_PATH\"]='+repr(str(O/'emulator/app/plugins')));exec(compile(s,vm.__file__,'exec'),vm.__dict__)
if not attach:vm.launch(case,False)
save(str(case.relative_to(O)/'observer-build.json'),json.loads((O/'emulator-v3/build.json').read_text()))
c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
if attach:
    state=c.command('info');assert state['ms']==0 and state['held'],'Attach is allowed only to the same never-stepped retained execution.'
def rpc(command):
    # Broad RAM/trace contents are persisted only to their designated evidence
    # files, never expanded into the generic automation request log.
    c.f.write((command+'\n').encode());c.f.flush();answer=json.loads(c.f.readline());assert answer.get('ok'),answer;return answer
class Backend:
    def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
    def step(self,ms):return c.command(f'step {ms}')
    def phase(self,a,p):return c.command(f'w9ram phase {a} {uid.hex()} {p}')
class DisplayNotReady(Exception):pass
b=Backend();locator=Locator(b,uid);phases=[];mail=None;outcome='pending_initialization';failure=None
try:
    info=c.command('info');assert info['mem_kb']==32768
    from ne_fastload import parse
    module_bytes=Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes();module=parse(module_bytes)
    c.command(f"w9g config {module['fastload_start']} {module['fastload_length'] if module['fastload_enabled'] else 0}")
    for segment in module['segments']:
        if segment['file_start']:c.command(f"w9g segment {segment['index']} {segment['file_start']} {segment['file_body_size']} {segment['fixup_bytes']}")
    layout=prep['DIBENG_layout'];c.command(f"w9m config {layout['segment5_file_start']} {layout['fastload_start']} {layout['fastload_length'] if layout['fastload_flag'] else 0} {layout['segment5_size']}")
    watch=targets(prep['modules']['dibeng.dll']['profile_host_copy'])
    for t in watch:c.command(f"w9p watch {t['id']} {t['offset']} {t['prefix']} {t['mask']}")
    c.command('w9f on');c.command('w9p on')
    for n in range(900):
        b.step(1000)
        if n%10==0:require('startup-periodic-'+tag,0)
        if n>=45:
            observed=rpc('w9t metadata')
            if observed['GP_seen']:
                outcome='observed_guest_GP0935';break
        if n%10==0:
            brief=rpc('w9m brief');save(str(case.relative_to(O)/'memory-progress.json'),brief);c.command('screenshot '+str(case/'current.png'));print(tag,c.command('info')['ms'],'ms','PF',brief['PF_events'],'PTE changes',brief['changes'],flush=True)
            try:screen='\n'.join(bytes.fromhex(x).decode('cp437') for x in c.command('text')['chars'])
            except RuntimeError:screen=''
            if 'fatal exception' in screen.lower():
                outcome='observed_guest_fatal_exception';(case/'fatal-screen.txt').write_text(screen,encoding='utf-8');break
        if n>=30 and n%15==0:
            mail=locator.locate()
            save(str(case.relative_to(O)/'locator-progress.json'),locator.events)
            if any(x.get('phase')==98 for x in locator.events):outcome='native_driver_installation_failed_not_OS_crash';break
            if mail is not None:break
    if mail is None and outcome=='pending_initialization':outcome='pending_instrument_or_initialization_timeout_not_OS_failure'
    if mail is not None:
        first=b.read_phys(mail,SIZE);assert header(first,uid,1)
        save(str(case.relative_to(O)/'display-caps.json'),dict(zip(['bits_per_plane','width','height','planes'],struct.unpack_from('<4I',first,32))))
        save(str(case.relative_to(O)/'GetSystemInfo.json'),dict(zip(['dwProcessorType','wProcessorLevel','wProcessorRevision'],struct.unpack_from('<3I',first,48))))
        save(str(case.relative_to(O)/'mailbox-proof.json'),{'physical':mail,'run_id':uid.hex(),'runtime_seal_verified':True,'read_only_heartbeat_liveness_verified':True,'VirtualLock_return':struct.unpack_from('<I',first,0x3e4)[0],'discovery_RAM_writes':0,'current_CR3_is_not_a_discovery_precondition':True,'locator_events':locator.events})
        caps=struct.unpack_from('<4I',first,32)
        if caps[0]*caps[3]!=8:raise DisplayNotReady('Expected confirmed8bpp Cirrus workload; actual bits*planes='+str(caps[0]*caps[3]))
        outcome='workload_running'
        for phase in range(1,13):
            require("phase-start-"+str(phase),10_000_000)
            for settle in range(30):
                if locator.valid(mail,phase):break
                b.step(20)
            if not locator.valid(mail,phase):outcome='pending_phase_transition_not_OS_failure';break
            c.command(f'w9j phase {phase}');c.command('w9p reset');c.command('w9p on');b.phase(mail,phase);finished=False
            for tick in range(360):
                if tick%10==0:require('phase-periodic-'+tag+'-'+str(phase),0)
                b.step(1000);data=b.read_phys(mail,SIZE);h=header(data,uid)
                if not h:outcome='pending_mailbox_frame_changed_not_OS_failure';break
                if phase==4 and tick%5==0:
                    save(str(case.relative_to(O)/'matrix-progress.json'),{'tick':tick,'pair':struct.unpack_from('<I',data,0x380)[0],'API_stage':struct.unpack_from('<I',data,0x384)[0],'header':data.hex(),'regs':c.command('regs')})
                if h.done>=phase:finished=True;break
            stats=c.command('w9p stats');record=struct.unpack_from('<6I',data,(64+(phase-1)*24 if phase<=8 else 0xa00+(phase-9)*24))
            phases.append({'phase':phase,'completed':finished,'GetTickCount_start':record[0],'GetTickCount_end':record[1],'operations':record[2],'API_errors':record[4],'pixel':record[5],'counter_overflow':stats['overflow'],'sites':qualify(c,stats,watch),'run_id':uid.hex()});save(str(case.relative_to(O)/'phase-frequencies.json'),phases);print(tag,'phase',phase,'done',finished,'API_errors',record[4],flush=True)
            if not finished:
                if outcome=='workload_running':outcome='pending_phase_timeout_not_OS_failure'
                break
        if len(phases)==12 and all(p['completed'] for p in phases):outcome='workload_completed'
except Exception as exc:
    failure={'type':type(exc).__name__,'message':str(exc)};outcome='pending_requested_display_mode_not_active' if isinstance(exc,DisplayNotReady) else 'instrument_error_not_OS_failure';print(tag,'instrument error',failure,flush=True)
finally:
    try:
        head=rpc('w9h metadata');save(str(case.relative_to(O)/'full-PF-scope.json'),head)
        dest=case/'full-generated-PF.jsonl.gz'
        with gzip.open(dest,'wt',encoding='utf-8') as out:
            for at in range(0,head['records'],16):
                for row in rpc(f'w9h events {at} 16')['records']:out.write(json.dumps(row)+'\n')
        with gzip.open(dest,'rt',encoding='utf-8') as check:assert sum(1 for line in check)==head['records']
        for k,trace in enumerate(head['trace']):
            with gzip.open(case/f'PF-handler-error-{k+4}.jsonl.gz','wt',encoding='utf-8') as out:
                for at in range(0,trace['retained'],64):
                    for row in rpc(f'w9h trace {k} {at} 64')['records']:out.write(json.dumps(row)+'\n')
    except Exception as exc:save(str(case.relative_to(O)/'full-PF-dump-error.json'),{'error':str(exc)})
    try:
        generated=rpc('w9u metadata');save(str(case.relative_to(O)/'generated-objects.json'),generated)
        target=case/'objects';target.mkdir(exist_ok=True)
        for row in generated['objects']:
            content=bytearray()
            for at in range(0,row['length'],8192):content.extend(bytes.fromhex(rpc(f"w9u read {row['index']} {at} {min(8192,row['length']-at)}")['data']))
            (target/f"object-{row['index']:04}.bin").write_bytes(content)
            (target/f"executed-{row['index']:04}.bin").write_bytes(bytes.fromhex(rpc(f"w9u executed {row['index']}")['bitmap']))
            save(str((target/f"frequency-{row['index']:04}.json").relative_to(O)),rpc(f"w9u frequencies {row['index']}"))
            save(str((target/f"retirement-{row['index']:04}.json").relative_to(O)),rpc(f"w9u retirement {row['index']}"))
    except Exception as exc:save(str(case.relative_to(O)/'generated-object-dump-error.json'),{'error':str(exc)})
    try:
        if mail is not None:(case/'mailbox-final.bin').write_bytes(b.read_phys(mail,SIZE))
        save(str(case.relative_to(O)/'copy-coverage.json'),rpc('w9j coverage'))
        recipes=rpc('w9j metadata');save(str(case.relative_to(O)/'recipe-profile.json'),recipes)
        with gzip.open(case/'code-copy-references.jsonl.gz','wt',encoding='utf-8') as out:
            for first in range(0,recipes['records'],32):
                for row in rpc(f'w9j copies {first} 32')['records']:out.write(json.dumps(row)+'\n')
        save(str(case.relative_to(O)/'all-faults.json'),rpc('w9f stats'))
    except Exception as exc:save(str(case.relative_to(O)/'recipe-dump-error.json'),{'error':str(exc)})
    try:
        save(str(case.relative_to(O)/'buffer-contracts.json'),rpc('w9e metadata'))
        save(str(case.relative_to(O)/'buffer-rep-stores.json'),rpc('w9estore'))
        detail=rpc('w9t metadata');save(str(case.relative_to(O)/'template-metadata.json'),detail)
        with gzip.open(case/'generated-code-writes.jsonl.gz','wt',encoding='utf-8') as out:
            for first in range(0,detail['changes'],8):
                for row in rpc(f'w9t changes {first} 8')['records']:out.write(json.dumps(row)+'\n')
        for stage,description in enumerate(detail['stages']):
            if not description['captured']:continue
            target=case/f'post-fixup-stage-{stage}';target.mkdir(exist_ok=True)
            requests=[(0,r['index']-1,r['length'],f"segment-{r['index']:02}.bin") for r in description['segments'] if r['base'] and r['length']]
            requests+=[(1,0,description['LDT_bytes'],'LDT.bin'),(2,0,description['GDT_bytes'],'GDT.bin'),(3,0,4096,'loaded-NE-header.bin')]
            for what,index,length,name in requests:
                data=bytearray()
                for first in range(0,length,8192):data.extend(bytes.fromhex(rpc(f'w9t read {stage} {what} {index} {first} {min(8192,length-first)}')['data']))
                (target/name).write_bytes(data)
    except Exception as exc:save(str(case.relative_to(O)/'template-dump-error.json'),{'error':str(exc)})
    try:
        snapshots=rpc('w9g metadata');save(str(case.relative_to(O)/'gangload-snapshots.json'),snapshots)
        snapshot_dir=case/'snapshots';snapshot_dir.mkdir(exist_ok=True)
        for kind,rows in [('copy',snapshots['records']),('cache',snapshots['caches'])]:
            for record in rows:
                data=bytearray()
                for first in range(0,record['length'],8192):data.extend(bytes.fromhex(rpc(f"w9g {kind} {record['index']} {first} {min(8192,record['length']-first)} 0")['data']))
                (snapshot_dir/f"{kind}-{record['index']:03}.bin").write_bytes(data)
    except Exception as exc:save(str(case.relative_to(O)/'gangload-snapshots-error.json'),{'error':str(exc)})
    for which,name in [(0,'copy-pointer-history'),(1,'source-pointer-history')]:
        try:
            head=rpc(f'w9history {which} 0 1')
            save(str(case.relative_to(O)/(name+'-scope.json')),{k:v for k,v in head.items() if k!='records'})
            with gzip.open(case/(name+'.jsonl.gz'),'wt',encoding='utf-8') as out:
                for first in range(0,head['retained'],128):
                    for row in rpc(f'w9history {which} {first} 128')['records']:out.write(json.dumps(row)+'\n')
        except Exception as exc:save(str(case.relative_to(O)/(name+'-error.json')),{'error':str(exc)})
    for name,command in [('PF-events.json','w9m events'),('memory-summary.json','w9m brief'),('cache-owner-samples.json','w9m cache'),('context-results.json','w9c dump'),('bridge-results.json','w9b dump')]:
        try:save(str(case.relative_to(O)/name),rpc(command))
        except Exception as exc:save(str(case.relative_to(O)/(name+'.error.json')),{'error':str(exc)})
    try:
        total=rpc('w9m brief')['changes']
        with gzip.open(case/'PTE-changes.jsonl.gz','wt',encoding='utf-8') as out:
            for first in range(0,total,128):
                for row in rpc(f'w9m changes {first} 128')['changes']:out.write(json.dumps(row)+'\n')
        for which,name in [(0,'handler-large-copy'),(1,'handler-terminal-source')]:
            head=rpc(f'w9m trace {which} 0 1');save(str(case.relative_to(O)/(name+'-scope.json')),{k:v for k,v in head.items() if k!='records'})
            with gzip.open(case/(name+'.jsonl.gz'),'wt',encoding='utf-8') as out:
                for first in range(0,head['retained'],256):
                    for row in rpc(f'w9m trace {which} {first} 256')['records']:out.write(json.dumps(row)+'\n')
        c.command('screenshot '+str(case/'last.png'))
        save(str(case.relative_to(O)/'results.json'),{'case':tag,'outcome':outcome,'failure':failure,'run_id':uid.hex(),'info':c.command('info'),'final_regs':c.command('regs'),'verified_mailbox':mail,'completed_phases':sum(p['completed'] for p in phases),'API_errors':[p['API_errors'] for p in phases],'host_window_visible':False,'references_modified':False,'timeout_alone_proves_OS_failure':False})
    finally:
        try:c.command('quit')
        except Exception:pass
        c.close()
        sample('VM-closed-'+tag,scan=True)
