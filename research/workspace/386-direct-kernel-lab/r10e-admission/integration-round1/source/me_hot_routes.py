"""Attribute existing qualified Me8 counts; no additional Windows run."""
from pathlib import Path
import sys,struct,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
def ne_names(raw):
 h=struct.unpack_from('<I',raw,60)[0];assert raw[h:h+2]==b'NE';out=collections.defaultdict(list)
 for at in [h+struct.unpack_from('<H',raw,h+0x26)[0],struct.unpack_from('<I',raw,h+0x2c)[0]]:
  if not at:continue
  while at<len(raw) and raw[at]:
   n=raw[at];name=raw[at+1:at+1+n].decode('cp1252','replace');ordinal=struct.unpack_from('<H',raw,at+1+n)[0];out[ordinal].append(name);at+=n+3
 return out
phases=read('windows/me-graphics-8/phase-frequencies.json');source=E/'modules/me/CIRRUS.DRV';names=ne_names(source.read_bytes());rows=[]
for phase in [7,8]:
 p=next(p for p in phases if p['phase']==phase)
 rows.append({'phase':phase,'guest_workload':('20 Notepad SetWindowPos + EM_LINESCROLL loops, real native edit control' if phase==7 else '12 native Minesweeper WM_LBUTTONDOWN/UP pairs'),'API_errors':p['API_errors'],'instrumented_routes':[{'module':r['module'],'segment':r['segment'],'offset':hex(r['offset']),'export_ordinal':r.get('export_ordinal'),'binary_export_names':names.get(r.get('export_ordinal'),[])if r['module']=='cirrus.drv'else [],'qualified_entries':r['qualified_entries']}for r in p['sites']if r['qualified_entries']]})
total=sum(r['qualified_entries']for p in phases for r in p['sites']if r['module']=='cirrus.drv');hot=sum(r['qualified_entries']for p in phases if p['phase']in[7,8] for r in p['sites']if r['module']=='cirrus.drv')
write('integration-round1/Me8-hot-routes.json',{'source':'windows/me-graphics-8/phase-frequencies.json','source_sha256':sha(E/'windows/me-graphics-8/phase-frequencies.json'),'Cirrus_module_sha256':sha(source),'Cirrus_total_instrumented':total,'phase7_8_instrumented':hot,'fraction':hot/total,'rows':rows,'coverage':'Instrumented sites only, not whole-driver coverage','DIBENG1_09C3_weight_for_this_workload':0,'no_unreachability_claim':True,'candidate_implication':'Prioritize Cirrus1:048E and forwarding/rendering paths plus DIBENG3:2194 for this finite application workload; do not extrapolate cursor09C3 timing savings to phases7/8.'})
print(json.dumps(rows,indent=2),flush=True)
