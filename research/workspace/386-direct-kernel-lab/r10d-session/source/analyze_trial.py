"""Read closed trial disks and stream full PF contexts, retaining counterexamples."""
from pathlib import Path
import sys,json,struct,gzip,hashlib,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10d-session'
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));from capstone import *
from capstone.x86 import *
M={m:Cs(CS_ARCH_X86,CS_MODE_32 if m==32 else CS_MODE_16) for m in [16,32]}
for md in M.values():md.detail=True
def main(tag):
 case=O/'windows'/tag;result=json.loads((case/'results.json').read_text());assert result['outcome']=='workload_completed'
 prep=json.loads((case/'preparation.json').read_text());uid=prep['run_id']
 if (case/'disk.img').exists():
  f=fat_class()(case/'disk.img')
  try:matrix=f.read('R10MATRX.BIN');extra=f.read('R10DEXT.BIN')
  finally:f.close()
 else:matrix=(case/'matrix-result.bin').read_bytes();extra=(case/'extended-result.bin').read_bytes()
 (case/'matrix-result.bin').write_bytes(matrix);(case/'extended-result.bin').write_bytes(extra)
 assert matrix[8:24].hex()==uid and extra[8:24].hex()==uid and extra[:8] in [b'R10DEXT\0',b'R10DPX2\0']
 count,width=struct.unpack_from('<2I',extra,24);assert width in [40,44] and count<=80;pixel_version=extra[:8]==b'R10DPX2\0';assert pixel_version==(width==44);header_size=64 if pixel_version else 32
 rows=[dict(zip(['phase','case','kind','width','height','ROP','actual_hash','expected_hash','API_error_delta','oracle']+(['pixel_mismatches'] if pixel_version else []),struct.unpack_from('<'+'I'*(width//4),extra,header_size+width*j))) for j in range(count)]
 for r in rows:r['match']=r['actual_hash']==r['expected_hash'] and r.get('pixel_mismatches',0)==0
 # Preserve historical signed headers separately; compare actual49 matrix rows.
 reference=P/'r10c-generated-code-contracts/windows/original-am386/matrix-result.bin'
 if not reference.exists():reference=B/'generated-block-retired/original-am386/matrix-result.bin'
 old=reference.read_bytes() if reference.exists() else b''
 if not old:
  reference=P/'r10c-generated-code-contracts/windows/original-am386/disk.img'
  historical=fat_class()(reference)
  try:old=historical.read('R10MATRX.BIN')
  finally:historical.close()
 assert old[:8]==matrix[:8] and struct.unpack_from('<2I',old,24)==(49,32)
 graphics={'run_id':uid,'records':count,'expected_records':80,'all_80_completed':count==80,'hash_matches':sum(r['match'] for r in rows),'API_error_deltas':sum(r['API_error_delta'] for r in rows),'records_by_phase':dict(collections.Counter(r['phase'] for r in rows)),'oracle_counts':dict(collections.Counter(r['oracle'] for r in rows)),'old49_reference_path':str(reference),'old49_payload_match_ignoring_UID':matrix[24:]==old[24:],'old49_reference_sha256':hashlib.sha256(old).hexdigest(),'old49_row_differences':[j for j in range(49) if matrix[32+32*j:64+32*j]!=old[32+32*j:64+32*j]],'exact_BGR_pixel_comparison':pixel_version,'pixels_compared':count*8192 if pixel_version else None,'pixel_mismatches':sum(r.get('pixel_mismatches',0) for r in rows) if pixel_version else None,'comparator_selftest':list(struct.unpack_from('<4I',extra,32)) if pixel_version else None,'comparator_selftest_status':struct.unpack_from('<I',extra,56)[0] if pixel_version else None,'rows':rows,'hashes_are_finite_regression_not_full_pixel_equality_proof':True}
 (case/'graphics-analysis.json').write_text(json.dumps(graphics,indent=2),encoding='utf-8')
 counts=collections.Counter();instructions=collections.Counter();divergences=collections.Counter();examples=[];pfkeys=collections.Counter();ptechanges=collections.Counter();pre_pages=collections.Counter()
 flag_changes=collections.Counter();segment_changes=collections.Counter();flag_examples=[];observer_sha=json.loads((case/'run-started.json').read_text())['observer_sha256'];v2=any((O/r/'build.json').exists() and json.loads((O/r/'build.json').read_text()).get('exe_sha256')==observer_sha and json.loads((O/r/'build.json').read_text()).get('flags_materialized_without_state_writes') for r in ['emulator-v2','emulator-v3'])
 pre_names=['eax','ecx','edx','ebx','esp','ebp','esi','edi']
 for line in gzip.open(case/'full-generated-PF.jsonl.gz','rt'):
  r=json.loads(line);a=r['pre'];b=r['fault'];c=r['first_return'];counts['records']+=1;counts['error_'+str(r['error'])]+=1;counts['return_kind_'+str(r['return_kind'])]+=1;counts['retry_'+str(r['retry_seen'])+'_'+str(r['retry_ok'])]+=1
  mode=32 if a[4]&0x40 else 16;raw=struct.pack('<8I',*a[51:59]);ins=next(M[mode].disasm(raw,a[5],count=1),None);name=(ins.mnemonic+' '+ins.op_str) if ins else '<undecodable>';instructions[name]+=1
  pfkeys[(a[0],a[1],a[5],r['error'],b[10]&~4095)]+=1
  ds=[n for i,n in enumerate(pre_names,22) if a[i]!=c[i]]
  df=bool(a[7]&0x400)!=bool(c[7]&0x400)
  if ds or df:
   divergences[','.join(ds)+('/DF' if df else '')]+=1
   if len(examples)<20:examples.append({'index':r['index'],'instruction':name,'changed_GPR':ds,'DF_changed':df,'pre':a,'fault':b,'first_return':c})
  pt=r['fault_page_at_return'];ptechanges[(hex(b[35]),hex(b[37]),hex(pt[1]),hex(pt[3]))]+=1
  # Recover a true pre-op target PTE only when an already recorded page matches.
  extras=r.get('pre_extra_pages',[]);pages=[a[38:42],a[42:46],a[46:50]]+[extras[j:j+4] for j in range(0,len(extras),4)]
  changes=[n for j,n in [(12,'DS'),(13,'DSbase'),(14,'DSlimit'),(15,'ES'),(16,'ESbase'),(17,'ESlimit')] if a[j]!=c[j]];segment_changes[','.join(changes) or 'none']+=1
  if v2 and (a[7]^c[7])&0x8d5:
   flag_changes[hex((a[7]^c[7])&0x8d5)]+=1
   if len(flag_examples)<10:flag_examples.append({'index':r['index'],'PC':hex(a[5]),'before':hex(a[7]),'after':hex(c[7])})
  matches=[q for q in pages if q[0]==b[34] and q[2]==b[36]]
  pre_pages['pre_operand_page_available' if matches else 'pre_operand_page_not_captured']+=1
 summary={'scope':json.loads((case/'full-PF-scope.json').read_text()),'counts':dict(counts),'instruction_counts':dict(instructions),'distinct_site_error_page_keys':len(pfkeys),'full_GPR_or_DF_return_divergences':dict(divergences),'divergence_examples':examples,'pre_target_page_capture':dict(pre_pages),'PDE_PTE_transitions':[{'fault_PDE':k[0],'fault_PTE':k[1],'return_PDE':k[2],'return_PTE':k[3],'count':v} for k,v in ptechanges.items()],'error5_or7_is_not_automatically_COW':True,'arithmetic_flags_materialized_read_only':v2,'arithmetic_flag_return_changes':dict(flag_changes),'flag_change_examples':flag_examples,'segment_base_return_changes':dict(segment_changes),'raw_lazy_arithmetic_flags_not_yet_certified':not v2,'intermediate_memory_and_all_consumers_not_closed':True}
 (case/'full-PF-analysis.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
 print('Graphics', {k:v for k,v in graphics.items() if k not in ['rows','old49_reference_path']},flush=True);print('PF',{k:v for k,v in summary.items() if k not in ['PDE_PTE_transitions','divergence_examples','scope']},flush=True)
if __name__=='__main__':main(sys.argv[1])
