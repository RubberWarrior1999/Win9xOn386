from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/prepare_memory_controls.py').read_text()
before="[('dlc-original','cx486dlc','cl_gd5422_migrated_isa',stock),('dlc-modified','cx486dlc','cl_gd5422_migrated_isa',r3),('am386-modified','am386dx','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3)]"
after="[('original-dlc','cx486dlc','cl_gd5422_migrated_isa',stock),('safe-dlc','cx486dlc','cl_gd5422_migrated_isa',O/'build-template-safe-ne/native/98fe/dibeng.dll')]"
assert before in s
s=s.replace(before,after).replace("/'memory-differential'","/'recipe-progress'").replace("'memory-differential/preparation.json'","'recipe-progress/preparation-dlc-repeat.json'").replace("O/'guest-signed/BENCH.EXE'","O/'guest-matrix-progress/BENCH.EXE'")
exec(compile(s,'prepare-DLC-baseline-repeat','exec'),dict(__file__=__file__,__name__='__main__'))
