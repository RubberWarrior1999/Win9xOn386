from pathlib import Path
import json,sys,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'completion-review'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,capstone
MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True
inv=json.loads((P/'full-audit/instruction-candidates.json').read_text())
rem=json.loads((P/'indirect-review/remaining.json').read_text());ne=json.loads((O/'NE-expanded.json').read_text())
neindex={(r['system'],r['sha256'],str(s['segment'])+':'+s['offset']):s for r in ne for s in r['sites']}
calls=json.loads((O/'expanded-calls.json').read_text());build=json.loads((P/'r4/build.json').read_text());accepted={(r['system'],r['file'],s['call'])for r in build for s in r['sites']}
pending=[]
# Known enclosing decodes for six previously unresolved executable-section hits.
covers={('98fe','accwiz.exe',0x11cad):0x11cac,('98fe','ssscan.exe',0x64f5):0x64f3,('98se','initre~1.exe',0x311dd):0x311dc,('98se','ssscan.exe',0x64f5):0x64f3,('me','moviemk.exe',0x2eea7):0x2eea6,('me','msmsgs.exe',0x36c8c):0x36c8b}
for group,rows in rem.items():
 if not isinstance(rows,list):continue
 for old in rows:
  if 'cmpxchg'not in old['instruction_candidate']:continue
  x=dict(old);x['previous_group']=group;x['new_evidence']=None;x['decision']='No new replacement proof; preserve current behavior and retain the stated uncertainty.'
  if x['format']=='NE':
   s=neindex.get((x['system'],x['sha256'],x['location']))
   if s:
    x['updated_boundary_status']=s['status']
    if s['status']=='opcode bytes in bounded CS dispatch table':
     x['decision']='Data use established as bounded CS word dispatch entries; no CAS substitution. Actual original dispatch instructions tested separately.'
     x['new_evidence']={'table':s['table'],'fixture':'WIN87EM-table-tests.json'}
  elif x['format']=='PE'and (key:=(x['system'],x['file'],int(x['location'],0)))in covers:
   row=next(r for r in inv if r['system']==x['system']and r['sha256']==x['sha256']);p=pefile.PE(row['path']);a=covers[key];i=next(MD.disasm(p.get_data(a,15),a))
   assert i.address<int(x['location'],0)<i.address+i.size and 'cmpxchg'not in i.mnemonic
   x['new_evidence']={'covering_rva':hex(a),'instruction':i.mnemonic+' '+i.op_str,'bytes':i.bytes.hex(),'following':[{'rva':hex(j.address),'instruction':j.mnemonic+' '+j.op_str}for j in list(MD.disasm(p.get_data(a+i.size,30),a+i.size))[:6]],'scope':'identified local instruction decode; no claim to exclude arbitrary alternate overlapping entry'}
   x['decision']='Byte hit lies in the operand of the identified CALL/AND decode; no standalone CAS optimization is established here.'
  pending.append(x)
(O/'previous-pending-CAS-decisions.json').write_text(json.dumps(pending,indent=2))
newcalls=[]
for c in calls:
 if c['previously_listed']:continue
 x={k:v for k,v in c.items()if k not in ['prior','following','loop']};x['loop_kind']=c['loop']['kind']if c['loop']else None
 x['decision']='Accepted R4 protected LOCK SUB whole-loop fallback; exact register load/import identity and original helper contract checked.'if(c['system'],c['file'],int(c['call_rva'],0))in accepted else'Preserve 64-bit comparison and width; no equivalent single 32-bit atomic operation established.'if'64'in c['API']else'No pure retry found at this call. Preserve the conditional CompareExchange; an unconditional update is not justified.'
 newcalls.append(x)
(O/'new-call-decisions.json').write_text(json.dumps(newcalls,indent=2))
raw=json.loads((O/'kernel-segmented-raw-CAS.json').read_text());rawdec=[]
offsets={'amsint.mpd':-2,'cinemst2.sys':-1,'ee16.sys':-2,'asc3550.mpd':-2,'usbstor.sys':-1,'avc.sys':-1,'ltmdmnt.sys':-2,'ltmdmntt.sys':-2,'lne100tx.sys':-2,'atmuni.sys':-1,'tcpip.sys':-1}
for x in raw:
 if x['already_in_linear_instruction_inventory']:continue
 y={k:v for k,v in x.items()if k not in ['loop_candidate','context_hex']};lp=x['loop_candidate'];y['raw_loop_decode_complete']=lp['boundary_complete']if lp else None
 y['decision']='No confirmed standalone CAS or equivalent unconditional native operation; preserve bytes until code/data boundaries are established.'
 if lp and not lp['boundary_complete']:y['decision']='Reject this raw backedge as a CAS retry: the proposed body does not decode completely to the atomic candidate. This alone does not classify every byte in the surrounding region.'
 if x['format']=='PE':
  at=int(x['opcode'],0);row=next(r for r in inv if r['system']==x['system']and r['sha256']==x['sha256']);p=pefile.PE(row['path'])
  delta=offsets.get(x['file'])
  if x['file']in ['cbmdmkxx.sys','r2mdmkxx.sys']:delta=-1 if x['rva_or_offset']=='0x17feb'else-2
  if delta is not None:
   i=next(MD.disasm(p.get_data(at+delta,15),at+delta))
   assert i.address<at<i.address+i.size and 'cmpxchg'not in i.mnemonic,(x['file'],x['rva_or_offset'],i.mnemonic,i.op_str)
   y['enclosing_decode']={'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str,'bytes':i.bytes.hex()}
   y['decision']='Operand/ModRM/SIB byte in an identified ordinary instruction decode; no standalone CAS substitution is warranted. Runtime coverage is not claimed.'
 rawdec.append(y)
(O/'new-raw-decisions.json').write_text(json.dumps(rawdec,indent=2))
wide=json.loads((O/'CMPXCHG8B-candidates.json').read_text())
for x in wide:
 if x['file']=='dirapi.dll':
  x['decision']='Operand of direct CALL at RVA 0x851a in the identified local decode.'
 elif x['file']=='imaging.dll':x['decision']='Unresolved code/data boundary in opaque bytes. No rewrite.'
 elif x['file']=='oledb32.dll':x['decision']='Actual 64-bit retry updates multiple fields including a changing high-word counter and compares both halves. No equivalent single 32-bit LOCK/XCHG operation; preserve original width and algorithm.'
 elif x['file']=='tcpip.sys':x['decision']='64-bit CAS clears both halves subject to a low-half zero guard and retries with returned full old value. A 32-bit XCHG or two separately atomic stores is not equivalent.'
(O/'CMPXCHG8B-decisions.json').write_text(json.dumps(wide,indent=2))
user=json.loads((P/'toggle-cas-review/user-site-coverage.json').read_text())
for x in user:
 lp=x['loop']
 x['decision']='Existing conditional CAS/helper behavior retained; no newly proved native operation in this pass.'
 if lp:
  x['decision']='Keep algorithm guards, ordering and live results. Existing conditional/state/publication decisions remain in force.'if lp['kind']not in ['fixed-value-retry-candidate','straight-register-and-local-stack-loop: needs dataflow proof']else'Existing candidate requires target identity and complete result/flag contract; not promoted without proof.'
 x['previous_reports']=['user-cas-review/site-decisions.json','user-cas-review/caller-decisions.json','fixed-cas-review/README-EN.md','bit-cas-review/site-decisions.json','toggle-cas-review/summary.json']
(O/'user-CAS-reconciliation.json').write_text(json.dumps(user,indent=2))
summary={'previous_pending_CAS_records_reviewed':len(pending),'previous_unresolved_CAS_records':sum(x['previous_group']=='unresolved_boundaries_or_paths'for x in pending),'previous_tentative_pointer_CAS_records':sum(x['previous_group']!='unresolved_boundaries_or_paths'for x in pending),'new_dispatch_data_roles':sum(x['format']=='NE'and x.get('updated_boundary_status')=='opcode bytes in bounded CS dispatch table'for x in pending),'previous_PE_hits_with_enclosing_operand_decode':sum(x['format']=='PE'and x['new_evidence']is not None for x in pending),'new_raw_CAS_positions_reviewed':len(rawdec),'new_PE_kernel_hits_with_enclosing_decode':sum('enclosing_decode'in x for x in rawdec),'new_raw_backedges_rejected_for_incomplete_body':sum(x['raw_loop_decode_complete']is False for x in rawdec),'expanded_calls_new':len(newcalls),'expanded_calls_new_accepted_loops':sum('Accepted R4'in x['decision']for x in newcalls),'user_CAS_positions_reconciled':len(user),'exhaustive_all_paths_proved':False,'scope':'Reconciliation of the finite inventories and newly discovered byte/call positions. An operand decode is an identified interpretation, not a proof against arbitrary overlapping entry or generated code. Unknown code/data roles, conditional algorithms and unsupported 64-bit reductions are retained explicitly.'}
(O/'decision-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))

