"""Bounded offscreen loading through the existing controller, pause for native events."""
import __main__ as main
assert main.tag=='me-apps-9' and main.uid.hex()=='28ffbfc002255206c5ab3a71abba01c7'
assert not(main.case/'bounded-loading-service-installed.json').exists()
code=r'''
_ordinary_before_bounded_loading=ordinary_service_control

def ordinary_service_control():
 request=case/'bounded-loading-request.json'
 if request.exists():
  import re,shutil
  q=json.loads(request.read_text());assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id']) and 1<=q['seconds']<=120
  result={'UID':uid.hex(),'UTC_start':now(),'request':q,'same_existing_controller':True,'no_input_or_guest_patches':True,'steps':0,'stopped_for':'pending'}
  try:
   require('bounded-private-game-loading',5_000_000)
   meta=rpc('eapi metadata');start=meta['records'];drop=meta['dropped'];at=start
   for elapsed in range(q['seconds']):
    stop=case/'bounded-loading-stop.json'
    if stop.exists():
     assert json.loads(stop.read_text())['UID']==uid.hex();result['stopped_for']='explicit-safe-hold';break
    if shutil.disk_usage(E).free<35_000_000_000:result['stopped_for']='storage-safe-hold';break
    step=b.step(1000);result.update(steps=elapsed+1,emu_ms=step['ms']);meta=rpc('eapi metadata')
    signals=[]
    while at<meta['records']:
     new=rpc(f'eapi records {at} 16')['records'];at+=len(new)
     for row in new:
      if row['id'] in [0,3,9,16,18]:signals.append({'index':row['index'],'id':row['id'],'entry_ms':row['entry_ms'],'returned':row['returned'],'meaning':'inspection signal only; provider/caller and visual proof still required'})
    if signals:result.update(stopped_for='native-lifecycle-audio-or-dialog-inspection',signals=signals);break
    if meta['dropped']!=drop or meta['pending']>=128:result['stopped_for']='observer-capacity-safe-hold';break
    if (elapsed+1)%10==0:
     level=diagnostic_rpc('audio level 1000');result.update(audio_level=level,API_metadata=meta)
     write(f'windows/{tag}/bounded-loading-progress-'+q['id']+'.json',result)
     if level.get('ok') and level.get('streams',{}).get('main',{}).get('rms_db',-120)>-60:result['stopped_for']='native-audio-level-inspection-not-yet-game-attributed';break
    if (elapsed+1)%30==0:screen('loading-'+q['id']+'-'+str(elapsed+1))
   else:result['stopped_for']='bounded-span-completed-more-inspection-required'
   result.update(UTC_end=now(),API_metadata=rpc('eapi metadata'),audio_level=diagnostic_rpc('audio level 1000'))
   screen('loading-'+q['id']+'-end')
  except Exception as err:result.update(stopped_for='instrument-observation-unavailable-safe-hold',error=str(err),type=type(err).__name__,not_automatic_Windows_failure=True)
  write(f'windows/{tag}/bounded-loading-result-'+q['id']+'.json',result)
  request.rename(case/('bounded-loading-processed-'+q['id']+'.json'))
 _ordinary_before_bounded_loading()
'''
exec(compile(code,'Me9-bounded-native-loading-with-early-safe-hold','exec'),main.__dict__)
main.write(f'windows/{main.tag}/bounded-loading-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/me9_bounded_loading_service.py'),'same_controller_no_RPC_on_install':True,'max_span_emu_seconds':120,'new_VM_or_TCP':False,'stop_file':'bounded-loading-stop.json'})
