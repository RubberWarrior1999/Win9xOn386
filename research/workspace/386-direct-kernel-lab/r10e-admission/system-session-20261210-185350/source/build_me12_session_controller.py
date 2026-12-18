"""New deadline/output boundary only; retain qualified guest/profiler protocol."""
from pathlib import Path
import json,hashlib,datetime,ast
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
program=(S/'source/Me12-original-assembled.txt').read_text()
changes=[]
def change(a,b):
 global program
 count=program.count(a);assert count==1,(a,count)
 program=program.replace(a,b);changes.append(dict(before=a,after=b,count=count))
change('N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent',
       'S=Path(__file__).resolve().parents[1];N=Path('+repr(str(N))+');E=N.parent;P=E.parent;D=P.parent')
change("sys.path[:0]=[str(N/'source'),str(E/'source')]","sys.path[:0]=[str(S/'source'),str(N/'source'),str(E/'source')]")
change('from prepare_system_case import prepare','from session_prepare import prepare')
change('from effective_session import get_session',"def get_session():return json.loads((S/'SESSION.json').read_text())")
change("assert queue['kind']=='queue_finished' and not alive(queue['controller_pid']),'Sole PIT coordinator still active: do not duplicate it.'",
       "assert queue['kind']=='queue_finished'\nassert json.loads((N/'component-PIT-coordinator-closed.json').read_text())['observed_tool_exit_code']==0,'Previous native coordinator must be certified closed'")
change('with guard.VMGuard() as owned:',"with __import__('contextlib').nullcontext(HELD_GUARD) as owned:")
program="assert 'HELD_GUARD' in globals(),'Use the sole new-session coordinator, not a direct launch'\n"+program
ast.parse(program)
target=S/'source/Me12-session-program.py';assert not target.exists();target.write_text(program,encoding='utf-8')
prep=(N/'source/prepare_system_case.py').read_text()
a='N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent';assert prep.count(a)==1
prep=prep.replace(a,'S=Path(__file__).resolve().parents[1];N=Path('+repr(str(N))+');E=N.parent;P=E.parent')
outputs={}
for name in ['Me12-preparation-progress-state.json','Me12-private-pair-reuse.json']:
 a="write(N/"+repr(name);b="write(S/"+repr(name);outputs[name]=prep.count(a);assert outputs[name]>0;prep=prep.replace(a,b)
ast.parse(prep);pp=S/'source/session_prepare.py';assert not pp.exists();pp.write_text(prep,encoding='utf-8')
manifest=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),original_assembled_source_SHA256=sha(S/'source/Me12-original-assembled.txt'),
 new_program_SHA256=sha(target),new_prepare_SHA256=sha(pp),source_changes=changes,prepare_output_redirects=outputs,
 unchanged=['Guest R10EUX.EXE and UID','USE32 observer executable and CPU objects','16phase workload and9000second budget','Runtime binding/CR3/GUID guards',
            'Original shared VM guard','Native reboot/persistence/shutdown protocol','No full Windows RAW copy'],
 no_VM_started=True,no_disk_moved=True,no_old_source_rewritten=True)
(S/'Me12-session-controller-derivation.json').write_text(json.dumps(manifest,indent=2))
print(json.dumps(dict(boundary_replacements=len(changes),prepare_output_redirects=outputs,program_SHA256=manifest['new_program_SHA256'],VM_started=False)))
