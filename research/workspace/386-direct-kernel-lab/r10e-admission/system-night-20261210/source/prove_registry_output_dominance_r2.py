"""Preserve missing Capstone constants preflight; overapproximate implicit writes."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/prove_registry_output_dominance.py').read_text()
s=s.replace('C.X86_EFLAGS_','X.X86_EFLAGS_')
needle=" else:\n  # Conservatively model all destination registers"
new=""" else:
  # Every implicit/partial arithmetic GPR write is conservatively unknown.
  _,written=i.regs_access()
  parent={'ax':'eax','al':'eax','ah':'eax','cx':'ecx','cl':'ecx','ch':'ecx','dx':'edx','dl':'edx','dh':'edx','bx':'ebx','bl':'ebx','bh':'ebx','si':'esi','di':'edi','bp':'ebp','sp':'esp'}
  for w in written:
   name=md.reg_name(w);name=parent.get(name,name)
   if name in index:s=unknown(s,index[name])
  # Conservatively model all destination registers"""
assert s.count(needle)==1;s=s.replace(needle,new)
exec(compile(s,'registry-output-zero-domain-overapproximation-r2','exec'),{'__file__':str(__file__),'__name__':'registry_dominance_r2'})
