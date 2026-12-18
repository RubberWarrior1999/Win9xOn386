"""Compare single-file and full-folder FDI extraction of historical CAB patches."""
from pathlib import Path
import json
from microsoft_fdi import extract
O=Path(__file__).resolve().parent;reports=json.loads((O/'cabinet-build.json').read_text());rows=json.loads((O/'cab-targets.json').read_text());results=[]
for r in reports:
 row=next(x for x in rows if x['system']==r['system'] and x['iso_path']==r['iso_path'])
 target=next(x for x in row['entries'] if x['name']==r['member'])
 names=[x['name'] for x in row['entries'] if x['folder']==target['folder']]
 for revision,path in [('original',r['original_cab']),('current',r['patched_cab'])]:
  for mode,wanted in [('single',[r['member']]),('folder',names)]:
   out=O/'microsoft-validation'/f"{r['system']}-{Path(path).stem}-{revision}-{mode}"
   result=extract(path,out,wanted)
   checked=[]
   for file in result['extracted']:
    n=file['name'];expected=Path(r['patched_member_source']) if revision=='current' and n==r['member'] else Path(r['original_cab']).parent/Path(r['iso_path']).stem/n
    checked.append({'name':n,'exact_match':(out/n).read_bytes()==expected.read_bytes()})
   result.update({'system':r['system'],'revision':revision,'mode':mode,'content_checks':checked,'all_requested_exact':len(checked)==len(wanted) and all(x['exact_match'] for x in checked)})
   results.append(result);print(r['system'],r['member'],revision,mode,result['Microsoft_FDICopy_success'],result['ERF'],'exact',result['all_requested_exact'],len(checked),'/',len(wanted),flush=True)
(O/'microsoft-validation/historical-FDI-audit.json').write_text(json.dumps(results,indent=2))
