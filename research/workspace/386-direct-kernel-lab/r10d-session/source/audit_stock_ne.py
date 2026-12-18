"""Revalidate retained stock-file constructor choices without rebuilding binaries."""
from resources import P,O
import sys,json,hashlib,struct
sys.path.insert(0,str(P/'r10b-sign-hybrid-audit/source'))
from ne_fastload import audit
prior=json.loads((P/'r10c-generated-code-contracts/constructor-candidates.json').read_text());rows=[]
for c in prior['candidates']:
 path=c['candidate'];data=open(path,'rb').read();h=hashlib.sha256(data).hexdigest();assert h==c['SHA256'];a=audit(data);assert a['status']=='coherent',a['issues'];n=a['NE_offset'];entry=n+struct.unpack_from('<H',data,n+4)[0];entrysize=struct.unpack_from('<H',data,n+6)[0]
 rows.append({'system':c['system'],'source':path,'sha256':h,'byte_exact_stock_module':True,'audit':a,'entry_table_sha256':hashlib.sha256(data[entry:entry+entrysize]).hexdigest(),'NE_header_sha256':hashlib.sha256(data[n:n+64]).hexdigest(),'payloads_and_fixups_revalidated':True,'runtime_scope':{'98fe':'FE-A1/A2/A3 stock module, Cirrus8bpp, exact finite pixel regression in A3','98se':'No installed disk available; no new runtime test','me':'Me-A1 VGA4bpp only; qualified DIBENG calls; Cirrus installation remains incomplete'}[c['system']],'whole_stock_selection_not_inplace_tail_reclamation':True})
(O/'stock-NE-constructor-audit.json').write_text(json.dumps({'rows':rows,'all_coherent':True,'files_rebuilt':0,'ISO_changes':0,'claim':'Physical segment/fixup bounds and chain coherence, exact entry/header/payload hashes. Runtime descriptors and every indirect entry require separate evidence.'},indent=2));print([(r['system'],r['audit']['status'],len(r['audit']['segments'])) for r in rows],flush=True)
