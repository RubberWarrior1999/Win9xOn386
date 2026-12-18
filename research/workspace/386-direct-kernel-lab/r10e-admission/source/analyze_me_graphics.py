"""Validate signed, persisted graphics reports after closing the private VM."""
from common import *
import sys,struct,collections
sys.path.insert(0,str(B/'source'))
from vm_support import fat_class

tag=sys.argv[1];assert tag.startswith('me-graphics-')
case=O/'windows'/tag;result=read(f'windows/{tag}/results.json');prep=read(f'windows/{tag}/preparation.json');uid=prep['run_id']
f=fat_class()(case/'disk.img')
try:
 matrix=f.read('R10MATRX.BIN');extra=f.read('R10DEXT.BIN')
finally:f.close()
assert matrix and extra,'Missing persisted native reports'
assert matrix[8:24].hex()==uid and extra[8:24].hex()==uid,'Residual report from a different run'
assert extra[:8]==b'R10DPX2\0'
count,width=struct.unpack_from('<2I',extra,24);assert count<=80 and width==44 and len(extra)==64+44*count
rows=[]
names=['phase','case','kind','width','height','ROP','actual_hash','expected_hash','API_error_delta','oracle','pixel_mismatches']
for i in range(count):
 row=dict(zip(names,struct.unpack_from('<11I',extra,64+44*i)))
 row['match']=row['actual_hash']==row['expected_hash'] and row['pixel_mismatches']==0;rows.append(row)
references=[C/'windows/original-am386/matrix-result.bin',B/'generated-block-retired/original-am386/matrix-result.bin',D/'windows/fe-A3/matrix-result.bin']
ref=next(p for p in references if p.exists())
old=ref.read_bytes();assert len(matrix)==len(old) and struct.unpack_from('<2I',matrix,24)==(49,32)
controls=list(struct.unpack_from('<4I',extra,32));status=struct.unpack_from('<I',extra,56)[0]
phases=read(f'windows/{tag}/phase-frequencies.json')
summary={'UID':uid,'persisted_reports':True,'records':count,'expected_records':80,'records_by_phase':dict(collections.Counter(r['phase'] for r in rows)),
 'all_12_completed':len(phases)==12 and all(r['completed'] for r in phases),'phase_API_errors':sum(r['API_errors'] for r in phases),
 'exact_BGR_comparison':True,'pixels_compared':count*8192,'pixel_mismatches':sum(r['pixel_mismatches'] for r in rows),
 'hash_matches':sum(r['match'] for r in rows),'API_error_deltas':sum(r['API_error_delta'] for r in rows),'comparator_selftest':controls,'comparator_selftest_status':status,
 'old49_reference':str(ref),'old49_reference_sha256':sha(ref),'old49_payload_match_ignoring_UID':matrix[24:]==old[24:],
 'old49_row_differences':[i for i in range(49) if matrix[32+32*i:64+32*i]!=old[32+32*i:64+32*i]],
 'finite_workload_not_general_driver_correctness_proof':True,'rows':rows}
summary['graphics_pass']=summary['all_12_completed'] and count==80 and summary['phase_API_errors']==0 and summary['pixel_mismatches']==0 and summary['hash_matches']==80 and summary['API_error_deltas']==0 and controls==[0,1,0,0] and status==1 and summary['old49_payload_match_ignoring_UID']
(case/'matrix-result.bin').write_bytes(matrix);(case/'extended-result.bin').write_bytes(extra)
write(f'windows/{tag}/graphics-analysis.json',summary)
print(json.dumps({k:v for k,v in summary.items() if k!='rows'},indent=2),flush=True)
