from pathlib import Path
import sys,json,hashlib,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/media';D=O/'full-extraction';D.mkdir(exist_ok=True)
ns={};exec((O/'build_cabinets.py').read_text().split('manifest=json.loads')[0],ns);parse=ns['parse'];extract=ns['extract'];sha=ns['sha'];summary=[]
for system in ['98fe','98se','me']:
 root=O/'baseline-main'/system;final=O/'cabs'/system/'validation';patches=json.loads((O/'patches.json').read_text())[system];cases=[];failures=[];members=0
 for index,src in enumerate(sorted(root.glob('*.CAB')),1):
  old=parse(src);new=parse(final/src.name)
  if old is None or new is None:failures.append({'cab':src.name,'reason':'Unsupported cabinet header in this structural parser'});continue
  assert [(e['name'],e['folder'])for e in old['entries']]==[(e['name'],e['folder'])for e in new['entries']]
  # Files continued from previous cabinets are extracted from their owning
  # starting cabinet, whose FDI callback follows the complete chain.
  names=[e['name']for e in old['entries']if e['folder']not in [0xfffd,0xffff]]
  outold=D/system/'before'/src.stem;outnew=D/system/'after'/src.stem
  a=extract(src,outold,names);b=extract(final/src.name,outnew,names)
  if not a['Microsoft_FDICopy_success']or a['callback_errors']or not b['Microsoft_FDICopy_success']or b['callback_errors']:
   failures.append({'cab':src.name,'before_ERF':a['ERF'],'after_ERF':b['ERF'],'callback_errors':a['callback_errors']+b['callback_errors']});continue
  gota={e['name'].lower():e for e in a['extracted']};gotb={e['name'].lower():e for e in b['extracted']};assert set(gota)==set(gotb)=={n.lower()for n in names},(system,src.name,'member coverage')
  checks=[]
  for name,v in gotb.items():
   expected=patches[name]['sha256']if name in patches else gota[name]['sha256'];assert v['sha256']==expected,(system,src.name,name)
   checks.append({'name':name,'before_sha256':gota[name]['sha256'],'after_sha256':v['sha256'],'patched':name in patches});members+=1
  cases.append({'cab':src.name,'before_sha256':a['cab_sha256'],'after_sha256':b['cab_sha256'],'members':checks,'FDI_before_and_after':True,'continuation_callbacks':sum(e['type']==4 for e in b['events'])})
  if index%20==0:print(system,'full CABs',index,'members',members,flush=True)
 report={'system':system,'cabinet_count':len(cases),'member_instances_verified':members,'failures':failures,'cases':cases,'scope':'Every CAB from the complete R5 main-media source tree and the experimental R6 tree, before and after; FDI extracts every owned member and follows continuations. Continuation duplicates are counted from their starting cabinet, not as independent members. This tests host cabinet.dll, not a fresh Windows Setup.'}
 (D/(system+'.json')).write_text(json.dumps(report,indent=2));summary.append({k:report[k]for k in ['system','cabinet_count','member_instances_verified','failures']});print(summary[-1],flush=True)
(D/'summary.json').write_text(json.dumps(summary,indent=2))
