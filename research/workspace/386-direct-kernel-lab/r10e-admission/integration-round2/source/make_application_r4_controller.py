"""Bake previously validated safe controller extensions into a reproducible new run."""
from pathlib import Path
import ast
R = Path(__file__).resolve().parents[1]
source = (R/'source/run_cx486_application.py').read_text(encoding='utf-8')
source = source.replace('integration-round2/emulator-app-bind/', 'integration-round2/emulator-guid-bind/')
tree = ast.parse((R/'source/capture_context_v2.py').read_text())
function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'context_commands')
context = ast.unparse(function)+'\n\n'
source = source.replace('def service_control():', context+'def service_control():', 1)
line = next(l for l in source.splitlines() if "q['commands']=[f\"memr" in l)
source = source.replace(line, "    q['commands']=context_commands(r)")
source = source.replace("'expected_unmapped_reads_not_fatal':True", "'expected_unmapped_reads_not_fatal':True,'context_capture_version':2,'SS_DB_controls_SP_width':True")
tree = ast.parse((R/'source/preflight_inspection_gate.py').read_text())
gate = next(n.value.value for n in tree.body if isinstance(n, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == 'code' for t in n.targets))
timeout = r'''
def phase_limit_gate(current_phase, current_tick):
 if current_tick < 700: return
 flag=case/f'phase{current_phase}-limit-cleared.json'
 if flag.exists():
  assert json.loads(flag.read_text())['UID']==uid.hex();return
 screen(f'phase{current_phase}-limit-inspection')
 write(f'windows/{tag}/phase{current_phase}-limit-paused.json',{'UTC':now(),'UID':uid.hex(),'tick':current_tick,'not_Windows_failure':True,'no_reset_or_termination':True})
 while not flag.exists():
  time.sleep(0.2);service_control()
 assert json.loads(flag.read_text())['UID']==uid.hex()

'''
anchor = 'try:\n initial=c.command(\'info\')'
assert source.count(anchor) == 1
source = source.replace(anchor, gate+'\n'+timeout+anchor)
old = '   b.step(1000);service_control();data=b.read_phys(mail,4096);'
assert source.count(old) == 1
source = source.replace(old, '   phase_limit_gate(phase,tick)\n'+old)
source = source.replace("stage=struct.unpack_from('<I',data,330*4)[0]",
                        "stage=struct.unpack_from('<I',data,330*4)[0];native_substage=struct.unpack_from('<I',data,331*4)[0]")
source = source.replace("'stage',stage,flush=True)", "'stage',stage,'native_substage',native_substage,flush=True)")
target = R/'source/run_application_r4.py'
assert not target.exists()
compile(source, str(target), 'exec')
target.write_text(source, encoding='utf-8')
print('R4 controller: one VM/TCP, fixed SS width, pre-game inspection, safe phase limits.')
