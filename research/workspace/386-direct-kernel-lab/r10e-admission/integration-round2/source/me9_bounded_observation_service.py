"""Host-only bounded reads using the existing controller; no RPC during install."""
import __main__ as main
assert main.tag=='me-apps-9' and main.uid.hex()=='28ffbfc002255206c5ab3a71abba01c7'
assert not(main.case/'bounded-observation-service-installed.json').exists()
code=r'''
_ordinary_before_bounded_observation=ordinary_service_control

def ordinary_service_control():
 request=case/'bounded-observation-request.json'
 if request.exists():
  import re
  q=json.loads(request.read_text());assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
  result={'UID':uid.hex(),'UTC':now(),'action':q['action']}
  try:
   if q['action']=='audio-read':
    assert q['stream'] in ['main','music','wavetable'] and 1<=q['milliseconds']<=1000
    result['response']=diagnostic_rpc('audio read '+q['stream']+' '+str(q['milliseconds']))
   elif q['action']=='API-tail':
    meta=rpc('eapi metadata');start=max(0,meta['records']-16);result.update(metadata=meta,first_exported_index=start,records=rpc(f'eapi records {start} 16')['records']if meta['records'] else [])
   elif q['action']=='cursor-watch':
    assert q['enabled']in[True,False]
    bound=read(f'windows/{tag}/sound-vtable-certified.json');assert bound['UID']==uid.hex() and bound['live_class_matches']
    layout=read('integration-round2/R5-sound-method-layout.json');base=bound['DSOUND_base'];result['responses']=[]
    for row in layout['deferred_high_frequency_rows']:
     addr=base+row['RVA'] if q['enabled'] else 0
     result['responses'].append(rpc(f"eapi target {row['id']} {addr} {row['argc']} -1 -1 {row['outarg']}"))
   elif q['action']=='disable-StretchBlt-watch':
    result['response']=rpc('eapi target 5 0 11 -1 -1 -1')
   else:raise ValueError('Unsupported bounded read/observer action')
  except Exception as err:result.update(instrument_error_not_OS_failure=True,error=str(err),type=type(err).__name__)
  write(f'windows/{tag}/bounded-observation-response-'+q['id']+'.json',result)
  request.rename(case/('bounded-observation-processed-'+q['id']+'.json'))
 _ordinary_before_bounded_observation()
'''
exec(compile(code,'Me9-bounded-read-only-audio-and-observer-service','exec'),main.__dict__)
main.write(f'windows/{main.tag}/bounded-observation-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/me9_bounded_observation_service.py'),'same_controller_no_RPC_on_install':True,'max_audio_ms':1000,'synthetic_tone_unavailable':True})
