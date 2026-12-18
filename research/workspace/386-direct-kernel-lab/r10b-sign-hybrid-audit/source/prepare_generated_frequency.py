from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/prepare_generated_block_controls.py').read_text()
s=s.replace("[('original-am386','am386dx','cl_gd5422_migrated_isa',stock),('original-dlc','cx486dlc','cl_gd5422_migrated_isa',stock)]","[('original-am386','am386dx','cl_gd5422_migrated_isa',stock)]")
# Prepare a new folder and retain the previous controller and results.
s=s.replace('generated-block-controls','generated-block-frequency').replace("c=(O/'source/recipe_corrected.py')","c=(O/'source/recipe_corrected.py')").replace("/'emulator-generated-blocks-r2/","/'emulator-generated-frequency/")
s=s[:s.index("(O/'source/generated_block_controls.py')")]
exec(compile(s,'prepare-generated-frequency-trial','exec'),dict(__file__=__file__,__name__='__main__'))
c=(O/'source/generated_block_controls.py').read_text().replace("/'generated-block-controls'","/'generated-block-frequency'").replace("/'emulator-generated-blocks-r2/","/'emulator-generated-frequency/")
needle="            (target/f\"executed-{row['index']:04}.bin\").write_bytes(bytes.fromhex(rpc(f\"w9u executed {row['index']}\")['bitmap']))"
assert needle in c;c=c.replace(needle,needle+"\n            save(str((target/f\"frequency-{row['index']:04}.json\").relative_to(O)),rpc(f\"w9u frequencies {row['index']}\"))",1)
needle="        recipes=rpc('w9j metadata');"
assert needle in c;c=c.replace(needle,"        save(str(case.relative_to(O)/'copy-coverage.json'),rpc('w9j coverage'))\n"+needle,1)
(O/'source/generated_frequency_controls.py').write_text(c,encoding='utf-8')
print('Prepared fresh Am386 instruction-frequency/all-segment source trial',flush=True)
