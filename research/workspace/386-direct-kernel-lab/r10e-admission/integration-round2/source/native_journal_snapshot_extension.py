"""Read a bounded native journal through its explicit CR3; add a non-destructive timeout gate."""
import __main__ as main
from pathlib import Path
import sys
assert main.tag == 'me-apps-7' and main.uid.hex() == '90988392aad08eb76fcced52ee7b17a3'
assert Path(main.__file__).resolve().name == 'run_cx486_application.py'
assert not (main.case/'native-journal-service-installed.json').exists()
sys.path.insert(0, str(main.E/'integration-round2/source'))
from native_probe_memory import read_linear_ram
main._native_probe_linear_read = read_linear_ram
code = r'''
_service_before_native_journal = service_control
def _export_live_native_journal(ident):
 layout=read('integration-round2/native-probe-layout.json')['layout']
 control=read('integration-round2/Me7-API-partial-positive-control.json')
 assert control['UID']==uid.hex() and 1 in control['positive_control_ids']
 cr3=int(next(r['CR3']for r in control['rows']if r['id']==1 and r['qualified_return']),16)
 mappings=[]
 def linear(address,count):
  raw,pages=_native_probe_linear_read(b.read_phys,cr3,address,count)
  mappings.extend(pages);return raw
 signed=linear(layout['S']['VA'],4096)
 h=mailmod.header(signed,uid);assert h is not None
 assert mappings[0]['physical']==mail,'S virtual address does not map to the live mailbox'
 count=struct.unpack('<I',linear(layout['used']['VA'],4))[0]
 errors=struct.unpack('<I',linear(layout['errors']['VA'],4))[0]
 assert count<=2040,'Native journal count outside its fixed bound'
 raw=linear(layout['J']['VA'],256+32*count)
 assert struct.unpack_from('<I',raw)[0]==0x10e2da7a and raw[16:32]==uid
 last_saved=struct.unpack_from('<I',raw,4)[0];assert last_saved<=count
 records=[list(struct.unpack_from('<8I',raw,256+32*k))for k in range(count)]
 archive=case/('live-native-journal-'+ident+'.zlib');archive.write_bytes(zlib.compress(raw,9));assert zlib.decompress(archive.read_bytes())==raw
 write(f'windows/{tag}/live-native-journal-'+ident+'.json',{'UTC':now(),'UID':uid.hex(),'explicit_CR3':cr3,'physical_S_matches_locator':True,'VirtualLock_result':struct.unpack_from('<I',signed,249*4)[0],'phase':h.phase,'done':h.done,'worker_PID':struct.unpack_from('<I',signed,301*4)[0],'worker_TID':struct.unpack_from('<I',signed,302*4)[0],'native_record_count':count,'last_saved_record_count':last_saved,'current_native_errors':errors,'records':records,'native_API_address_array':list(struct.unpack_from('<6I',signed,400*4)),'mappings':mappings,'archive_sha256':sha(archive),'raw_sha256':hashlib.sha256(raw).hexdigest(),'read_only_no_guest_page_table_writes':True,'unsaved_rows_are_debug_observations_not_a_completed_phase':True,'last_row_may_require_commit_validation':count>last_saved})

def service_control():
 _service_before_native_journal()
 request=case/'native-journal-request.json'
 if request.exists():
  q=json.loads(request.read_text());import re
  assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
  try:_export_live_native_journal(q['id'])
  except Exception as error:
   write(f'windows/{tag}/live-native-journal-error-'+q['id']+'.json',{'UTC':now(),'UID':uid.hex(),'instrument_observation_unavailable_not_Windows_failure':True,'type':type(error).__name__,'error':str(error)})
  request.rename(case/('native-journal-processed-'+q['id']+'.json'))
 if globals().get('phase')==3 and globals().get('tick',0)>=700 and not globals().get('done',False) and not(case/'phase3-diagnostic-limit-cleared.json').exists():
  screen('phase3-diagnostic-limit')
  write(f'windows/{tag}/phase3-diagnostic-limit-paused.json',{'UTC':now(),'UID':uid.hex(),'reason':'Pause before the original800second loop can force an unclean quit; no Windows failure inferred. Same controller can process planned native shutdown or diagnostic reads.','step_index':tick,'guest_not_reset_or_terminated':True})
  while not(case/'phase3-diagnostic-limit-cleared.json').exists():
   time.sleep(0.2);_service_before_native_journal()
   pending=case/'native-journal-request.json'
   if pending.exists():
    q=json.loads(pending.read_text());assert q['UID']==uid.hex()
    try:_export_live_native_journal(q['id'])
    except Exception as error:write(f'windows/{tag}/live-native-journal-error-'+q['id']+'.json',{'UID':uid.hex(),'instrument_observation_unavailable_not_Windows_failure':True,'error':str(error)})
    pending.rename(case/('native-journal-processed-'+q['id']+'.json'))
'''
compile(code, 'Me7-readonly-native-journal-and-timeout-gate', 'exec')
exec(compile(code, 'Me7-readonly-native-journal-and-timeout-gate', 'exec'), main.__dict__)
main.write(f'windows/{main.tag}/native-journal-service-installed.json', {
    'UTC': main.now(), 'UID': main.uid.hex(),
    'source_sha256': main.sha(main.E/'integration-round2/source/native_journal_snapshot_extension.py'),
    'reader_sha256': main.sha(main.E/'integration-round2/source/native_probe_memory.py'),
    'same_controller_TCP': True, 'no_RPC_during_install': True,
    'guest_CPU_OS_game_unmodified': True, 'expected_read_failure_is_not_fatal': True,
    'pause_before_original_phase_timeout': 700,
})
