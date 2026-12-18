from pathlib import Path
import json,sys,types,collections,time
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/bswap-pairs';O.mkdir(parents=True,exist_ok=True)
reader=types.ModuleType('reader');src=(T/'win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0];exec(compile(src,'binary-code-block-reader','exec'),reader.__dict__)
capstone=reader.capstone;C=capstone.x86
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());groups=collections.defaultdict(list)
for row in rows:groups[row['sha256']].append(row)
priority=['vga.drv','dibeng.dll','tcpip.sys','mstcp.dll','vtcp.386','vip.386','vnbt.386','msafd.dll','wsock32.dll']
patched=collections.defaultdict(set)
for path in [P/'r2/PE/build.json',P/'r3/PE/build.json']:
 if not path.exists():continue
 for r in json.loads(path.read_text()):
  sha=r.get('original_sha256')
  for s in r.get('sites',[]):
   for i in reader.details[32].disasm(bytes.fromhex(s.get('original_span','')),s['entry_rva']):
    if i.mnemonic=='bswap':patched[sha].add(i.address)
def fault(i):
 if i.mnemonic=='lea':return False
 if any(o.type==C.X86_OP_MEM for o in i.operands):return True
 if i.mnemonic.startswith(('push','pop','ins','outs','movs','stos','lods','scas','cmps')):return True
 if i.mnemonic in ['enter','leave','div','idiv','int','int3','into','bound','aam','lds','les','lfs','lgs','lss','cli','sti','hlt']:return True
 if i.mnemonic=='mov'and any(x in i.op_str.replace(',',' ').split()for x in ['cs','ds','es','ss','fs','gs','cr0','cr2','cr3','cr4','dr0','dr1','dr6','dr7']):return True
 return False
def rec(i):return {'address':i.address,'bytes':bytes(i.bytes).hex(),'instruction':i.mnemonic+' '+i.op_str,'potential_exception_checkpoint':fault(i)}
reports=[];started=time.monotonic()
for n,(sha,aliases)in enumerate(sorted(groups.items(),key=lambda x:not any(r['name'].lower()in priority for r in x[1])),1):
 row=aliases[0];rawsites=[s for s in row['sites']if s['instruction'].startswith('bswap ')]
 if not rawsites:continue
 pairs=[];starts=[];partial=[];blocks=list(reader.blocks(row,Path(row['path']).read_bytes()))
 for block in blocks:
  relevant=[s for s in rawsites if s['block']==block['label']];buf=block['buffer'];base=block['base'];md=reader.details[block['mode']]
  # Direct branch/call destinations are exclusions, not a claim that indirect entries are resolved.
  targets=set()
  for a,z,mn,op in reader.mds[block['mode']].disasm_lite(buf,base):
   if mn.startswith(('j','loop'))or mn in ['call','lcall']:
    try:targets.add(int(op,0))
    except ValueError:pass
  for s in relevant:
   address=int(s['address'],0);seq=[]
   for i in md.disasm(buf[address-base:address-base+1024],address):
    if i.mnemonic.startswith(('j','loop'))or i.mnemonic in ['call','lcall','ret','retf','iret','iretd','int','int3','hlt']:break
    seq.append(i)
    if len(seq)>=128:break
   if not seq or seq[0].mnemonic!='bswap':continue
   confirmed=address in patched[sha]if row['format']=='PE'else address in(block['strong']or set())
   starts.append({'block':block['label'],'address':address,'register':seq[0].op_str,'mode':block['mode'],'boundary_confirmed':confirmed,'context_truncated':len(seq)>=128 or bool(seq and seq[-1].address+seq[-1].size>=address+1024)})
   if len(seq)>1 and seq[1].mnemonic in ['shl','shr','sar','rol','ror','and','or','xor','mov','movzx','movsx']:
    partial.append({'block':block['label'],'address':address,'boundary_confirmed':confirmed,'sequence':[rec(i)for i in seq[:3]],'status':'Pattern only; partial-use and incoming/fault-state proofs required.'})
   others=[j for j,i in enumerate(seq)if j and i.mnemonic=='bswap']
   if not others:continue
   # Pair with the next same-register BSWAP; retain all group members for review.
   same=next((j for j in others if seq[j].op_str==seq[0].op_str),None)
   j=same if same is not None else others[0];window=seq[:j+1];reg=seq[0].op_str
   checkpoints=[rec(i)for i in window[1:-1]if fault(i)]
   writes=[];reads=[]
   for i in window[1:-1]:
    rr,ww=i.regs_access();namesr={i.reg_name(x)for x in rr};namesw={i.reg_name(x)for x in ww}
    if reg in namesw:writes.append(i.address)
    if reg in namesr:reads.append(i.address)
   interior=[x for x in targets if address<x<window[-1].address+window[-1].size]
   covered=any(x in block['covered']for x in range(address,window[-1].address+window[-1].size))
   mn=[i.mnemonic for i in window]
   if j==1 and same==1:kind='adjacent cancellation'
   elif j==2 and same==2 and mn[1]in ['and','or','xor']:kind='logical conjugation'
   elif j==2 and same==2 and mn[1]in ['rol','ror']:kind='rotation conjugation'
   elif j==2 and same==2 and mn[1]in ['shl','shr','sar','shld','shrd']:kind='shift conjugation'
   elif not reads and not writes and same is not None:kind='independent intervening operations'
   elif checkpoints:kind='memory/exception-crossing pair'
   else:kind='general register transform'
   reasons=[]
   if not confirmed:reasons.append('Unconfirmed executable boundary/reachability')
   if checkpoints:reasons.append('Intermediate fault can observe the byte-reversed register and original EFLAGS/stack; final-state equivalence is insufficient')
   if interior:reasons.append('Known entry into the window interior')
   if covered:reasons.append('Relocation/fixup intersects the window')
   reasons.append('Indirect/shared entries, debug traps and full transformed EFLAGS not yet certified; no automatic fusion')
   pairs.append({'block':block['label'],'mode':block['mode'],'address':address,'end':window[-1].address+window[-1].size,'register':reg,'same_register':same is not None,'kind':kind,'boundary_confirmed':confirmed,'sequence':[rec(i)for i in window],'all_BSWAPs_in_bounded_straight_line':[i.address for i in seq if i.mnemonic=='bswap'],'fault_checkpoints':checkpoints,'interior_direct_targets':sorted(interior),'fixup_overlap':covered,'reads_of_register':reads,'writes_of_register':writes,'decision':'not integrated','reasons':reasons})
 report={'sha256':sha,'aliases':aliases,'source':row['path'],'format':row['format'],'BSWAP_starts':starts,'pairs':pairs,'partial_or_shift_followups':partial,'scope':'Up to 128 instructions/1024 bytes from each prior BSWAP candidate until a control transfer; direct/shared entries and intermediate exceptions conservatively exclude fusion. Raw candidate decoding is not proof of executable code. Compressed/generated code and unresolved indirect flow remain outside certified coverage.'}
 (O/(sha+'.json')).write_text(json.dumps(report,indent=2));reports.append(report)
 if len(reports)%25==0:print('BSWAP modules',len(reports),'seconds',round(time.monotonic()-started),flush=True)
summary={'modules_with_raw_BSWAP_candidates':len(reports),'raw_BSWAP_starts':sum(len(r['BSWAP_starts'])for r in reports),'confirmed_BSWAP_starts':sum(s['boundary_confirmed']for r in reports for s in r['BSWAP_starts']),'pair_windows':sum(len(r['pairs'])for r in reports),'same_register_pair_windows':sum(s['same_register']for r in reports for s in r['pairs']),'kinds':dict(collections.Counter(s['kind']for r in reports for s in r['pairs'])),'windows_crossing_fault_checkpoints':sum(bool(s['fault_checkpoints'])for r in reports for s in r['pairs']),'confirmed_pair_windows':sum(s['boundary_confirmed']for r in reports for s in r['pairs']),'new_fusions_integrated':0,'priority_modules':[{'names':list({a['name']for a in r['aliases']}),'sha256':r['sha256'],'pairs':len(r['pairs']),'confirmed_pairs':sum(s['boundary_confirmed']for s in r['pairs'])}for r in reports if any(a['name'].lower()in priority for a in r['aliases'])],'counts':'Globally unique source hashes; overlapping windows are not independent optimization sites. No NT4/XP/2003 inference is treated as a Win9x proof.'}
(O/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
