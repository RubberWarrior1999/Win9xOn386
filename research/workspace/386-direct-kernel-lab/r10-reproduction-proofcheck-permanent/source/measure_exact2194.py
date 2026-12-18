"""One-byte ModR/M immediate restores the original end without an executed NOP."""
from pathlib import Path
import json,sys
from vm_support import O,P
sys.path.insert(0,str(P/'r9-maximum-performance/source'))
import full_ssa as S
S.O=O
old=['668bf0','6681e6000000e0','6681fe000000c0']
new=['66c7c6000000e0','6621c6','6681fe000000c0']
proof=S.compare([bytes.fromhex(x)for x in old],[bytes.fromhex(x)for x in new],16,timeout_ms=15000)
assert proof['equivalence']=='unsat'
p=O/'exact2194-proof.json'
if not p.exists():p.write_text(json.dumps({'old':old,'new':new,'proof':proof,'lengths_old':[3,7,7],'lengths_new':[7,3,7],'bytes_recovered':0,'same_CMP_address':True,'same_fallthrough':True,'integration_approved':False},indent=2))
source=(O/'source/priority_timing.py').read_text()
source=source.replace("ns['O']=O/'USE16-timing'","ns['O']=O/'exact2194-timing'")
source=source.replace("rows=json.loads((O/'priority-catalogue.json').read_text())['distinct_sequences']","rows=[{'id':'DIBENG-2194-C7-exact17','original_parts':old,'alternative_parts':new}]")
exec(compile(source,'exact2194-USE16-PIT','exec'),dict(__name__='exact2194',__file__=__file__,old=old,new=new))
