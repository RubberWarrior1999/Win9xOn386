from pathlib import Path
import os,sys,json,struct,shutil,re,time,types,socket,hashlib,collections
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r6/bench'
ns={};exec(compile((T/'win9x-r6-fat.py').read_text(),'fat16','exec'),ns);Fat16=ns['Fat16']
vm=types.ModuleType('vm');vm.__file__=str(R/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')")
exec(compile(s,vm.__file__,'exec'),vm.__dict__)
system=sys.argv[1];variant=sys.argv[2];tag=sys.argv[3]if len(sys.argv)>3 else'1'
src={'98fe':R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7','me':R/'winme-386-audit/vm70/Me - 386 - boot diagnosis'}[system]
case=O/(system+'-'+variant+'-'+tag);assert not case.exists(),'Preserve earlier measurement';case.mkdir()
shutil.copy2(src/'disk.img',case/'disk.img');shutil.copytree(src/'nvr',case/'nvr')if(src/'nvr').exists()else None
cfg=(O/system/'86box.cfg').read_text();(case/'86box.cfg').write_text(cfg)
fat=Fat16(case/'disk.img',True);driver=fat.read('WINDOWS/SYSTEM/VGA.DRV');assert driver
baseline_sha=hashlib.sha256(driver).hexdigest()
previous=O/'98fe-stock-2/disk.img'
if variant.startswith('glu'):benchmark=(O/'loadtest/BENCH.EXE').read_bytes()
elif previous.exists():
 reference=Fat16(previous);benchmark=reference.read('BENCH.EXE');reference.close()
else:benchmark=(O/'BENCH.EXE').read_bytes()
fat.write('BENCH.EXE',benchmark)
win=fat.read('WINDOWS/WIN.INI');assert win is not None
text=win.decode('cp1252');lines=text.splitlines();section='';found=False
for j,line in enumerate(lines):
 if line.strip().startswith('['):section=line.strip().lower()
 if section=='[windows]'and re.match(r'\s*run\s*=',line,re.I):lines[j]='run=C:\\BENCH.EXE';found=True
if not found:
 j=next((i for i,l in enumerate(lines)if l.strip().lower()=='[windows]'),None);assert j is not None;lines.insert(j+1,'run=C:\\BENCH.EXE')
fat.write('WINDOWS/WIN.INI',('\r\n'.join(lines)+'\r\n').encode('cp1252'))
system_ini=fat.read('WINDOWS/SYSTEM.INI');assert system_ini
system_ini=re.sub(rb'(?im)^shell\s*=.*',b'shell=C:/BENCH.EXE',system_ini)
fat.write('WINDOWS/SYSTEM.INI',system_ini)
if variant=='vga':fat.write('WINDOWS/SYSTEM/VGA.DRV',(R/'386-direct-kernel-lab/r5/vga-review/patched'/system/'VGA.DRV').read_bytes())
if variant.startswith('glu'):
 if variant=='glustock':
  selected=next(x for x in json.loads((R/'386-direct-kernel-lab/r6/graphics-selector/build.json').read_text())if x['system']==system);dll=Path(selected['source'])
 else:dll=R/'386-direct-kernel-lab/r6/graphics-selector'/system/'GLU32.DLL'
 fat.write('GLU386.DLL',dll.read_bytes())
fat.close();state=vm.launch(case,visible=False);print('Started',system,variant,state['pid'],flush=True)
client=vm.Client(case);client.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1);samples=[];result=None;info=client.command('info');host_start=time.monotonic()
try:
 for n in range(360):
  client.command('step 1000')
  if n>=30:
   try:
    mem=bytes.fromhex(client.command('memr 0x404000 160 linear 1')['data'])
    if mem[:8]==b'W9XBEN6\0'and struct.unpack_from('<I',mem,12)[0]:result=mem;break
   except Exception:pass
  if variant.startswith('glu')and n>=70 and n%20==0:
   # Read physical RAM without dumping unrelated guest data to logs. An idle CR3
   # need not map the sleeping test process at virtual 0x404000.
   for physical in range(0x100000,32*1024*1024,65536):
    ctext=f'memr {physical} 65536 bus 1';client.f.write((ctext+'\n').encode());client.f.flush();reply=json.loads(client.f.readline())
    data=bytes.fromhex(reply['data']);position=data.find(b'W9XBEN6\0')
    if position>=0 and position+160<=len(data):
     candidate=data[position:position+160]
     if struct.unpack_from('<I',candidate,12)[0]==1:result=candidate;break
   if result:break
  if n%10==0:
   client.command('screenshot '+str(case/'latest.png'))
   print(system,variant,'guest_ms',(n+1)*1000,'wall',round(time.monotonic()-host_start),flush=True)
   f=Fat16(case/'disk.img');result=f.read('RESULT.BIN');f.close()
   if result and len(result)>=160 and result[:8]==b'W9XBEN6\0'and struct.unpack_from('<I',result,12)[0]:break
  if n>=30:
   regs=client.command('regs');linear=(regs['cs_base']+regs['eip'])&0xffffffff
   # Use the active page tables; a sample is neither an instruction count nor a complete trace.
   try:raw=client.command(f'memr {linear} 24 linear 1')['data']
   except Exception:raw=None
   samples.append({'ms':(n+1)*1000,'cs':regs['cs'],'cs_base':regs['cs_base'],'eip':regs['eip'],'cr3':regs.get('cr3'),'bytes':raw})
 if not result or len(result)<160:raise RuntimeError('No complete guest result after 360 emulated seconds; see latest.png')
 records=[]
 if variant.startswith('glu'):
  handle,error,checked,matches=struct.unpack_from('<4I',result,16)
  records=[{'load_succeeded':True,'handle':handle,'GetLastError':error,'sites_checked':checked,'all_386_replacements_present_in_loaded_code':bool(matches)}]
 else:
  for j in range(9):
   kind,iters,ms,pixel=struct.unpack_from('<4I',result,16+j*16);records.append({'trial':j//3,'operation':['PatBlt','BitBlt','TextOutA'][kind],'iterations':iters,'elapsed_guest_ms':ms,'pixel':pixel})
 report={'system':system,'variant':variant,'baseline_installed_vga_sha256':baseline_sha,'benchmark_sha256':hashlib.sha256(benchmark).hexdigest(),'info':info,'records':records,'host_wall_seconds':time.monotonic()-host_start,'profile_scope':'One instruction-pointer sample per emulated second after 30 seconds, including startup and idle; not an instruction count. More focused sampling remains necessary.','samples':len(samples),'previous_versions_preserved':True,'host_window_visible':False}
 (case/'results.json').write_text(json.dumps(report,indent=2));(case/'samples.json').write_text(json.dumps(samples,indent=2));print(json.dumps(report),flush=True)
finally:
 try:client.command('quit')
 except Exception:pass
 client.close()
