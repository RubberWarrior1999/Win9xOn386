"""Cross-artifact checks, independent of the CSV authoring runtime."""
from pathlib import Path
import json,csv,hashlib,collections
R=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab/r9-maximum-performance')
def read(p):return json.loads(p.read_text())
def main():
 summary=read(R/'catalog/summary.json');rows=list(csv.DictReader((R/'catalog/candidates.csv').open(encoding='utf-8',newline='')));timing=list(csv.DictReader((R/'catalog/measurements.csv').open(encoding='utf-8',newline='')))
 assert len(rows)==summary['counts']['unique_candidates']*5 and len(timing)==summary['measured_records']
 assert {x['CPU']for x in rows}=={'386','dx2','dx4','am5x86','am5x86_160'}
 for row in rows:
  assert len(bytes.fromhex(row['original_hex']))==int(row['original_bytes']);assert len(bytes.fromhex(row['alternative_hex']))==int(row['alternative_bytes']);assert row['integration_approved']=='false'and row['whole_sequence_measured_cycles']==''
 for row in timing:
  assert row['hidden']=='true'and row['Windows_speedup_measured']=='false';assert int(row['samples_per_variant'])==16 and int(row['iterations_per_sample'])==1000
 assert read(R/'return-fault-verification-five-profiles.json')['paired_tests']==60
 assert read(R/'generated-machine-tests.json')['paired_states']==768
 for p in(R/'components').glob('*/manifest.json'):
  manifest=read(p)
  for kind,h in manifest['sha256'].items():assert hashlib.sha256((p.parent/(kind+'.bin')).read_bytes()).hexdigest()==h
  assert len((p.parent/'strict.bin').read_bytes())-len((p.parent/'maximum.bin').read_bytes())==5
 iso=read(R/'active-ISO-unchanged.json');assert len(iso['images'])==3 and all(x['unchanged']for x in iso['images'])
 assert summary['actual_Windows_bytes_recovered']==summary['actual_Windows_trampolines_removed']==summary['ISOs_modified']==0
 assert summary['promotion']=='not_promoted'
 report={'candidate_CSV_rows':len(rows),'measurement_CSV_rows':len(timing),'full_CSV_hex_and_count_checks':True,'five_independent_profiles_present':True,'all_timing_rows_hidden':True,'component_hashes_valid':True,'ISO_hashes_unchanged':True,'promotion':'not_promoted','failures':[]};(R/'delivery-verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':main()
