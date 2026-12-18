"""Preserve pinned report recipe; add independent Me10/instrument hash closeout."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
parent=N/'source/build_final_session_report.py';s=parent.read_text()
a='manifest=dict(UTC=now.isoformat()'
b="""assert read('Me10-preservation-closeout.json')['passed']
assert read('instrument-executables-closeout-integrity.json')['passed']
manifest=dict(UTC=now.isoformat()"""
assert s.count(a)==1;s=s.replace(a,b)
a="'Me11-PageLock-witness-identity.json',sys.argv[1],sys.argv[2]]"
b="'Me11-PageLock-witness-identity.json','Me10-preservation-closeout.json','instrument-executables-closeout-integrity.json',sys.argv[1],sys.argv[2]]"
assert s.count(a)==1;s=s.replace(a,b)
a='Las bases,packs ydestinos actuales conservan la reconstrucción byte a byte aceptada al inicio.'
b=a+' Me10-preservation-closeout.json verifica además el pack histórico Me10 y su base; su RAW ya no está presente y no se regeneró. instrument-executables-closeout-integrity.json confirma los hashes originales de los dos ejecutables de medición usados.'
assert s.count(a)==1;s=s.replace(a,b)
a='Fresh integrity result:'
b='Me10 delta/base and both measurement executables also pass separate fresh preservation checks; the absent historical Me10 RAW was not regenerated.\n\nFresh integrity result:'
assert s.count(a)==1;s=s.replace(a,b)
exec(compile(s,'final-report-plus-Me10-and-instrument-preservation','exec'),{'__file__':str(__file__),'__name__':'final_report_r2'})
