"""Diagnostic rerun retains all failed first-run evidence."""
from pathlib import Path
import sys
src=Path(__file__).with_name('windows_profile.py').read_text()
src=src.replace("(system+'-386-baseline')","(system+'-386-r6')")
src=src.replace("maps={};phases=[];boot=None","maps={};phases=[];boot=None;mapping_diagnostics=[]")
old="""   try:raw=memory(client,base,min(limit+1,65536))
   except Exception:continue
   for at in range(8,len(raw)-7,8):
    v=int.from_bytes(raw[at:at+8],'little');access=(v>>40)&255;attrs=(v>>48)&255
    if access&0x98!=0x98 or attrs&0x40:continue
    b=((v>>16)&65535)|(((v>>32)&255)<<16)|(((v>>56)&255)<<24);lim=(v&65535)|((attrs&15)<<16)
    if attrs&128:lim=(lim<<12)|4095
    descs.append((b,lim,at|(4 if isldt else 0)|3))"""
new="""   errors=[];present=0;codes=0
   for first in range(0,min(limit+1,65536),256):
    try:raw=memory(client,base+first,min(256,limit+1-first))
    except Exception as ex:errors.append({'offset':first,'error':str(ex)[:200]});continue
    for at in range(0,len(raw)-7,8):
     v=int.from_bytes(raw[at:at+8],'little');access=(v>>40)&255;attrs=(v>>48)&255
     if access&128:present+=1
     if access&0x98!=0x98 or attrs&0x40:continue
     codes+=1;b=((v>>16)&65535)|(((v>>32)&255)<<16)|(((v>>56)&255)<<24);lim=(v&65535)|((attrs&15)<<16)
     if attrs&128:lim=(lim<<12)|4095
     descs.append((b,lim,(first+at)|(4 if isldt else 0)|3))
   mapping_diagnostics.append({'table':name,'base':base,'limit':limit,'present':present,'USE16_code':codes,'errors':errors})"""
assert old in src;src=src.replace(old,new)
src=src.replace("def qualify(stats):\n  result=[]","def qualify(stats):\n  for bucket in stats['buckets']:\n   site=sites[bucket['id']];base=bucket['cs_base'];known=maps.setdefault(site['id'],[])\n   if not any(x['base']==base for x in known)and validate_base(site,base):known.append({'base':base,'selector':bucket['cs'],'source':'executed entry + >=32 nonfixup live bytes','fingerprint_nonfixup_bytes_equal':True})\n  result=[]")
src=src.replace("print(system,'Windows workload ready; mappings'","(case/'mapping-diagnostics.json').write_text(json.dumps(mapping_diagnostics,indent=2));print(system,'Windows workload ready; mappings'")
src=src.replace("(case/'profile-progress.json').write_text","(case/'mapping-diagnostics.json').write_text(json.dumps(mapping_diagnostics,indent=2));(case/'profile-progress.json').write_text")
src=src.replace("'Workload phase did not finish'","'Workload phase did not finish'")
src=src.replace("assert struct.unpack_from('<I',data,20)[0]>=phase,'Workload phase did not finish'","client.command('screenshot '+str(case/'phase-current.png'));assert struct.unpack_from('<I',data,20)[0]>=phase,'Workload phase did not finish'")

src=src.replace("finally:\n  try:","finally:\n  (case/'mapping-diagnostics.json').write_text(json.dumps(mapping_diagnostics,indent=2))\n  try:client.command('screenshot '+str(case/'last.png'))\n  except Exception:pass\n  try:")
src=src.replace("'Unexpected phase'","'Unexpected phase'")
extra="""  closest=[]
  for site in sites:
   matches=[]
   for base,limit,selector in descs:
    if limit<site['fingerprint_end']:continue
    try:
     first=site['fingerprint_start'];last=site['fingerprint_end'];actual=memory(client,base+first,last-first);expected=site['buf'][first:last];indices=[i for i in range(len(actual))if first+i not in site['fix']];score=sum(actual[i]==expected[i]for i in indices)
     matches.append({'selector':selector,'base':base,'equal_nonfixup':score,'checked_nonfixup':len(indices),'actual_window':actual.hex(),'expected_window':expected.hex()})
    except Exception:continue
   closest.append({'id':site['id'],'matches':sorted(matches,key=lambda x:x['equal_nonfixup'],reverse=True)[:3]})
  (case/'closest-code-windows.json').write_text(json.dumps(closest,indent=2))
"""
src=src.replace(' def qualify(stats):',extra+' def qualify(stats):')
src=src.replace("for bucket in stats['buckets']:\n   site=", "for bucket in stats['buckets']:\n   if bucket['id']>=len(sites):continue\n   site=")
src=src.replace("client.command('w9p on')\n  for n in range(240):", "client.command('w9p watch 15 0 0 0');client.command('w9p on')\n  for n in range(240):")
src=src.replace('for phase in range(1,7):','for phase in [1,5,6]:')
src=src.replace("and struct.unpack_from('<I',data,28)[0]!=0","and struct.unpack_from('<I',data,28)[0]!=0 and 1<=struct.unpack_from('<I',data,12)[0]<=7")
src=src.replace('for n in range(240):','for n in range(720):',1)
src=src.replace("for n in range(720):\n   client.command('step 1000')","last_gdi=0\n  for n in range(720):\n   client.command('step 500')\n   snap=client.command('w9p stats');hits=sum(b['retired_entries']for b in snap['buckets']if b['id']==2)\n   if hits>last_gdi:\n    resolve();(case/'boot-hit-checkpoint.json').write_text(json.dumps({'stats':snap,'qualified':qualify(snap)},indent=2));last_gdi=hits;print(system,'GDI decimal-parser entries',hits,flush=True)")
exec(compile(src,'windows-profile-diagnostic-r5','exec'),dict(__name__='__main__',__file__=__file__))
