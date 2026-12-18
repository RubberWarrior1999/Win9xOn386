"""Preserve the diagnostic tracer, but do not close on an async reboot request."""
from common import *
s=(O/'source/run_me_trace.py').read_text();s=s.replace("O/'guest-me-trace/api-targets.json'","O/prep['guest_variant']/'api-targets.json'")
s=s.replace("'probe_attributes':struct.unpack_from", "'INF_FlushFileBuffers_return':struct.unpack_from('<I',data,0xb98)[0],'RegFlushKey_HKLM_return':struct.unpack_from('<I',data,0xb9c)[0],'marker_FlushFileBuffers_return':struct.unpack_from('<I',data,0xba4)[0],'probe_attributes':struct.unpack_from",1)
s=s.replace("armed=False;mail=None","armed=False;mail=None;reboot_proof=None;watch=read('Me-actual-module-watches.json')['targets']",1)
service='''
def service_control():
 request=case/'control-request.json'
 if not request.exists():return
 import re
 assert request.stat().st_size<=4096
 data=json.loads(request.read_text());ident=data.get('id','');commands=data.get('commands',[]);assert re.fullmatch('[0-9a-f]{16}',ident) and 1<=len(commands)<=4
 replies=[]
 for command in commands:
  if command=='screenshot':replies.append(c.command('screenshot '+str(case/'control-screen.png')))
  elif command in ['info','regs','text'] or re.fullmatch(r'key (?:down|up) 0x[0-9a-fA-F]{1,2}',command):
   try:replies.append(c.command(command))
   except RuntimeError as e:replies.append({'ok':False,'error':str(e),'expected_if_text_in_graphics_mode':command=='text'})
  else:replies.append({'ok':False,'rejected':'Only inspection and explicit keyboard input are allowed.'})
 write(f'windows/{tag}/control-response-{ident}.json',{'UTC':now(),'id':ident,'commands':commands,'responses':replies,'no_new_VM':True});request.rename(case/('control-processed-'+ident+'.json'))
'''
needle='class Back:';assert needle in s;s=s.replace(needle,service+'\n'+needle,1)
s=s.replace('  b.step(1000)\n  if tick%10==0:','  b.step(1000);service_control()\n  if tick%10==0:',1)
needle='try:\n for tick in range(450):';assert needle in s
s=s.replace(needle,"try:\n for t in watch:rpc(f\"w9p watch {t['id']} {t['offset']} {t['prefix']} {t['mask']}\")\n rpc('w9p on')\n for tick in range(450):",1)
needle="  write(f'windows/{tag}/results.json',";assert s.count(needle)==1
continuation='''
  if outcome=='native_installer_returned_or_reboot_requested':
   gate=read(f'windows/{tag}/guest-boundary.json')
   if gate['phase']!=99 or gate['stage']!=999:outcome='native_install_path_not_verified_not_OS_failure'
   elif not(gate['INF_FlushFileBuffers_return'] and gate['RegFlushKey_HKLM_return']==0 and gate['marker_FlushFileBuffers_return']):outcome='native_flush_barrier_not_confirmed_not_OS_install_failure'
  if outcome=='native_installer_returned_or_reboot_requested':
   boundary=read(f'windows/{tag}/guest-boundary.json');assert boundary['phase']==99 and boundary['stage']==999
   # This retained observer supports w9f on/stats only. Do not invent an off
   # command or let an optional performance feature terminate the guest.
   write(f'windows/{tag}/observer-capability.json',{'w9f_off_supported':False,'w9f_state_retained':True,'CPU_model_or_guest_state_modified':False});rpc('w9p reset');before_restart=c.command('info');write(f'windows/{tag}/reboot-wait-start.json',{'UTC':now(),'info':before_restart,'native_flushing_verified':True,'async_request_is_not_a_completed_reboot':True});outcome='waiting_native_reboot_not_OS_failure'
   from display_watchpoints import qualify
   for tick in range(450):
    b.step(1000);service_control()
    if tick%10==0:
     require('native-Me-reboot-progress',0);info=c.command('info');print('Native Me reboot',info['ms'],flush=True);c.command('screenshot '+str(case/'reboot-current.png'))
     try:screen=c.command('text')
     except RuntimeError as e:screen={'ok':False,'graphics_mode_expected':True,'error':str(e),'chars':[]}
     write(f'windows/{tag}/reboot-screen.json',screen)
     low='\\n'.join(bytes.fromhex(x).decode('cp437') for x in screen['chars']).lower()
     if 'fatal exception' in low or 'windows protection error' in low:outcome='observed_guest_fatal_screen_during_native_reboot';break
     after_mail=loc.locate(1);write(f'windows/{tag}/reboot-locator-progress.json',loc.events)
     if after_mail is not None:
      after=b.read_phys(after_mail,4096);caps=struct.unpack_from('<4I',after,32);qualified=qualify(c,rpc('w9p stats'),watch);cirrus=sum(x['qualified_entries'] for x in qualified if x['module']=='cirrus.drv');reboot_proof={'UID':uid.hex(),'fresh_live_phase1_after_phase99':True,'physical_mailbox':after_mail,'before':before_restart,'after':c.command('info'),'display_caps':dict(zip(['bits_per_plane','width','height','planes'],caps)),'qualified_post_request_Cirrus_entries':cirrus,'no_graphics_phase_released':True,'matrix_payload_not_used_for_validation':True};write(f'windows/{tag}/native-reboot-verification.json',reboot_proof);write(f'windows/{tag}/reboot-qualified-modules.json',qualified);outcome='native_reboot_verified_Cirrus8bpp' if caps[0]*caps[3]==8 and cirrus>0 else 'native_reboot_verified_driver_or_8bpp_pending';break
'''
s=s.replace(needle,continuation+'\n'+needle,1)
s=s.replace("'trace':head})","'trace':head,'native_reboot':reboot_proof,'native_flush_proof':read(f'windows/{tag}/guest-boundary.json') if (case/'guest-boundary.json').exists() else None})",1)
dest=O/'source/run_me_durable.py';dest.write_text(s,encoding='utf-8');compile(s,str(dest),'exec');print('Prepared controller: native flush, async reboot wait, fresh signed phase1; graphics mode text query optional.',flush=True)
