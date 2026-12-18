"""Check the specialized bank-handler head against every captured FE-A3 event."""
from resources import O,sample
from model_review import z3
import gzip,json,struct,collections
case=O/'windows/fe-A3';counts=collections.Counter();mismatches=[];examples=[];banks=collections.Counter();chained=[]
pattern=bytes.fromhex('500f20d0c1e8102d000000007ce93d000000007de252ba000000002bd0')
for line in gzip.open(case/'full-generated-PF.jsonl.gz','rt'):
 r=json.loads(line);h=r['handler_entry'];raw=struct.pack('<8I',*h[51:59]);masked=bytearray(raw[:len(pattern)])
 for at in [8,15,23]:masked[at:at+4]=bytes(4)
 if bytes(masked)!=pattern:counts['other_handler_entries']+=1;continue
 counts['specialized_bank_handler_entries']+=1;S,N,A=[struct.unpack_from('<I',raw,at)[0] for at in [8,15,23]];bank=((r['fault'][10]>>16)-S)&0xffffffff;newbase=((A-bank)<<16)&0xffffffff
 if bank>=N or bank&0x80000000:
  # The actual JL/JGE head rejects these faults and chains to the prior handler.
  # Entering the specialized head is not evidence of taking its bank-update arm.
  counts['chained_nonbank_entries']+=1
  same=[r['pre'][i] for i in [13,16]]==[r['first_return'][i] for i in [13,16]]
  chained.append({'event':r['index'],'error':r['error'],'bank_signed':bank if bank<0x80000000 else bank-0x100000000,'branch':'JL previous_handler' if bank&0x80000000 else 'JGE previous_handler','segment_bases_unchanged':same})
  if not same:mismatches.append({'event':r['index'],'reason':'chained fault changed DS/ES outside bank contract'})
  continue
 counts['bank_update_arm_entries']+=1;banks[bank]+=1
 failures=[]
 if bank>=N or bank&0x80000000:failures.append('observed_handler_range_check_not_satisfied')
 if S>65535 or A>65535:failures.append('selector_high_value_out_of_range')
 if r['return_kind']!=1 or not r['retry_ok']:failures.append('first_return_or_retry')
 matched=0
 for selector,bi in [('DS',13),('ES',16)]:
  before=r['pre'][bi];after=r['first_return'][bi]
  expected=newbase if before==(S<<16) else before
  matched+=before==(S<<16)
  if after!=expected:failures.append(selector+'_bank_relation')
 if not matched:failures.append('no_matching_pre_segment')
 if failures:mismatches.append({'event':r['index'],'reasons':failures,'S':S,'A':A,'bank':bank,'before':[r['pre'][13],r['pre'][16]],'after':[r['first_return'][13],r['first_return'][16]]})
 counts['error_'+str(r['error'])]+=1
 if bank<16:counts['Cirrus_4bit_bank_index_representable']+=1
 if len(examples)<4:examples.append({'event':r['index'],'mutable_SUB_imm':hex(S),'aperture_MOV_imm':hex(A),'bank':bank,'new_segment_base':hex(newbase),'out_DX':hex(0x3ce),'out_AX':hex(9|((bank<<4)&255)<<8)})
# Only the actual four-bit Cirrus bank contract, not the broader aperture relation.
b=z3.BitVec('bank',32);p=z3.ULT(b,16);q=z3.Solver();q.add(p);assert q.check()==z3.sat
selector=z3.ZeroExt(24,z3.Extract(7,0,b<<4));decoded=z3.LShR(selector,4)
q.add(decoded!=b);assert q.check()==z3.unsat
dest=O/'bank-contract/Cirrus-four-bit-bank-selection.smt2';dest.write_text(q.to_smt2())
negative=z3.Solver();negative.add(b==16,decoded!=b);assert negative.check()==z3.sat
(O/'bank-contract/Cirrus-bank16-truncation-counterexample.smt2').write_text(negative.to_smt2())
result={'case':'fe-A3','counts':dict(counts),'bank_histogram':dict(banks),'relation_mismatches':mismatches,'chained_nonbank_events':chained,'examples':examples,'all_matching_events_satisfy_relation':not mismatches,'formal_domain':'SAT: bank<16; decoded port3CE index9 bank nibble equals bank. Unconditional bank<64 is rejected.','formal_query':'unsat','runtime_head_pattern':pattern.hex(),'runtime_template_observer_protection':{'handler_entry':hex(0xc00758c8),'mutable_SUB_immediate':[hex(0xc00758d0),hex(0xc00758d4)],'descriptor_base_byte_writes':[hex(0xc0075e94),hex(0xc0075e97)],'scope':'Addresses valid only in this captured runtime; self-modified SUB immediate is state, not a constant or free storage.'},'obligations_closed':'Finite branch-qualified selector-update relation and representable physical bank index; range-rejected entries are classified separately.','still_open':['packed VMM32 constructor ownership','all possible specialized callbacks and aliases','variant-specific fault contexts and concurrency','all code and data observers'],'Windows_or_PTE_modifications':False}
(O/'bank-event-certificate.json').write_text(json.dumps(result,indent=2));sample('all-bank-event-relations-reviewed',True);print(result,flush=True)
