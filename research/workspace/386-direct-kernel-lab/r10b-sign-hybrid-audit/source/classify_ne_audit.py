"""Content provenance, not the containing audit project's name, identifies an OS."""
from pathlib import Path
import json,collections
O=Path(__file__).resolve().parent.parent
a=json.loads((O/'NE-fastload-project-audit.json').read_text());stats=collections.defaultdict(collections.Counter)
for m in a['modules']:
    explicit={part.lower() for p in m['paths'] for part in Path(p).parts if part.lower() in ['98fe','98se','me']}
    m['containing_project_labels']=m['systems']
    if explicit:m['systems']=sorted(explicit);m['OS_attribution']='Byte-identical content has explicit9x source provenance; other-project copies do not become native NT findings.'
    for s in m['systems']:
        stats[s]['unique_NE']+=1
        if m['audit'].get('fastload_enabled'):stats[s]['enabled_fastload']+=1
        if m['audit'].get('issues'):stats[s]['incoherent_variants']+=1
a['summary_by_content_provenance']={s:dict(c) for s,c in stats.items()}
a['classification_note']='The inventory includes9x CAB-chain copies inside the Windows2000 audit folder. Their contents retain9x provenance. All original paths and initial labels remain recorded.'
(O/'NE-fastload-project-audit-classified.json').write_text(json.dumps(a,indent=2),encoding='utf-8')
print('Content-attributed fastload summary',a['summary_by_content_provenance'],flush=True)
