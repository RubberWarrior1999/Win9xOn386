"""Host-only frequency profiling of actual Windows graphics calls."""
from pathlib import Path
import sys,json,struct,time,socket,hashlib
from vm_support import P,O,vm_module,memory
def ne_segment(path,segment):
 b=Path(path).read_bytes();h=struct.unpack_from('<I',b,60)[0];assert b[h:h+2]==b'NE';shift=struct.unpack_from('<H',b,h+0x32)[0];tab=h+struct.unpack_from('<H',b,h+0x22)[0];off,size,flags,alloc=struct.unpack_from('<4H',b,tab+(segment-1)*8);size=size or 65536;buf=b[off<<shift:(off<<shift)+size];assert not flags&0x2000;fix=set()
 if flags&0x100:
  at=(off<<shift)+size;n=struct.unpack_from('<H',b,at)[0];at+=2
  for j in range(n):
   typ,fl,source,t1,t2=struct.unpack_from('<BBHHH',b,at+j*8);width={0:1,2:2,3:4,5:2,11:6,13:4}.get(typ&15,8);seen=set()
   while source!=65535 and source not in seen and source<len(buf):
    seen.add(source);fix.update(range(source,source+width))
    if fl&4:break
    source=struct.unpack_from('<H',buf,source)[0]if source+2<=len(buf)else 65535
 return buf,fix
def main():
 system=sys.argv[1];case=O/'windows-profiles'/(system+'-386-baseline');assert not(case/'profile-results.json').exists();prep=json.loads((case/'preparation.json').read_text());sites=[]
 for idx,(module,seg,off)in enumerate([('dibeng.dll',1,0x9c3),('dibeng.dll',3,0x2194),('gdi.exe',11,0x23ac)]):
  path=prep['modules'][module]['profile_host_copy'];buf,fix=ne_segment(path,seg);start=max(0,off-24);end=min(len(buf),off+48);sites.append({'id':idx,'module':module,'segment':seg,'offset':off,'buf':buf,'fix':fix,'fingerprint_start':start,'fingerprint_end':end,'prefix':int.from_bytes(buf[off:off+4],'little'),'module_sha256':prep['modules'][module]['profile_sha256']})
 vm=vm_module();vm.launch(case,False);client=vm.Client(case);client.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1);started=time.monotonic();mail=None;maps={};phases=[];boot=None
 def header():return memory(client,mail,256,'bus')if mail else None
 def valid_header(data):return len(data)>=32 and data[:8]==b'W9XPR10\0'and struct.unpack_from('<I',data,8)[0]==1 and struct.unpack_from('<I',data,28)[0]!=0
 def locate():
  try:
   data=memory(client,0x404000,256)
   if valid_header(data):
    # Resolve the physical frame using the current page tables.
    regs=client.command('regs');cr3=regs['cr3'];pde=struct.unpack('<I',memory(client,(cr3&0xfffff000)+4,4,'bus'))[0]
    assert pde&1;pte=struct.unpack('<I',memory(client,(pde&0xfffff000)+4*4,4,'bus'))[0];assert pte&1;return pte&0xfffff000
  except Exception:pass
  for address in range(0x100000,32*1024*1024,65536):
   data=memory(client,address,65536,'bus');pos=data.find(b'W9XPR10\0')
   while pos>=0:
    if valid_header(data[pos:pos+256]):return address+pos
    pos=data.find(b'W9XPR10\0',pos+1)
  return None
 def validate_base(site,base):
  try:
   start=site['fingerprint_start'];end=site['fingerprint_end'];data=memory(client,base+start,end-start);wanted=site['buf'][start:end];checked=[n for n in range(len(data))if start+n not in site['fix']]
   return len(checked)>=32 and all(data[n]==wanted[n]for n in checked)
  except Exception:return False
 def resolve():
  regs=client.command('regs');descs=[]
  for name,isldt in [('gdtr',False),('ldtr',True)]:
   base=regs.get(name+'_base',0);limit=regs.get(name+'_limit',0)
   if not base or not limit:continue
   try:raw=memory(client,base,min(limit+1,65536))
   except Exception:continue
   for at in range(8,len(raw)-7,8):
    v=int.from_bytes(raw[at:at+8],'little');access=(v>>40)&255;attrs=(v>>48)&255
    if access&0x98!=0x98 or attrs&0x40:continue
    b=((v>>16)&65535)|(((v>>32)&255)<<16)|(((v>>56)&255)<<24);lim=(v&65535)|((attrs&15)<<16)
    if attrs&128:lim=(lim<<12)|4095
    descs.append((b,lim,at|(4 if isldt else 0)|3))
  for site in sites:
   known=maps.setdefault(site['id'],[])
   for base,limit,selector in descs:
    if limit<site['fingerprint_end']or any(x['base']==base for x in known):continue
    try:first=memory(client,base+site['offset'],4)
    except Exception:continue
    if int.from_bytes(first,'little')!=site['prefix']:continue
    if validate_base(site,base):known.append({'base':base,'selector':selector,'limit':limit,'fingerprint_nonfixup_bytes_equal':True})
 def qualify(stats):
  result=[]
  for site in sites:
   known=maps.get(site['id'],[]);bases={m['base']for m in known};buckets=[x for x in stats['buckets']if x['id']==site['id']and x['cs_base']in bases];invalid=[x for x in stats['buckets']if x['id']==site['id']and x['cs_base']not in bases]
   result.append({'id':site['id'],'module':site['module'],'segment':site['segment'],'offset':hex(site['offset']),'module_sha256':site['module_sha256'],'resolved_loaded_code':bool(known),'mappings':known,'retired_entries':sum(x['retired_entries']for x in buckets)if known else None,'aborted_opcode_attempts':sum(x['aborted_opcode_attempts']for x in buckets)if known else None,'unqualified_buckets':invalid,'qualified_buckets':buckets})
  return result
 try:
  for s in sites:client.command(f"w9p watch {s['id']} {s['offset']} {s['prefix']} 0xffffffff")
  client.command('w9p on')
  for n in range(240):
   client.command('step 1000')
   try:
    data=memory(client,0x404000,256)
    if valid_header(data):mail=locate();break
   except Exception:pass
   if n>=30 and n%15==0:
    mail=locate()
    if mail:break
   if n%10==0:client.command('screenshot '+str(case/'startup.png'));print(system,'boot guest ms',(n+1)*1000,'wall',round(time.monotonic()-started),flush=True)
  assert mail is not None,'No running Windows benchmark mailbox';data=header();assert valid_header(data)
  for n in range(120):
   if struct.unpack_from('<I',data,12)[0]>=1:break
   client.command('step 1000');data=header()
  assert struct.unpack_from('<I',data,12)[0]==1,'Windows graphics initialization did not finish';resolve();boot={'stats':client.command('w9p stats'),'qualified':None};boot['qualified']=qualify(boot['stats']);print(system,'Windows workload ready; mappings',{k:len(v)for k,v in maps.items()},flush=True)
  for phase in range(1,7):
   data=header()
   for n in range(120):
    if struct.unpack_from('<I',data,12)[0]==phase:break
    client.command('step 1000');data=header()
   assert struct.unpack_from('<I',data,12)[0]==phase,'Unexpected phase'
   client.command('w9p reset');client.command('w9p on');start=client.command('info')['ms'];client.command(f'memw {mail+16} '+struct.pack('<I',phase).hex()+' bus 1')
   for n in range(240):
    client.command('step 1000');data=header();assert valid_header(data),'Mailbox frame moved or became invalid'
    if struct.unpack_from('<I',data,20)[0]>=phase:break
    if n%20==0:print(system,'phase',phase,'guest seconds',n+1,flush=True)
   assert struct.unpack_from('<I',data,20)[0]>=phase,'Workload phase did not finish'
   client.command('w9p off');end=client.command('info')['ms'];stats=client.command('w9p stats');assert not stats['overflow'];resolve();rec=struct.unpack_from('<6I',data,64+(phase-1)*24);row={'phase':phase,'start_emulated_ms':start,'end_emulated_ms':end,'guest_GetTickCount_start':rec[0],'guest_GetTickCount_end':rec[1],'operation_count':rec[2],'done':rec[3],'API_errors':rec[4],'pixel':rec[5],'sites':qualify(stats),'stats':stats,'counter_scope':'All matching retired entries in this machine during this bounded Windows graphics phase, including background work; sampling is not substituted for entry counts.'};phases.append(row);(case/'profile-progress.json').write_text(json.dumps(phases,indent=2),encoding='utf-8');print(system,'phase',phase,'errors',rec[4],'entries',[x['retired_entries']for x in row['sites']],flush=True)
  result={'system':system,'cpu':'Am386 DX-40','info':client.command('info'),'profiler_build':json.loads((O/'emulator/build.json').read_text()),'workload_sha256':prep['benchmark_sha256'],'module_preparation':prep['modules'],'mailbox_physical':mail,'boot':boot,'phases':phases,'mapping_validation':'Live code descriptors and >=32 non-fixup bytes around each requested site compared with the actual profiled NE file. Unresolved code yields null, not a zero.','host_window_visible':False,'active_ISO_modified':False,'original_HDD_modified':False,'performance_release_promoted':False};(case/'profile-results.json').write_text(json.dumps(result,indent=2),encoding='utf-8');client.command('screenshot '+str(case/'finished.png'));print('Completed Windows profile',system,flush=True)
 finally:
  try:client.command('quit')
  except Exception:pass
  client.close()
if __name__=='__main__':main()
