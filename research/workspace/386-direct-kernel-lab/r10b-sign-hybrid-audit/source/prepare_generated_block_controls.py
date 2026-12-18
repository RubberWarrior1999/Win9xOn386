from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/prepare_memory_controls.py').read_text()
before="[('dlc-original','cx486dlc','cl_gd5422_migrated_isa',stock),('dlc-modified','cx486dlc','cl_gd5422_migrated_isa',r3),('am386-modified','am386dx','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3)]"
after="[('original-am386','am386dx','cl_gd5422_migrated_isa',stock),('original-dlc','cx486dlc','cl_gd5422_migrated_isa',stock)]"
assert before in s
s=s.replace(before,after).replace("/'memory-differential'","/'generated-block-controls'").replace("'memory-differential/preparation.json'","'generated-block-controls/preparation.json'").replace("O/'guest-signed/BENCH.EXE'","O/'guest-matrix-corrected/BENCH.EXE'")
exec(compile(s,'prepare-full-block-controls','exec'),dict(__file__=__file__,__name__='__main__'))
c=(O/'source/recipe_corrected.py').read_text().replace("/'recipe-corrected'","/'generated-block-controls'").replace("/'emulator-recipes-r2/","/'emulator-generated-blocks-r2/")
needle="    try:\n        if mail is not None:(case/'mailbox-final.bin').write_bytes(b.read_phys(mail,SIZE))"
replace="""    try:
        generated=rpc('w9u metadata');save(str(case.relative_to(O)/'generated-objects.json'),generated)
        target=case/'objects';target.mkdir(exist_ok=True)
        for row in generated['objects']:
            content=bytearray()
            for at in range(0,row['length'],8192):content.extend(bytes.fromhex(rpc(f"w9u read {row['index']} {at} {min(8192,row['length']-at)}")['data']))
            (target/f"object-{row['index']:04}.bin").write_bytes(content)
            (target/f"executed-{row['index']:04}.bin").write_bytes(bytes.fromhex(rpc(f"w9u executed {row['index']}")['bitmap']))
    except Exception as exc:save(str(case.relative_to(O)/'generated-object-dump-error.json'),{'error':str(exc)})
    try:
        if mail is not None:(case/'mailbox-final.bin').write_bytes(b.read_phys(mail,SIZE))"""
assert needle in c;c=c.replace(needle,replace,1)
(O/'source/generated_block_controls.py').write_text(c,encoding='utf-8')
print('Prepared two whole-generated-block profiling trials; prior comparisons retained',flush=True)
