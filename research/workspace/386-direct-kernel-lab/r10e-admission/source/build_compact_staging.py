"""Construct reviewable content-addressed candidates; DO NOT install or promote.

No unchecked override of template protections or indirect-entry admission gates.
"""
from common import *
from resources import require,sample
import sys,struct
sys.path.insert(0,str(B/'source'));from ne_fastload import audit
require('small-uninstalled-compact-block-candidates',1_000_000)
cert=read('09C3-compact-block-certificate.json');refs=read('09C3-block-entry-audit.json');assert not refs['known_copy_observer_conflicts'] and not refs['NE_entry_roots_in_window'] and not refs['nontransfer_immediates_in_window'];assert not cert['NE_fixup_sources_overlapping_changes'] and not cert['NE_internal_targets_inside_changes']
assert cert['formal']['normal_exit']==cert['formal']['operand_fault']=='unsat'
changes=[(0x9c1,bytes.fromhex('eb07'),bytes.fromhex('eb05')),(0x9c3,bytes.fromhex(cert['bytes_old']),bytes.fromhex(cert['bytes_new']))];rows=[];content=O/'staging/content';content.mkdir(parents=True,exist_ok=True)
for system,expected in [('98fe','b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd'),('98se','b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd'),('me','ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c')]:
 path=C/'constructor-candidates'/system/'DIBENG.DLL';old=path.read_bytes();assert sha(path)==expected;a=audit(old);h=a['NE_offset'];assert struct.unpack_from('<I',old,h+8)[0]==0,'NonzeroNEchecksum requires explicit treatment.'
 segment=a['segments'][0];start=segment['file_start'];new=bytearray(old);physical=[]
 for off,before,after in changes:
  assert old[start+off:start+off+len(before)]==before and len(before)==len(after);new[start+off:start+off+len(before)]=after;physical.append({'segment':1,'offset':hex(off),'file_offset':hex(start+off),'before':before.hex(),'after':after.hex()})
 b=audit(new);assert b['status']=='coherent' and len(old)==len(new) and old[h:h+64]==new[h:h+64]
 for x,y in zip(a['segments'],b['segments']):
  assert x['fixups_sha256']==y['fixups_sha256'] and x['file_start']==y['file_start'] and x['file_body_size']==y['file_body_size'] and x['minimum_allocation_field']==y['minimum_allocation_field']
  if x['index']!=1:assert x['body_sha256']==y['body_sha256']
 digest=hashlib.sha256(new).hexdigest();dest=content/(digest+'.dll')
 if dest.exists():assert dest.read_bytes()==new
 else:dest.write_bytes(new)
 rows.append({'system':system,'CPU_profile':'386-only uninstalled Performance candidate','original':str(path),'original_sha256':expected,'candidate':str(dest),'candidate_sha256':digest,'file_bytes':len(new),'changes':physical,'NE_headers_entries_fixups_and_other_segments_unchanged':True,'fastload_metadata_unchanged_and_coherent':True,'integration_approved':False,'blocked_by':['complete applicable indirect-entry and code-observer closure','Windows memory-fault applicability for shifted PCs','native perCPU deployment selection','functional A/A+A/B,stability and shutdown'],'no_image_or_ISO_written':True})
write('staging/compact-block-manifest.json',{'rows':rows,'deduplicated_content_files':len({r['candidate_sha256'] for r in rows}),'active_media_changes':0,'installed_Windows_changes':0,'native486_plus_original_paths_preserved':True,'staging_only':True,'not_an_admission_certificate':True})
checkpoint('reviewable-uninstalled-25byte-candidates');sample('small-candidates-staged',True);print('Staged3system manifests over2deduplicated binaries;notinstalled.',flush=True)
