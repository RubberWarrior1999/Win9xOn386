from pathlib import Path
import json
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab'
builder=(T/'win9x-r6-selector.py').read_text().replace("O=P/'r6/graphics-selector'","O=P/'r6/graphics-selector-strict'").replace("(P/'r6/arithmetic').glob","(P/'r6/arithmetic-v3').glob")
exec(compile(builder,'strict-fault-aware-GLU-selector','exec'),{'__name__':'strict_GLU_selector'})
rows=json.loads((P/'r6/graphics-selector-strict/build.json').read_text());assert len(rows)==3 and all(len(r['sites'])==3 and all(s['proof']['safe']for s in r['sites'])for r in rows)
compact=(T/'win9x-r6-compact-imports.py').read_text().replace("O=P/'r6/compact-imports'","O=P/'r6/compact-imports-strict'").replace("[('GLU','graphics-selector'),('XADD','second-pass/xadd')]","[('GLU','graphics-selector-strict')]")
exec(compile(compact,'strict-GLU-compact-metadata','exec'),{'__name__':'strict_GLU_compactor'})
report={'accepted_per_system':[s['rva']for s in rows[0]['sites']],'rejected_per_system':[94200,94286],'reason':'Previous ordinary control-flow flag proof did not treat possible memory faults as flag observers. The fixed-point fault-aware model rejects the two x3 sites. Only three x5 sites with all changed status bits killed before a fault/observer remain.','total_selected_sites':9,'old_revisions_retained':True}
(P/'r6/strict-GLU-final-review.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
