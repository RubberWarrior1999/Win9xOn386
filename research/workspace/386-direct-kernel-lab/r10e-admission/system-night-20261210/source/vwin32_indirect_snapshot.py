"""Read-only live PM API/table/callback snapshot from already certified VWIN32."""
from pathlib import Path
import json,struct
N=Path(__file__).resolve().parents[1]

def capture(reader,cr3,vbound):
 c=json.loads((N/'Me11-VWIN32-indirect-byte-contract.json').read_text());v=vbound['accepted'];base1=v['object1_base'];base6=v['Win32_table']-c['Win32_table'][1]
 assert base1>=0x80000000 and base6>=0x80000000
 raw,dw=reader.read(cr3,base1+c['DDB_offset']+0x20,4);pm=struct.unpack('<I',raw)[0];base5=pm-c['PM_API'][1];assert base5>=0x80000000
 bases={1:base1,5:base5,6:base6};expected=bytearray.fromhex(c['PM_API_bytes'])
 for f in c['PM_API_HIGHLOW_fields']:struct.pack_into('<I',expected,f['offset'],bases[f['target'][0]]+f['target'][1])
 code,cw=reader.read(cr3,pm,len(expected));assert code==expected,'live PM API prefix/relocations mismatch'
 table=bases[6]+c['switch_table'][1];raw,tw=reader.read(cr3,table,4*len(c['initial_switch_entries']));values=struct.unpack('<'+'I'*len(c['initial_switch_entries']),raw)
 initial=[bases[e['target'][0]]+e['target'][1] for e in c['initial_switch_entries']]
 worker=base1+c['compare_worker'][1]
 def classify(p):
  owners=[{'object':o,'offset':p-b} for o,b in bases.items() if b<=p<b+int(c['object_sizes'][str(o)])]
  return {'value':p,'known_module_owners':owners,'NULL':p==0,'points_into_exact32_changed_interval':worker+16<=p<worker+24}
 windows=[]
 for w in c['bounded_pointer_windows']:
  a=bases[w['object']]+w['offset'];data,walk=reader.read(cr3,a,w['length']);words=struct.unpack('<'+'I'*(w['length']//4),data)
  windows.append({'object':w['object'],'offset':w['offset'],'linear':a,'bytes':data.hex(),'words':[classify(p) for p in words],'walk':walk,'no_array_extent_claim':True})
 return {'explicit_CR3':cr3,'object_bases':bases,'DDB_PM_API_field_walk':dw,'PM_API':pm,'PM_API_code_bytes':code.hex(),'PM_API_walk':cw,
 'switch_table':table,'switch_walk':tw,'switch_entries':[classify(p) for p in values],
 'initial_switch_table_unchanged_at_snapshot':list(values)==initial,'bounded_pointer_windows':windows,
 'snapshot_only_no_lifetime_or_global_entry_closure':True,'RAM_or_disk_or_handler_written':False}
