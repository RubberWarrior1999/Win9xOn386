from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/prepare_memory_controls.py').read_text(encoding='utf-8')
before="[('dlc-original','cx486dlc','cl_gd5422_migrated_isa',stock),('dlc-modified','cx486dlc','cl_gd5422_migrated_isa',r3),('am386-modified','am386dx','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3)]"
after="[('original-am386','am386dx','cl_gd5422_migrated_isa',stock),('safe-am386','am386dx','cl_gd5422_migrated_isa',O/'build-template-safe-ne/native/98fe/dibeng.dll'),('original-dlc','cx486dlc','cl_gd5422_migrated_isa',stock),('safe-dlc','cx486dlc','cl_gd5422_migrated_isa',O/'build-template-safe-ne/native/98fe/dibeng.dll')]"
assert before in s;s=s.replace(before,after).replace("/'memory-differential'","/'recipe-controls'").replace("'memory-differential/preparation.json'","'recipe-controls/preparation.json'").replace("O/'guest-signed/BENCH.EXE'","O/'guest-matrix/BENCH.EXE'")
exec(compile(s,'generated_recipe_preparation','exec'))
c=(O/'source/template_controls.py').read_text(encoding='utf-8').replace("['original','reconstructed','veto-dlc','veto-am386']","['original-am386','safe-am386','original-dlc','safe-dlc']").replace("/'template-controls'","/'recipe-controls'").replace("O/'emulator-template/app/","O/'emulator-recipes-r2/app/")
needle="            c.command('w9p reset');c.command('w9p on');b.phase(mail,phase);finished=False"
assert needle in c;c=c.replace(needle,"            c.command(f'w9j phase {phase}');c.command('w9p reset');c.command('w9p on');b.phase(mail,phase);finished=False",1)
needle="finally:\n    try:\n        detail=rpc('w9t metadata');"
assert needle in c
addition="""finally:
    try:
        recipes=rpc('w9j metadata');save(str(case.relative_to(O)/'recipe-profile.json'),recipes)
        with gzip.open(case/'code-copy-references.jsonl.gz','wt',encoding='utf-8') as out:
            for first in range(0,recipes['records'],32):
                for row in rpc(f'w9j copies {first} 32')['records']:out.write(json.dumps(row)+'\\n')
        save(str(case.relative_to(O)/'all-faults.json'),rpc('w9f stats'))
    except Exception as exc:save(str(case.relative_to(O)/'recipe-dump-error.json'),{'error':str(exc)})
    try:
        detail=rpc('w9t metadata');"""
c=c.replace(needle,addition,1)
(O/'source/recipe_controls.py').write_text(c,encoding='utf-8')
print('Prepared four matrix/recipe controls with unique run IDs',flush=True)
