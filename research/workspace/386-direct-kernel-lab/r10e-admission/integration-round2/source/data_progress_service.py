"""Read only private D: directory metadata while the existing controller holds the CPU."""
import __main__ as main
assert main.tag=='me-apps-8' and main.uid.hex()=='e9e70eae3f9397e46dedcfaf0727faf6'
assert not(main.case/'data-progress-service-installed.json').exists()
code=r'''
_service_before_data_progress=service_control
def service_control():
 _service_before_data_progress()
 request=case/'data-progress-request.json'
 if not request.exists():return
 q=json.loads(request.read_text());import re
 assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id'])
 try:
  before=c.command('info');assert before['held']
  from vm_support import fat_class
  f=fat_class()(data_case/'disk.img')
  rows=[];directories=0;seen=set()
  try:
   root=f.find('R10ESC');todo=[('R10ESC',root['cluster'])]if root and root['attr']&16 else []
   while todo:
    name,cluster=todo.pop();assert cluster not in seen;seen.add(cluster);directories+=1
    for row in f.directory(cluster):
     if row['name']in['.','..']:continue
     path=name+'/'+row['name'];assert len(rows)+len(todo)<4096
     if row['attr']&16:todo.append((path,row['cluster']))
     else:rows.append({'DOS_alias_path':path,'directory_reported_size':row['size']})
  finally:f.close()
  after=c.command('info');assert before['ms']==after['ms'] and after['held']
  write(f'windows/{tag}/data-progress-'+q['id']+'.json',{'UTC':now(),'UID':uid.hex(),'emulated_ms':before['ms'],'CPU_held_no_steps':True,'read_only_private_data_image':True,'file_entries':len(rows),'directory_entries':directories,'directory_reported_bytes':sum(r['directory_reported_size']for r in rows),'files':rows,'not_a_full_payload_integrity_or_extraction_completion_certificate':True,'native_caching_may_delay_directory_visibility':True})
 except Exception as error:
  write(f'windows/{tag}/data-progress-'+q['id']+'.json',{'UTC':now(),'UID':uid.hex(),'instrument_observation_unavailable_not_Windows_failure':True,'type':type(error).__name__,'error':str(error),'no_guest_disk_writes':True})
 request.rename(case/('data-progress-processed-'+q['id']+'.json'))
'''
exec(compile(code,'Me8-bounded-private-directory-progress','exec'),main.__dict__)
main.write(f'windows/{main.tag}/data-progress-service-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source_SHA256':main.sha(main.E/'integration-round2/source/data_progress_service.py'),'same_controller_no_RPC_on_install':True,'no_guest_disk_writes':True})
