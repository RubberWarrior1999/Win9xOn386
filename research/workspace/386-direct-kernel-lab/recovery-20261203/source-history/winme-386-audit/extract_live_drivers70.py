from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'extract_boot_files.py').read_text().replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/hardware-protection-live/installed'").replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'").replace('depth<3','depth<5').replace("['WINDOWS','SYSTEM','VMM32']","['WINDOWS','SYSTEM','VMM32','SYSTEM32','DRIVERS']").replace("elif e['name'] in [","elif e['name'].endswith(('.SYS','.VXD')) or e['name'] in [")
exec(compile(s,str(__file__),'exec'))
