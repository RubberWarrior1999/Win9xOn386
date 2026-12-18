"""Reuse the qualified single-client driver. Keep Me controller unchanged."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
I=E/'integration-round1';s=(E/'source/run_me_graphics.py').read_text()
s='from pathlib import Path\nimport sys\nsys.path.insert(0,str(Path(__file__).resolve().parents[2]/"source"))\n'+s
s=s.replace("'me-graphics-1'","'fe-r10e-A0'").replace("assert tag.startswith('me-graphics-')","assert tag.startswith('fe-r10e-')")
s=s.replace("O/'emulator-api/app/86Box-win9x-profiler.exe'","O/'integration-round1/emulator/app/86Box-win9x-profiler.exe'")
s=s.replace("watch=read('Me-actual-module-watches.json')['targets']","watch=fe_watches()")
needle='b=Back();loc=';assert needle in s
extra='''
def fe_watches():
 from display_watchpoints import targets,v
 rows=[t for t in targets(prep['modules']['dibeng.dll']['profile_host_copy']) if t['module'] in ['cirrus.drv','dibeng.dll']]
 buf,fix=v.ne_segment(prep['modules']['dibeng.dll']['profile_host_copy'],1)
 for off in [0x9a7]:
  mask=sum(255<<(8*j) for j in range(4) if off+j not in fix)
  rows.append({'id':len(rows),'module':'dibeng.dll','path':prep['modules']['dibeng.dll']['profile_host_copy'],'segment':1,'offset':off,'prefix':int.from_bytes(buf[off:off+4],'little')&mask,'mask':mask})
 assert len(rows)<=16
 return rows

def dump_windows():
 stats=rpc('w9a stats');write(f'windows/{tag}/window-observer-stats.json',stats)
 for kind,key in [('windows','windows'),('functions','functions')]:
  rows=[]
  for at in range(0,stats[key],4):rows+=rpc(f'w9a {kind} {at} 4')['records']
  write(f'windows/{tag}/window-observer-{kind}.json',rows)
 write(f'windows/{tag}/window-observer-hits.json',rpc('w9a hits'))
 write(f'windows/{tag}/window-observer-faults.json',rpc('w9a faults'))

'''
s=s.replace(needle,extra+needle,1)
needle="  rpc('w9p on')\n for tick in range(900):";assert needle in s
s=s.replace(needle,"  rpc('w9p on');rpc('w9a on')\n for tick in range(900):",1)
needle="  data=b.read_phys(mail,4096);caps=";assert needle in s
s=s.replace(needle,"  rpc(f'w9a mail {mail}')\n"+needle,1)
s=s.replace("reference=O/'Me-native-shutdown-reference.json'","reference=O/'FE-native-shutdown-reference.json'")
s=s.replace('native Me shutdown reference','native FE shutdown reference')
# Dump before native shutdown while relevant mappings/counters still exist.
needle="    native_shutdown(13)";assert needle in s
s=s.replace(needle,"    dump_windows();native_shutdown(13)",1)
s=s.replace("'Windows_optimizations_applied':False","'Windows_optimizations_applied':prep.get('Windows_binary_optimizations_applied',False)")
s=s.replace("'No claim that the FE-specific generated-code binding now works in Me.'","'Bounded FE cursor-block measurement; no generated-code closure claim.'")
dest=I/'source/run_fe.py';dest.write_text(s,encoding='utf-8');compile(s,str(dest),'exec');print('FE controller generated',flush=True)
