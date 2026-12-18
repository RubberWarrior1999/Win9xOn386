from lab import *
from vm_support import fat_class
import shutil,re
s=(O/'source/generated_mode8_builder.py').read_text(encoding='utf-8')
s=s.replace("'KERNEL32.dll':['Sleep'","'KERNEL32.dll':['GetSystemInfo','Sleep'")
needle=' for cap,at in [(12,32),(8,36),(10,40),(14,44)]:'
extra=" code +=[f'push {d+0x3500}',call('GetSystemInfo'),f'mov eax,[{d+0x3500+24}]',f'mov [{d+48}],eax',f'movzx eax,word ptr [{d+0x3500+32}]',f'mov [{d+52}],eax',f'movzx eax,word ptr [{d+0x3500+34}]',f'mov [{d+56}],eax']\n"
assert needle in s;s=s.replace(needle,extra+needle,1).replace("guest=O/'guest-mode8'","guest=O/'guest-context'")
(O/'source/generated_context_builder.py').write_text(s,encoding='utf-8');exec(compile(s,'private-context-guest','exec'),dict(__name__='__main__',__file__=__file__))
src=O/'windows-profiles/98fe-386-cirrus-setupapi';stock=next((P/'full-audit/stock/98fe').rglob('dibeng.dll'));r3=Path(json.loads((P/'r3/patches.json').read_text())['98fe']['dibeng.dll']['path']);fixed=O/'fastload-repair/98fe/dibeng.dll';rows=[]
for label,cpu,card,dib in [('am386-cirrus','am386dx','cl_gd5422_migrated_isa',r3),('dlc-cirrus','cx486dlc','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3),('dlc-vga','cx486dlc','vga',r3),('dlc-fixed','cx486dlc','cl_gd5422_migrated_isa',fixed),('dlc-stock','cx486dlc','cl_gd5422_migrated_isa',stock)]:
    dest=O/'causal-context'/label;assert not dest.exists();dest.mkdir(parents=True)
    shutil.copy2(src/'disk.img',dest/'disk.img');f=fat_class()(dest/'disk.img',True);f.write('BENCH.EXE',(O/'guest-context/BENCH.EXE').read_bytes());f.write('WINDOWS/SYSTEM/DIBENG.DLL',dib.read_bytes());f.close()
    shutil.copytree(src/'nvr',dest/'nvr');cfg=(src/'86box.cfg').read_text(encoding='utf-8-sig');cfg=re.sub(r'(?m)^cpu_family\s*=.*','cpu_family = '+cpu,cfg);cfg=re.sub(r'(?m)^gfxcard\s*=.*','gfxcard = '+card,cfg);(dest/'86box.cfg').write_text(cfg,encoding='utf-8');prep=json.loads((src/'preparation.json').read_text());prep['benchmark_sha256']=sha(O/'guest-context/BENCH.EXE');prep['modules']['dibeng.dll'].update(profile_host_copy=str(dib),profile_sha256=sha(dib));prep['initial_HDD_sha256']=sha(dest/'disk.img');(dest/'preparation.json').write_text(json.dumps(prep,indent=2),encoding='utf-8');rows.append({'case':label,'CPU':cpu,'card':card,'initial_HDD_sha256':prep['initial_HDD_sha256'],'DIBENG_sha256':sha(dib)})
    print('Prepared causal control',label,flush=True)
assert len({r['initial_HDD_sha256'] for r in rows[:4]})==1
save('causal-context/preparation.json',{'cases':rows,'primary_four_disks_initially_byte_identical':True,'same_RAM':32768,'same_emulator_sha256':sha(O/'emulator-context/app/86Box-win9x-profiler.exe'),'changes_in_primary_matrix':'Only CPU family and emulated graphics adapter. Guest PnP may react to the adapter; actual driver/mode is observed, not assumed.','reference_disks_and_ISOs_modified':False})
