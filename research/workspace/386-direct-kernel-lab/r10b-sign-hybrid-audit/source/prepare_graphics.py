from lab import *
from vm_support import fat_class
import shutil,re,struct,sys
system=sys.argv[1];assert system in['98fe','me'];case=O/'windows-profiles'/(system+'-386-cirrus');assert not case.exists();case.mkdir(parents=True)
entry=next(e for e in json.loads((P/'recovery-20261203/retained-media.json').read_text())['systems']if e['system']==system);source=Path(entry['disk']);assert sha(source)==entry['disk_sha256'];shutil.copy2(source,case/'disk.img');shutil.copytree(source.parent/'nvr',case/'nvr');cfg=(source.parent/'86box.cfg').read_text(encoding='utf-8-sig');cfg=re.sub(r'(?m)^gfxcard\s*=.*','gfxcard = cl_gd5422_migrated_isa',cfg);(case/'86box.cfg').write_text(cfg,encoding='utf-8')
fat=fat_class()(case/'disk.img',True);mods={};changes=[]
for module in['dibeng.dll','gdi.exe']:
 data=fat.read('WINDOWS/SYSTEM/'+module);copy=O/'installed-modules'/system/module;copy.parent.mkdir(parents=True,exist_ok=True);copy.write_bytes(data);path=copy
 if module=='dibeng.dll':path=Path(json.loads((P/'r3/patches.json').read_text())[system][module]['path']);fat.write('WINDOWS/SYSTEM/'+module,path.read_bytes())
 mods[module]={'profile_host_copy':str(path),'profile_sha256':sha(path),'original_sha256':hashlib.sha256(data).hexdigest()}
for module in['cirrus.drv','cirrus.dll','cirrus.vxd','supervga.drv','winmine.exe']:
 paths=list((P/'full-audit/stock'/system).rglob(module));assert paths,module;actual=min(paths,key=lambda p:(not p.parent.name.startswith(('WIN','DRIVER')),len(str(p))));destination=('WINDOWS/'+module)if module=='winmine.exe'else'WINDOWS/SYSTEM/'+module;fat.write(destination,actual.read_bytes());changes.append({'guest_path':destination,'source':str(actual),'sha256':sha(actual)})
fat.write('BENCH.EXE',(O/'guest/BENCH.EXE').read_bytes());fat.write('R10B.TXT',('R10b actual Notepad scrolling workload\r\n'+''.join(f'Line {i:04d}: arithmetic audit, bitmaps and window movement.\r\n'for i in range(700))).encode('ascii'))
for ini in['WINDOWS/SYSTEM.INI','WINDOWS/WIN.INI']:
 data=fat.read(ini)
 if ini.endswith('SYSTEM.INI'):data=re.sub(rb'(?im)^shell\s*=.*',b'shell=C:/BENCH.EXE',data)
 else:data=re.sub(rb'(?im)^run\s*=.*',b'run=',data)
 fat.write(ini,data)
fat.close();save(str(case.relative_to(O)/'preparation.json'),{'system':system,'modules':mods,'source_HDD':str(source),'source_HDD_sha256':entry['disk_sha256'],'benchmark_sha256':sha(O/'guest/BENCH.EXE'),'changes':changes,'expected_display':'Cirrus CL-GD5422 ISA, Microsoft stock Cirrus driver importing DIBENG, 640x480x8','profile_purpose':'Direct bitmap depths24/16/8, cursor, Notepad window moves/scroll, actual stock Minesweeper input; not an FPS benchmark.','original_ISO_HDD_modified':False});print('Prepared private Cirrus graphics clone',system,flush=True)
