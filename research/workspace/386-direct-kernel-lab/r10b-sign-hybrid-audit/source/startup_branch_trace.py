from pathlib import Path
import json,sys,types,shutil,re
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r10b-sign-hybrid-audit';tag=sys.argv[1];assert tag in ['am386','dlc'];case=O/'startup-branch'/tag;assert not case.exists();case.mkdir(parents=True);source=O/'windows-profiles/98fe-386-cirrus-setupapi'
shutil.copy2(source/'disk.img',case/'disk.img');shutil.copytree(source/'nvr',case/'nvr');cfg=(source/'86box.cfg').read_text(encoding='utf-8-sig');cfg=re.sub(r'(?m)^cpu_family\s*=.*','cpu_family = '+('am386dx' if tag=='am386' else 'cx486dlc'),cfg);(case/'86box.cfg').write_text(cfg,encoding='utf-8')
vm=types.ModuleType('startup_private');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text().replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')").replace("exe=R/'app/86Box-EISA-master.exe'",'exe=Path('+repr(str(O/'emulator-context-boot/app/86Box-win9x-profiler.exe'))+')');exec(compile(s,vm.__file__,'exec'),vm.__dict__);vm.launch(case,False);c=vm.Client(case)
try:
 c.command('w9f on');result=None
 for n in range(120):
  c.command('step 500');j=c.command('w9c dump')
  if j['probe_count']==256:
   result=j;break
 assert result is not None
 (case/'context-results.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(tag,'captured classifier/post-probe branch window at',c.command('info')['ms'],'ms',flush=True)
finally:
 try:c.command('quit')
 except Exception:pass
 c.close()
