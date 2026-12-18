"""New obligation: enumerate all CS base residues, not just observed alignment."""
from pathlib import Path
import sys,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
rows=[]
for path,old,new in [('multiply',set(range(0x9c3,0x9dc)),set(range(0x9c3,0x9dc))),('bypass',set(range(0x9c1,0x9c3))|set(range(0x9ca,0x9dc)),set(range(0x9c1,0x9c3))|set(range(0x9c8,0x9dc)))]:
 equal=0
 for residue in range(4096):
  a={(residue+x)//4096 for x in old};b={(residue+x)//4096 for x in new};assert b<=a
  equal+=a==b
 assert equal==4096
 rows.append({'entry':path,'CS_base_residues_exhausted':4096,'equal_code_page_sets':equal,'highest_required_offset_unchanged':'0x9db','new_required_code_pages':0})
out={'UTC':now(),'page_size':4096,'method':'Exhaustion of every base residue modulo the paging page size, both entry paths; translation invariance covers every32bit base including modulo32 wrapping. Branch-taken/fallthrough exits use unchanged external addresses.','rows':rows,'does_not_assume_page_aligned_CS':True,'closed':'No additional code page is required by the moved bytes; highest effective CS offset unchanged.','not_claimed':['Identical chronological fetch-fault events or intermediate debug states','Windows FE recovery applicability for moved memory PCs','Memory operand permissions or legal code aliases','Optimization admission'],'Windows_modifications':0}
write('integration-round2/DIBENG-code-fetch-page-proof.json',out);print(json.dumps(out,indent=2))
