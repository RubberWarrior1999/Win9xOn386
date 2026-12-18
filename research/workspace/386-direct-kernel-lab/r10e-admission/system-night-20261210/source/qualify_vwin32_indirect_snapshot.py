"""Small RAM-only unit fixtures for newly added read-only VWIN32 snapshot."""
from pathlib import Path
import sys,json,struct,datetime,copy
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'));from vwin32_indirect_snapshot import capture
c=json.loads((N/'Me11-VWIN32-indirect-byte-contract.json').read_text());bases={1:0xc0100000,5:0xc0200000,6:0xc0300000};cr3=0x10000
v={'accepted':{'object1_base':bases[1],'Win32_table':bases[6]+c['Win32_table'][1]}}
class Reader:
 def __init__(self):
  self.mem={};pm=bases[5]+c['PM_API'][1]
  self.mem[bases[1]+c['DDB_offset']+0x20]=bytearray(struct.pack('<I',pm));code=bytearray.fromhex(c['PM_API_bytes'])
  for f in c['PM_API_HIGHLOW_fields']:struct.pack_into('<I',code,f['offset'],bases[f['target'][0]]+f['target'][1])
  self.mem[pm]=code
  self.mem[bases[6]+c['switch_table'][1]]=bytearray(struct.pack('<22I',*[bases[e['target'][0]]+e['target'][1] for e in c['initial_switch_entries']]))
  for w in c['bounded_pointer_windows']:self.mem[bases[w['object']]+w['offset']]=bytearray(w['length'])
 def read(self,pd,a,n):
  if pd!=cr3:raise ValueError('wrong explicit CR3 fixture')
  for b,data in self.mem.items():
   if b<=a and a+n<=b+len(data):return bytes(data[a-b:a-b+n]),[{'fixture':True,'CR3':pd,'linear':a,'bytes':n}]
  raise ValueError('unmapped fixture bytes')
tests=[];r=Reader();s=capture(r,cr3,v);assert s['initial_switch_table_unchanged_at_snapshot'] and len(s['switch_entries'])==22;tests.append('DDB-derived PM API and object6 switch entries')
assert all(x['no_array_extent_claim'] for x in s['bounded_pointer_windows']);tests.append('bounded windows make no array-length inference')
try:capture(r,0x20000,v)
except ValueError:tests.append('wrong CR3 rejected')
else:raise AssertionError('wrong CR3')
r=Reader();r.mem[bases[5]+c['PM_API'][1]][0]^=1
try:capture(r,cr3,v)
except AssertionError:tests.append('changed PM API bytes rejected')
else:raise AssertionError('bad prefix')
r=Reader();struct.pack_into('<I',r.mem[bases[1]+c['DDB_offset']+0x20],0,bases[5]+c['PM_API'][1]+1)
try:capture(r,cr3,v)
except ValueError:tests.append('wrong PM API pointer rejected')
else:raise AssertionError('wrong pointer')
r=Reader();interior=bases[1]+c['compare_worker'][1]+18;struct.pack_into('<I',r.mem[bases[6]+c['switch_table'][1]],0,interior);s=capture(r,cr3,v)
assert not s['initial_switch_table_unchanged_at_snapshot'] and s['switch_entries'][0]['points_into_exact32_changed_interval'];tests.append('modified switch/interior target detected without repair')
r=Reader();struct.pack_into('<I',r.mem[bases[6]+0x614],0,interior);s=capture(r,cr3,v);assert s['bounded_pointer_windows'][0]['words'][0]['points_into_exact32_changed_interval'];tests.append('interior callback pointer detected')
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'passed':len(tests),'controls':tests,'VM_started':False,'native_snapshot_pending':True}
p=N/'VWIN32-indirect-snapshot-qualification.json';assert not p.exists();p.write_text(json.dumps(r,indent=2));print(json.dumps({'passed':len(tests),'VM_started':False}))
