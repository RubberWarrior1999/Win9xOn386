"""Preserve R3's constructor and add an automatic NE finalization gate in R10b."""
from pathlib import Path
O=Path(__file__).resolve().parent.parent;P=O.parent
s=(P/'r3/source/win9x-r3-native.py').read_text(encoding='utf-8')
s=s.replace("O=P/'r3/native'","O=P/'r10b-sign-hybrid-audit/build-fastload-ne/native'")
s=s.replace('import collections,importlib.util,json,struct,sys','import collections,importlib.util,json,struct,sys\nfrom ne_fastload import finalize as finalize_ne, audit as audit_ne')
needle="  struct.pack_into('<I',b,h+8,0);dest=O/row['system']/row['name'];"
assert needle in s
s=s.replace(needle,"  b,fastload_report=finalize_ne(bytes(b), 'reconstruct' if audit_ne(bytes(b))['fastload_enabled'] else 'conventional');b=bytearray(b)\n  fastload_dir=O/row['system'];fastload_dir.mkdir(parents=True,exist_ok=True);(fastload_dir/(row['name']+'.fastload.json')).write_text(json.dumps(fastload_report,indent=2),encoding='utf-8')\n"+needle,1)
s=s.replace("O.mkdir(parents=True,exist_ok=True)","O.mkdir(parents=True,exist_ok=True)",1)
# Only the NE construction is needed; the old VxD review remains read-only history.
s=s.split('# Review ordinary VxD decoding')[0]+"\n(O/'build.json').write_text(json.dumps(reports,indent=2),encoding='utf-8')\n"
(O/'source/win9x-r3-native-fastload.py').write_text(s,encoding='utf-8')
print('Created private NE constructor with mandatory fastload auditing',flush=True)
