from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/prepare_memory_controls.py').read_text()
before="[('dlc-original','cx486dlc','cl_gd5422_migrated_isa',stock),('dlc-modified','cx486dlc','cl_gd5422_migrated_isa',r3),('am386-modified','am386dx','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3)]"
after="[('original-am386','am386dx','cl_gd5422_migrated_isa',stock)]"
assert before in s;s=s.replace(before,after).replace("/'memory-differential'","/'generated-block-retired'").replace("'memory-differential/preparation.json'","'generated-block-retired/preparation.json'").replace("O/'guest-signed/BENCH.EXE'","O/'guest-matrix-corrected/BENCH.EXE'")
exec(compile(s,'fresh-retired-profile','exec'),dict(__file__=__file__,__name__='__main__'))
c=(O/'source/generated_frequency_controls.py').read_text().replace("/'generated-block-frequency'","/'generated-block-retired'").replace("/'emulator-generated-frequency/","/'emulator-generated-retired/")
needle="            save(str((target/f\"frequency-{row['index']:04}.json\").relative_to(O)),rpc(f\"w9u frequencies {row['index']}\"))"
assert needle in c;c=c.replace(needle,needle+"\n            save(str((target/f\"retirement-{row['index']:04}.json\").relative_to(O)),rpc(f\"w9u retirement {row['index']}\"))",1)
(O/'source/generated_retired_controls.py').write_text(c,encoding='utf-8')
print('Prepared a fresh retirement-qualified Am386 profile',flush=True)
