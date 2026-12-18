"""Preserve first unqualified fetch failure; add bounded RAM-fixture diagnostics."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_vmm_heap0_flags.py').read_text()
needle=" u.emu_start(bases[21]+0x16509,bases[21]+0x16532,count=1000)"
replacement=""" history=[]
 def trace(u,a,size,_):
  history.append(hex(a));history[:]=history[-12:]
 u.hook_add(U.UC_HOOK_CODE,trace)
 try:u.emu_start(bases[21]+0x16509,bases[21]+0x16532,count=1000)
 except U.UcError as ex:
  failure={'trial':trial,'error':str(ex),'EIP':hex(u.reg_read(UC_X86_REG_EIP)),'ESP':hex(u.reg_read(UC_X86_REG_ESP)),'last12':history,'instrument_fixture_failure_not_Windows':True}
  (N/'VMM-heap0-fixture-failure-r2.json').write_text(json.dumps(failure,indent=2));raise
"""
assert s.count(needle)==1;s=s.replace(needle,replacement)
exec(compile(s,'heap0-native-fixture-with-diagnostics','exec'),{'__file__':str(__file__),'__name__':'heap0_r2'})
