from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp')
code=(T/'win9x-r6-runbench.py').read_text()
insert='''
injected=[];not_installed=[]
for folder in ['graphics-selector','second-pass','second-pass/xadd','second-pass/bswap-caves']:
 for selected in json.loads((R/'386-direct-kernel-lab/r6'/folder/'build.json').read_text()):
  if selected['system']!=system:continue
  payload=Path(selected['output']);name=payload.name.upper();targets=[]
  for directory in ['WINDOWS/SYSTEM','WINDOWS/SYSTEM/IOSUBSYS','WINDOWS/SYSTEM32/DRIVERS','WINDOWS/SYSTEM/WBEM']:
   target=directory+'/'+name
   if fat.find(target):targets.append(target)
  if not targets:not_installed.append(name)
  for target in targets:
   old=fat.read(target);fat.write(target,payload.read_bytes());assert fat.read(target)==payload.read_bytes()
   injected.append({'guest_path':target,'baseline_sha256':hashlib.sha256(old).hexdigest(),'prototype':str(payload),'new_sha256':hashlib.sha256(payload.read_bytes()).hexdigest()})
# Exercise the already reviewed VGA change too, preserving the original disk.
fat.write('WINDOWS/SYSTEM/VGA.DRV',(R/'386-direct-kernel-lab/r5/vga-review/patched'/system/'VGA.DRV').read_bytes())
(case/'injected-files.json').write_text(json.dumps({'injected':injected,'optional_files_not_installed':not_installed,'scope':'Boot clone; optional absent drivers are not reported as loaded/tested.'},indent=2))
'''
code=code.replace('fat.close();state=vm.launch',insert+'\nfat.close();state=vm.launch')
code=code.replace("'load_succeeded':True","'load_succeeded':bool(handle)")
exec(compile(code,'R6-hidden-private-disk-boot-check','exec'),globals())
