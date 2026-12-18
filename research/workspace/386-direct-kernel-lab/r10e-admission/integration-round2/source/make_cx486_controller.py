"""A fresh controller revision; no live patch required and no fatal expected read errors."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=(R/'source/run_recovery_application.py').read_text()
s=s.replace("assert initial['cpu_family']=='Am386DX'", "assert '486DLC' in initial['cpu_family'].upper()")
s=s.replace('if tick%10==0:', 'if tick%60==0:')
s=s.replace('def service_control():','def ordinary_service_control():',1)
at=s.index('\ndef dump_generator():')
extension=r'''

def diagnostic_rpc(command):
 # Unlike c.command/rpc, unmapped reads are a returned observation, not an exception.
 c.f.write((command+'\n').encode());c.f.flush();return json.loads(c.f.readline())

def service_control():
 req=case/'control-request.json'
 if req.exists():
  q=json.loads(req.read_text())
  if q.get('mode')in ['read-only-diagnostic','capture-current-context']:
   import re
   assert q['UID']==uid.hex() and re.fullmatch('[0-9a-f]{16}',q['id']);ans=[];commands=[]
   if q['mode']=='capture-current-context':
    r=diagnostic_rpc('regs');ans.append(r);commands.append('regs');assert r.get('ok')
    q['commands']=[f"memr {(r['cs_base']+r['eip'])&0xffffffff} 128 linear 1",f"memr {(r['ss_base']+r['esp'])&0xffffffff} 512 linear 1",f"memr {(r['ss_base']+r['ebp'])&0xffffffff} 128 linear 1",'regs']
   for cmd in q['commands']:
    match=re.fullmatch(r'memr (0x[0-9a-fA-F]+|[0-9]+) ([0-9]+) linear 1',cmd)
    if cmd in ['info','regs','w9f stats']or(match and 1<=int(match[2])<=4096):ans.append(diagnostic_rpc(cmd));commands.append(cmd)
    else:ans.append({'ok':False,'rejected':cmd});commands.append(cmd)
   write(f'windows/{tag}/control-response-'+q['id']+'.json',{'UTC':now(),'UID':uid.hex(),'read_only':True,'commands':commands,'responses':ans,'expected_unmapped_reads_not_fatal':True})
   req.rename(case/('control-processed-'+q['id']+'.json'))
  else:ordinary_service_control()
 flag=case/'stop-after-native-shutdown.json'
 if flag.exists():
  decision=json.loads(flag.read_text());assert decision['UID']==uid.hex()
  ref=read('Me-native-shutdown-reference.json');assert sha(ref['screenshot'])==ref['screenshot_sha256'];screen('explicit-native-shutdown-check')
  if sha(case/'explicit-native-shutdown-check.png')==ref['screenshot_sha256']:
   global shutdown,outcome
   shutdown=True;outcome='native_shutdown_certified_after_installation_diagnostic_without_worker_result'
   write(f'windows/{tag}/explicit-native-shutdown.json',{'UTC':now(),'UID':uid.hex(),'reference':ref,'worker_phases':globals().get('phases',[]),'no_hard_reset':True})
   raise SystemExit('Exact native safe-shutdown image verified; preserving results and quitting.')
'''
s=s[:at]+extension+s[at:]
out=R/'source/run_cx486_application.py';assert not out.exists();compile(s,str(out),'exec');out.write_text(s)
print('Fresh Cx486 controller: nonfatal expected read failures, current-context reads,60second RAM search, exact native shutdown gate.')
