"""Read-only state of an existing project VM; never launch or step it."""
from common import *
import sys,types
case=(O/sys.argv[1]).resolve();assert case.is_relative_to(O.resolve())
vm=types.ModuleType('e_inspection');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py');exec(compile(Path(vm.__file__).read_text(),vm.__file__,'exec'),vm.__dict__);c=vm.Client(case)
try:
 info=c.command('info');chars=c.command('text')['chars'];screen='\n'.join(bytes.fromhex(x).decode('cp437') for x in chars);regs=c.command('regs');write(str(case.relative_to(O)/'read-only-inspection.json'),{'UTC':now(),'info':info,'text':screen,'regs':regs,'no_step_or_state_mutation':True});print(screen,flush=True)
finally:c.close()
