from pathlib import Path
import json,sys,hashlib,re,struct,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'completion-review'
source=Path(__file__).with_name('win9x-full-instruction-audit.py');ns={'__file__':str(source)};exec(source.read_text().split('all_rows=[];cab_reports=[];catalog=[]')[0],ns)
extract,cabnames,blocks,pefile,capstone=map(ns.get,['extract','cabnames','blocks','pefile','capstone'])
# Flatten every member to a hash-derived filename inside the output directory.
# This includes CAB entries with subdirectories or '..' without ever writing
# their supplied paths. Keep the original member name only as report metadata.
fdi_source=(R/'386-cpu-identification-audit/iso-update/microsoft_fdi.py').read_text().split("if __name__=='__main__':")[0]
fdi_source=fdi_source.replace("assert Path(name).name==name and name not in ('.','..')","assert name not in ('','.', '..')")
fdi_source=fdi_source.replace("(out/name).open('wb')","(out/(hashlib.sha256(name.encode('utf-8')).hexdigest()+'.bin')).open('wb')")
fdi_source=fdi_source.replace('(out/n)',"(out/(hashlib.sha256(n.encode('utf-8')).hexdigest()+'.bin'))")
fdi_ns={};exec(compile(fdi_source,'microsoft_fdi_flattened.py','exec'),fdi_ns);extract=fdi_ns['extract']
inventory=json.loads((P/'full-audit/instruction-candidates.json').read_text());known={(r['system'],r['sha256'])for r in inventory};queue=json.loads((O/'nested-cabinet-survey.json').read_text());visited=set();reports=[];files=[];sites=[];errors=[]
while queue:
 row=queue.pop(0);key=(row['system'],row['sha256'])
 if key in visited:continue
 visited.add(key);cab=Path(row['path']);data=cab.read_bytes();assert hashlib.sha256(data).hexdigest()==row['sha256']
 entries=cabnames(data);safe=[x['name']for x in entries if x['name']not in ['.','..','']]
 dest=O/'nested-stock'/row['system']/row['sha256'][:16];dest.mkdir(parents=True,exist_ok=True);res=extract(cab,dest,safe)
 reports.append({'system':row['system'],'cab':str(cab),'sha256':row['sha256'],'success':res['Microsoft_FDICopy_success'],'errors':res['callback_errors'],'member_count':len(entries),'members_extracted':len(res['extracted']),'nonflat_or_unsafe_members_not_extracted':[x['name']for x in entries if x['name']not in safe]})
 assert res['Microsoft_FDICopy_success']and not res['callback_errors'],reports[-1]
 for e in res['extracted']:
  f=dest/(hashlib.sha256(e['name'].encode('utf-8')).hexdigest()+'.bin');b=f.read_bytes();record={'system':row['system'],'name':Path(e['name']).name,'member_name':e['name'],'path':str(f),'parent_cab':str(cab),'sha256':e['sha256'],'bytes':len(b)}
  if b.startswith(b'MSCF'):queue.append(record)
  if not b.startswith(b'MZ'):continue
  record['already_in_outer_inventory']=(row['system'],e['sha256'])in known
  try:
   fmt,bb=blocks(b);record['format']=fmt
   p=pefile.PE(data=b)if fmt=='PE'else None
   record['CAS_imports']=[{'dll':d.dll.decode(errors='replace'),'name':i.name.decode(errors='replace')}for d in getattr(p,'DIRECTORY_ENTRY_IMPORT',[])for i in d.imports if i.name and b'CompareExchange'in i.name]
   rels={e.rva for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type==3}if p else set()
   dirs=[(d.VirtualAddress,d.VirtualAddress+d.Size)for k,d in enumerate(p.OPTIONAL_HEADER.DATA_DIRECTORY)if k in [0,1,2,5,6,10,11,12]and d.VirtualAddress and d.Size]if p else []
   for label,base,buf,mode in bb:
    md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32 if mode==32 else capstone.CS_MODE_16);md.detail=True
    for m in re.finditer(rb'\x0f[\xb0\xb1]|\x0f\xc7[\x08-\x0f\x48-\x4f\x88-\x8f]',buf):
     at=base+m.start();over=next((r for r in rels if r<=at+1 and at<r+4),None);meta=any(a<=at<z for a,z in dirs)
     if over is not None or meta:continue
     i=next(md.disasm(buf[m.start():m.start()+16],at),None)
     if not i or'cmpxchg'not in i.mnemonic:continue
     sites.append({**record,'block':label,'mode':mode,'offset_or_rva':hex(at),'instruction':i.mnemonic+' '+i.op_str,'bytes':i.bytes.hex(),'context_hex':buf[max(0,m.start()-24):m.start()+40].hex(),'decision':'new nested raw candidate; not assumed executable'})
  except Exception as err:errors.append({**record,'error':repr(err)})
  files.append(record)
 print(row['system'],cab.name,'members',len(res['extracted']),flush=True)
(O/'nested-extraction.json').write_text(json.dumps(reports,indent=2));(O/'nested-MZ-inventory.json').write_text(json.dumps(files,indent=2));(O/'nested-CAS-candidates.json').write_text(json.dumps(sites,indent=2));(O/'nested-errors.json').write_text(json.dumps(errors,indent=2))
summary={'nested_containers_extracted':len(reports),'members_extracted':sum(x['members_extracted']for x in reports),'MZ_instances':len(files),'new_MZ_instances_vs_outer_inventory':sum(not x['already_in_outer_inventory']for x in files),'raw_nonrelocation_CAS_candidates':len(sites),'new_raw_candidates':sum(not x['already_in_outer_inventory']for x in sites),'CAS_imports':sum(len(x.get('CAS_imports',[]))for x in files),'errors':errors,'nonflat_members_not_extracted':sum(len(x['nonflat_or_unsafe_members_not_extracted'])for x in reports),'limits':'Actual MSCF containers found in the saved outer extraction, recursively followed by content signature. ASN.1 signed packages, arbitrary embedded executables, external install sources and runtime-generated code are not exhaustively decoded.'}
(O/'nested-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2),flush=True)
