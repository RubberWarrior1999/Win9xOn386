"""Append-only authorized extensions; the original pinned SESSION stays intact."""
from pathlib import Path
import json,hashlib,datetime
N=Path(__file__).resolve().parents[1]
def get_session():
 result=json.loads((N/'SESSION.json').read_text());original=hashlib.sha256((N/'SESSION.json').read_bytes()).hexdigest();applied=[]
 for path in sorted(N.glob('SESSION-EXTENSION-[0-9][0-9].json')):
  ext=json.loads(path.read_text());assert ext['SESSION_original_SHA256']==original
  assert datetime.datetime.fromisoformat(ext['previous_deadline_UTC'])==datetime.datetime.fromisoformat(result['deadline_UTC'])
  assert (datetime.datetime.fromisoformat(ext['deadline_UTC'])-datetime.datetime.fromisoformat(result['deadline_UTC'])).total_seconds()==ext['additional_seconds']
  result.update(deadline_UTC=ext['deadline_UTC'],closing_window_UTC=ext['closing_window_UTC'])
  applied.append({'path':path.name,'SHA256':hashlib.sha256(path.read_bytes()).hexdigest()})
 result['authorized_extensions']=applied;return result
