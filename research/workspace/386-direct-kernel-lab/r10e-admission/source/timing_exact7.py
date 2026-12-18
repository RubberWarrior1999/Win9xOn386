"""Reuse qualified common-caller controls for genuinely new exact7 alternatives."""
from common import *
import sys,types
sys.path.insert(0,str(D/'source'))
base=types.ModuleType('e_timingbase');s=(D/'source/timing_v2.py').read_text().replace("O=P/'r10d-session'","O=P/'r10e-admission'");exec(compile(s,'e-timingbase','exec'),base.__dict__);sys.modules['e_timingbase']=base
s=(D/'source/common_caller_timing.py').read_text().replace('from timing_v2 import *','from e_timingbase import *').replace('timing-common-caller-r2','timing09C3-exact7')
a=s.index('PAIRS=[');b=s.index('\nTIMER=',a);old='f7d86bc00603f080c222';pairs=[('AA_NEG_join',old,old,3),('NEG_exact7_LEA_JOIN',old,'6bc0fa678d340680c222',3),('NEG_exact7_CS_IMULimm16',old,'2e69c0faff03f080c222',3)];s=s[:a]+'PAIRS='+repr(pairs)+s[b:]
s=s.replace('0x2468abcd,0x1357ffff,eax);snapshots','0x2468abef,0x1357ffff,eax);snapshots')
ns={'__name__':'e_new_exact7','__file__':str(O/'source/timing_exact7.py')};exec(compile(s,'e-common-caller-exact7','exec'),ns);ns['run_common'](sys.argv[1])
