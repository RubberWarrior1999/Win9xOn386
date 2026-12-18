"""Regression controls for the signed native AV witness and observed Me exit."""
from pathlib import Path
import json,datetime,copy
S=Path(__file__).resolve().parents[1]
uid='ae0fa70bd2ab1e5f5fd8ff0ae818c5e5'
good=dict(created=True,wait=0,exit=0xffffffff,bytes=80,magic=0x10e5fa17,version=2,pid=123,child_pid=123,
 exception=0xc0000005,address=0xbff64389,eip=0xbff64389,parameters=2,access=1,target=0x770000,
 allocated_target=0x770000,cs=0x16f,stage=0x726f6361,UID=uid)
def accept(r):
 return (r['created'] and r['wait']==0 and r['exit'] in [0xc0000005,0xffffffff] and r['bytes']==80 and
 r['magic']==0x10e5fa17 and r['version']==2 and r['pid']==r['child_pid'] and r['exception']==0xc0000005 and
 r['address']==r['eip'] and r['parameters']==2 and r['access']==1 and r['target']!=0 and r['target']==r['allocated_target'] and
 r['cs']&3==3 and r['stage']==0x726f6361 and r['UID']==uid)
rows=[]
for code in [0xffffffff,0xc0000005]:
 r=dict(good,exit=code);assert accept(r);rows.append(dict(case='documented_witness_exit_'+hex(code),accepted=True))
for key,value in dict(created=False,wait=258,exit=0xdead2001,bytes=79,magic=0,version=1,pid=124,exception=0xc000001d,
 address=0x400000,parameters=1,access=0,target=0,allocated_target=0x771000,cs=0x28,stage=0,UID='00'*16).items():
 r=dict(good);r[key]=value;assert not accept(r),(key,value);rows.append(dict(case='reject_'+key,accepted=False))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),controls=rows,passed=len(rows),
 native_evidence=str(S/'Me12-closed-disk-and-fault-audit.json'),
 scope='Diagnostic predicate only; not Windows exception recovery certification or optimization admission')
(S/'RO-diagnostic-R3-regression.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(passed=len(rows))))
