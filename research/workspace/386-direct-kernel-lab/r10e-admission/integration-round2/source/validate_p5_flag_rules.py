"""Regression cases for conditional flag dependencies that could cause false admission."""
from pathlib import Path
import json
p=Path(__file__).with_name('audit_p5_following_flags.py');s=p.read_text();ns={'__file__':str(p)};exec(compile(s[:s.index('meta=json.loads')],'flag-rules-only','exec'),ns);C=ns['CAP'];md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
rows=[]
for raw,read,kill in [('0f92c0',1,0),('e0fe',0x40,0),('66c1c310',0,0),('66c1e300',0,0),('43',0,0x8d4),('31d2',0,0x8d5)]:
 i=next(md.disasm(bytes.fromhex(raw),0));r,k=ns['readmask'](i),ns['kill'](i);assert(r,k)==(read,kill),(i.mnemonic,r,k,read,kill);rows.append({'bytes':raw,'instruction':i.mnemonic+' '+i.op_str,'read_mask':r,'kill_mask':k})
out={'cases':rows,'SETcc_reads_checked':True,'LOOPNE_ZF_checked':True,'rotate_full_width_does_not_kill_CF':True,'zero_shift_does_not_kill_flags':True,'scope':'Host dataflow-rule regressions; no new Windows semantic or runtime certificate'};(p.parents[1]/'P5-flag-rule-regression.json').write_text(json.dumps(out,indent=2));print('Six flag-dependency regressions passed.')
