from pathlib import Path
import sys,json,hashlib
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');BASE=P/'r10-performance-integration';O=P/'r10b-sign-hybrid-audit'
sys.path.insert(0,str(BASE/'tools/python'));import z3
sys.path.insert(0,str(P/'r9-maximum-performance/source'));import full_ssa as S
S.O=O
def save(name,data):
 p=O/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,indent=2),encoding='utf-8')
def sha(path):return hashlib.file_digest(Path(path).open('rb'),'sha256').hexdigest()
