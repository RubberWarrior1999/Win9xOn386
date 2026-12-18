"""Create an isolated Windows clone; never edits the latest retained HDDs."""
from pathlib import Path
import sys,json,shutil,hashlib,re
from vm_support import P,O,fat_class
def main():
 system=sys.argv[1];assert system in['98fe','me'];saved=json.loads((P/'recovery-20261203/retained-media.json').read_text());entry=next(x for x in saved['systems']if x['system']==system);source=Path(entry['disk']);assert source.exists();case=O/'windows-profiles'/(system+'-386-r2');assert not case.exists();case.mkdir(parents=True);shutil.copy2(source,case/'disk.img');shutil.copytree(source.parent/'nvr',case/'nvr');cfg=(source.parent/'86box.cfg').read_text(encoding='utf-8-sig');(case/'86box.cfg').write_text(cfg,encoding='utf-8');Fat=fat_class();fat=Fat(case/'disk.img',True);changes=[];mods={}
 for path in['WINDOWS/SYSTEM/DIBENG.DLL','WINDOWS/SYSTEM/GDI.EXE']:
  data=fat.read(path);assert data;name=Path(path).name.lower();mods[name]={'guest_path':path,'original_sha256':hashlib.sha256(data).hexdigest()};out=O/'installed-modules'/system/name;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(data);mods[name]['original_host_copy']=str(out)
  if name=='dibeng.dll':
   layer=json.loads((P/'r3/patches.json').read_text())[system][name];patched=Path(layer['path']).read_bytes();assert hashlib.sha256(patched).hexdigest()==layer['sha256'];fat.write(path,patched);mods[name]['profile_sha256']=layer['sha256'];mods[name]['profile_host_copy']=layer['path'];mods[name]['reason']='Use DIBENG compatibility layer already present in R6e installation media; preserve its ten BSWAP fallbacks. Source installed disks predate that full media.'
  else:mods[name]['profile_sha256']=mods[name]['original_sha256'];mods[name]['profile_host_copy']=str(out)
 bench=(O/'guest-quick/BENCH.EXE').read_bytes();fat.write('BENCH.EXE',bench)
 for path in['WINDOWS/WIN.INI','WINDOWS/SYSTEM.INI']:
  data=fat.read(path);assert data;before=data
  if path.endswith('WIN.INI'):data=re.sub(rb'(?im)^run\s*=.*',b'run=',data)
  else:data=re.sub(rb'(?im)^shell\s*=.*',b'shell=C:/BENCH.EXE',data)
  fat.write(path,data);changes.append({'path':path,'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':hashlib.sha256(data).hexdigest()})
 fat.close();(case/'preparation.json').write_text(json.dumps({'source_HDD':str(source),'source_HDD_sha256':entry['disk_sha256'],'source_not_modified':True,'system':system,'modules':mods,'startup_changes':changes,'benchmark_sha256':hashlib.sha256(bench).hexdigest(),'ISO_modified':False,'window_visible':False},indent=2),encoding='utf-8');print('Prepared private Windows profile',system,flush=True)
if __name__=='__main__':main()
