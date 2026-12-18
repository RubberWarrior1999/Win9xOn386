from vm_support import P,O
import json,csv,hashlib
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
from pathlib import Path
def digest(p):return hashlib.file_digest(Path(p).open('rb'),'sha256').hexdigest()
counts={}
for name,wanted in [('candidates',22),('measurements',56),('frequencies',170),('helper-queue',10),('allocation',33),('resources',63)]:
 with(O/'catalogue'/(name+'.csv')).open(newline='',encoding='utf-8')as f:rows=list(csv.DictReader(f))
 assert len(rows)==wanted,(name,len(rows));counts[name]=len(rows)
assert read(O/'priority-catalogue.json')['counts']=={'proved_advantage_alternatives':22,'distinct_USE16_sequences':9,'full_state_UNSAT_proofs':9,'independent_machine_pairs':2304}
assert all(r['full_state_proof']['equivalence']=='unsat'for r in read(O/'priority-catalogue.json')['distinct_sequences'])
machine=read(O/'block2194-machine-tests.json');assert machine['passed']and machine['random_state_pairs']==507 and len(machine['fault_and_restart_pairs'])==4
rom=read(O/'block2194-fault-ROM-final-r2/386/results.json');assert rom['passed']and rom['fault_pairs']==6 and rom['faults_retried']==12 and not rom['Windows_handler_certification']
profiles=[]
for s in ['98fe','me']:
 for rev in ['r3','r4','r5','r6','r7']:
  f=O/'windows-profiles'/(s+'-386-'+rev)/'profile-results.json';d=read(f);assert d['info']['cpu_hz']==40000000 and not d['host_window_visible'];assert all(p['done']==1 for p in d['phases']);errors=[p['API_errors']for p in d['phases']];assert errors==([0,0,8,0,0,0]if rev in['r4','r7']else[0,0,0]);assert all(not p['stats']['overflow']for p in d['phases']);profiles.append({'system':s,'run':rev,'sha256':digest(f),'API_errors_by_phase':errors})
 a=read(O/'windows-profiles'/(s+'-386-r5')/'profile-results.json');b=read(O/'windows-profiles'/(s+'-386-r6')/'profile-results.json');expected=16 if s=='98fe'else 8;assert a['boot']['qualified'][2]['retired_entries']==b['boot']['qualified'][2]['retired_entries']==expected
 a=read(O/'windows-profiles'/(s+'-386-r7')/'profile-results.json');phase=next(p for p in a['phases']if p['phase']==3);assert phase['sites'][1]['retired_entries']==7 and phase['sites'][3]['retired_entries']==0
for r in read(O/'preservation-verification.json')['files']:assert digest(r['path'])==r['expected']
for r in read(O/'tools/prover-manifest.json')['files']:assert digest(O/'tools/python'/r['path'])==r['sha256']
repro=read(P/'r10-reproduction-proofcheck-permanent/priority-catalogue.json');assert repro['counts']['full_state_UNSAT_proofs']==9 and repro['counts']['independent_machine_pairs']==2304
cleanup=read(O/'private-cleanup-report.json');assert len(cleanup['removed_files'])==12 and all(r['removed']and not Path(r['path']).exists()for r in cleanup['removed_files']);assert all(Path(p).exists()for p in cleanup['retained_private_HDDs'])
allocation=read(O/'resource-allocation.json');assert allocation['certified_arena_bytes']==609 and not allocation['deployable_model']['selected']and allocation['tests']['status']=='passed'
assert allocation['tests']['targeted_constraint_tests']==8
spanish=(O/'README-ES.md').read_text(encoding='utf-8');english=(O/'README-EN.md').read_text(encoding='utf-8')
assert 'auditoría'in spanish and 'ocho pruebas de restricciones'in spanish and 'eight targeted constraint tests'in english
assert not any(bad in spanish+english for bad in ['\u00c3','\u00e2\u20ac','\u00c2\u00bf'])
result={'passed':True,'CSV_rows':counts,'completed_Windows_profiles':profiles,'repeated_GDI_counts':{'FE_two_boot_trace':16,'Me_two_boot_trace':8},'DIB32_diagnostic_entries_per_OS':7,'DIB32_OR_path_entries_per_OS':0,'DIB32_API_failures_per_OS':8,'DIB32_excluded_from_successful_throughput':True,'all_prior_media_catalogue_and_emulator_hashes_unchanged':True,'permanent_Z3_package_verified':True,'fresh_output_proof_reproduction_passed':True,'new_full_orchestrator_end_to_end_run':False,'real_86Box_fault_pairs':6,'Unicorn_operand_fault_pairs':4,'experimental_Windows_changes_promoted':0,'latest_ISOs_modified':0,'cleanup_bytes_released':cleanup['bytes_released'],'SE_runtime_profile':None,'SE_disk_user_confirmed_unavailable':True}
(O/'FINAL-VERIFICATION.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print('Final verification passed:',counts,'; prior media unchanged; no experimental promotion',flush=True)
