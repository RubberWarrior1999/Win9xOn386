"""Read-only stock Me initializer observation; no CPU or guest changes."""
from pathlib import Path
import json,struct
N=Path(__file__).resolve().parents[1]
M=next(x for x in json.loads((N/'Interlocked-init-selector-contract.json').read_text())['modules'] if x['system']=='me')
BASE=0xbff60000;ENTRY=BASE+int(M['entry_RVA'],16);RETURN=BASE+int(M['raw_direct_call_matches'][0],16)+5
EXPECTED=bytes.fromhex(M['original_hex'])

def classify(row):
 assert row['id']==30 and not row['unreadable']
 b=row['before'];assert len(b)==64
 assert b[1]==0 and b[5]==ENTRY and b[4]&0x40
 assert row['esp']==b[26] and row['cr3']==b[11]
 assert row['retpc']==RETURN and b[59]==RETURN
 assert struct.pack('<8I',*b[51:59])==EXPECTED[:32]
 result={'entry_CPL':b[0]&3,'entry_ESP':b[26],'DWORD_aligned':b[26]%4==0,'SS_base':b[19],'SS_limit':b[20],
  'SS_32bit':bool(b[21]&0x40),'CR0':b[9],'entry_IF':bool(b[7]&0x200),'CR3':row['cr3'],'returned':bool(row['returned']),
  'full_init_execution_or_exceptions_not_inferred_from_prefix':True}
 if row['returned']:
  a=row['after'];assert len(a)==64 and a[0]==b[0] and a[1]==0 and a[5]==RETURN and a[11]==b[11]
  assert a[26]==(b[26]+4)&0xffffffff and a[22]==row['retval']
  if row['retval']==4:route='stock slow dispatch retained (GetWinFlags AND4 nonzero)'
  elif row['retval']==M['pointers'][-1]['native_VA']:route='stock native pointers selected; their existing fallback JMP must be checked separately'
  else:route='unexpected return value; no route conclusion'
  result.update(return_EAX=row['retval'],return_FLAGS_low=a[7],route=route,inclusive_guest_ms=row['return_ms']-row['entry_ms'])
 return result

def capture(reader,cr3,rows):
 out={'recorded_rows':0,'accepted':[],'rejected':[],'live_full_window':None,'read_only':True,'host_counter_not_guest_patch':True}
 for r in rows:
  if r['id']!=30:continue
  out['recorded_rows']+=1
  try:out['accepted'].append({'index':r['index'],'observation':classify(r)})
  except (AssertionError,KeyError,TypeError,ValueError) as ex:out['rejected'].append({'index':r.get('index'),'reason':repr(ex)})
 try:
  b,w=reader.read(cr3,ENTRY,len(EXPECTED));out['live_full_window']={'equal_to_original':b==EXPECTED,'bytes':b.hex(),'walk':w}
 except (AssertionError,ValueError) as ex:out['live_full_window']={'unavailable':str(ex),'not_Windows_failure':True}
 out['selection_observed']=bool(out['accepted'])
 out['lifetime_alignment_guarantee_not_inferred_from_one_execution']=True
 return out
