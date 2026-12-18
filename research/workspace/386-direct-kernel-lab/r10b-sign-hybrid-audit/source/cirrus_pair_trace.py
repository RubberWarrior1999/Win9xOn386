from lab import *
from vm_support import memory
from display_watchpoints import targets,qualify
import types,sys,socket,struct,time
cpu=sys.argv[1];series=sys.argv[2] if len(sys.argv)>2 else 'cirrus-pair';assert series in ['cirrus-pair','mode8-pair','mode8-r2-pair','mode8-r2-retry','fastload-controls','causal-context','causal-context-wide','causal-context-bridge-wide'];is_context=series.startswith('causal-context');allowed=['am386-cirrus','dlc-cirrus','am386-vga','dlc-vga','dlc-fixed','dlc-stock','dlc-expanded','dlc-stock-off'] if is_context else ['stock-dlc','fixed-am386','fixed-dlc'] if series=='fastload-controls' else ['am386','cx486dlc'];assert cpu in allowed;case=O/series/cpu
assert not (case/'trace-results.json').exists()
vm=types.ModuleType('private_trace_vm');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py')
trace_folder='emulator-trace-r2' if series.startswith('mode8-r2') or series=='fastload-controls' else 'emulator-trace'
if is_context:trace_folder='emulator-context-boot' if series.endswith('wide') else 'emulator-context'
if 'bridge' in series:trace_folder='emulator-bridge'
s=Path(vm.__file__).read_text(encoding='utf-8').replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'","exe=Path("+repr(str(O/trace_folder/'app/86Box-win9x-profiler.exe'))+")")
exec(compile(s,vm.__file__,'exec'),vm.__dict__)
vm.launch(case,False);c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
try:
    info=c.command('info');c.command('w9f on');found=False;stop_reason='time_limit'
    preparation=json.loads((case/'preparation.json').read_text());watch=targets(preparation['modules']['dibeng.dll']['profile_host_copy'])
    for t in watch:c.command(f"w9p watch {t['id']} {t['offset']} {t['prefix']} {t['mask']}")
    c.command('w9p on')
    mail_physical=None
    for n in range(300 if series.endswith('wide') else 150):
        c.command('step 1000')
        if n%10==0:
            stats=c.command('w9f stats');save(str(case.relative_to(O)/'fault-progress.json'),stats)
            c.command('screenshot '+str(case/'current.png'))
            print(cpu,(n+1)*1000,'ms, unique UD/GP/DF',len(stats['faults']),flush=True)
            if is_context:save(str(case.relative_to(O)/'context-progress.json'),c.command('w9c dump'))
            if 'bridge' in series:save(str(case.relative_to(O)/'bridge-progress.json'),c.command('w9b dump'))
            try:
                text=c.command('text');screen='\n'.join(bytes.fromhex(x).decode('cp437') for x in text['chars'])
            except RuntimeError:screen='' # Normal graphics mode has no text buffer.
            if 'fatal exception' in screen.lower():
                stop_reason='fatal_exception_screen';(case/'fatal-screen.txt').write_text(screen,encoding='utf-8');break
        try:
            header=memory(c,0x404000,64)
            if header[:8]==b'W9XPR10\0' and 1<=struct.unpack_from('<I',header,12)[0]<=9:
                found=True;stop_reason='Windows_workload_ready';save(str(case.relative_to(O)/'display-caps.json'),dict(zip(['bits_per_plane','width','height','planes'],struct.unpack_from('<4I',header,32))));break
        except Exception:pass
        if series.endswith('wide') and n>=30 and n%15==0:
            for address in range(0x100000,32*1024*1024,65536):
                block=memory(c,address,65536,'bus');pos=block.find(b'W9XPR10\0')
                while pos>=0:
                    sample=block[pos:pos+64]
                    if len(sample)>=64 and struct.unpack_from('<I',sample,8)[0]==1 and struct.unpack_from('<I',sample,12)[0]==1 and struct.unpack_from('<I',sample,28)[0]!=0 and struct.unpack_from('<I',sample,20)[0]==0:
                        mail_physical=address+pos;header=sample;found=True;stop_reason='Windows_workload_ready';save(str(case.relative_to(O)/'display-caps.json'),dict(zip(['bits_per_plane','width','height','planes'],struct.unpack_from('<4I',header,32))));break
                    pos=block.find(b'W9XPR10\0',pos+1)
                if found:break
            if found:break
    if found and (series=='fastload-controls' or is_context):
        if is_context:save(str(case.relative_to(O)/'GetSystemInfo.json'),dict(zip(['dwProcessorType','wProcessorLevel','wProcessorRevision'],struct.unpack_from('<3I',header,48))))
        if mail_physical is None:
            regs=c.command('regs');pde=struct.unpack('<I',memory(c,(regs['cr3']&0xfffff000)+4,4,'bus'))[0];assert pde&1;pte=struct.unpack('<I',memory(c,(pde&0xfffff000)+16,4,'bus'))[0];assert pte&1;mail=pte&0xfffff000
        else:mail=mail_physical
        assert memory(c,mail,8,'bus')==b'W9XPR10\0';phases=[]
        for phase in range(1,9):
            c.command('w9p reset');c.command('w9p on');c.command(f'memw {mail+16} '+struct.pack('<I',phase).hex()+' bus 1')
            finished=False
            for tick in range(120):
                c.command('step 1000');header=memory(c,mail,256,'bus');assert header[:8]==b'W9XPR10\0'
                if struct.unpack_from('<I',header,20)[0]>=phase:finished=True;break
            stats=c.command('w9p stats');record=struct.unpack_from('<6I',header,64+(phase-1)*24);sites=qualify(c,stats,watch)
            phases.append({'phase':phase,'completed':finished,'ticks_start':record[0],'ticks_end':record[1],'operations':record[2],'API_errors':record[4],'pixel':record[5],'overflow':stats['overflow'],'sites':sites});save(str(case.relative_to(O)/'phase-frequencies.json'),phases);print(cpu,'phase',phase,'completed',finished,'API errors',record[4],'qualified',[t['qualified_entries'] for t in sites],flush=True)
            if not finished:stop_reason='workload_phase_timeout';break
    faults=c.command('w9f stats');regs=c.command('regs');display=qualify(c,c.command('w9p stats'),watch);save(str(case.relative_to(O)/'executed-display-code.json'),display)
    if is_context:save(str(case.relative_to(O)/'context-results.json'),c.command('w9c dump'))
    if 'bridge' in series:save(str(case.relative_to(O)/'bridge-results.json'),c.command('w9b dump'))
    if trace_folder=='emulator-trace-r2':save(str(case.relative_to(O)/'last-target-PF.json'),c.command('w9f last'))
    c.command('screenshot '+str(case/'last.png'))
    for idx,f in enumerate(faults['faults']):
        i=f['before'][-1]
        try:
            raw=memory(c,i['base']+i['off'],32);f['code_read_after_run']=raw.hex()
        except Exception as exc:f['code_read_after_run_error']=str(exc)[:160]
    save(str(case.relative_to(O)/'trace-results.json'),{'cpu':cpu,'info':info,'stop_reason':stop_reason,'elapsed_guest_ms':c.command('info')['ms'],'benchmark_ready':found,'faults':faults,'final_regs':regs,'host_window_visible':False,'scope':'Ordered first-occurrence #UD/#GP/#DF and14F9-targeted #PF with eight pre-instruction GPR/opcode snapshots; repeated faults counted; other #PF are not traced. Post-run code is not assumed to be the code at fault time. No guest writes in instrumentation.'})
finally:
    try:c.command('quit')
    except Exception:pass
    c.close()
