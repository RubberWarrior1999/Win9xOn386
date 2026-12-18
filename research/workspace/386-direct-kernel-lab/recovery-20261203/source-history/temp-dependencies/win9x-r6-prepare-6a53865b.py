from pathlib import Path
import shutil,json,re,sys,hashlib
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r6';O.mkdir(exist_ok=True)
import types
vmctl=types.ModuleType('private_vmctl');vmctl.__file__=str(R/'86box-eisa-master-local/vmctl.py')
code=Path(vmctl.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')")
exec(compile(code,vmctl.__file__,'exec'),vmctl.__dict__)
sources={'98fe':R/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7','me':R/'winme-386-audit/vm70/Me - 386 - boot diagnosis'}
for name,src in sources.items():
 dst=O/'bench'/name;dst.mkdir(parents=True,exist_ok=True)
 if not (dst/'disk.img').exists():shutil.copy2(src/'disk.img',dst/'disk.img')
 if (src/'nvr').exists() and not (dst/'nvr').exists():shutil.copytree(src/'nvr',dst/'nvr')
 cfg=(src/'86box.cfg').read_text()
 cfg=re.sub(r'^cpu_family\s*=.*','cpu_family = am386dx',cfg,flags=re.M);cfg=re.sub(r'^cpu_speed\s*=.*','cpu_speed = 40000000',cfg,flags=re.M)
 cfg=re.sub(r'^(?:fdd_01_fn|cdrom_01_image_path|uuid)\s*=.*\n','',cfg,flags=re.M)
 (dst/'86box.cfg').write_text(cfg);(dst/'provenance.json').write_text(json.dumps({'source':str(src/'disk.img'),'source_sha256':hashlib.sha256((src/'disk.img').read_bytes()).hexdigest(),'note':'Installed pre-R5 disk; no assumption that R5 files are installed. Private clone; previous versions preserved.'},indent=2))
 print(name,'clone ready',flush=True)
 if '--launch-fe' in sys.argv and name=='98fe':
  print(vmctl.launch(dst,visible=False),flush=True)
  c=vmctl.Client(dst);print(c.command('status'),flush=True);c.close()
