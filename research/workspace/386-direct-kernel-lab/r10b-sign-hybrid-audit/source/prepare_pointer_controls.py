from pathlib import Path
O=Path(__file__).resolve().parent.parent
text=(O/'source/prepare_memory_controls.py').read_text(encoding='utf-8')
text=text.replace("('am386-modified','am386dx','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3)","")
text=text.replace("/ 'memory-differential'","/ 'memory-pointer'").replace("/'memory-differential'","/'memory-pointer'").replace("'memory-differential/preparation.json'","'memory-pointer/preparation.json'")
exec(compile(text,'generated_pointer_preparation','exec'))
controller=(O/'source/memory_differential.py').read_text(encoding='utf-8').replace("/'memory-differential'","/'memory-pointer'").replace("O/'emulator-memory/app/", "O/'emulator-memory-pointer/app/")
needle="finally:\n    for name,command in"
assert needle in controller
addition="""finally:
    for which,name in [(0,'copy-pointer-history'),(1,'source-pointer-history')]:
        try:
            head=rpc(f'w9history {which} 0 1')
            save(str(case.relative_to(O)/(name+'-scope.json')),{k:v for k,v in head.items() if k!='records'})
            with gzip.open(case/(name+'.jsonl.gz'),'wt',encoding='utf-8') as out:
                for first in range(0,head['retained'],128):
                    for row in rpc(f'w9history {which} {first} 128')['records']:out.write(json.dumps(row)+'\\n')
        except Exception as exc:save(str(case.relative_to(O)/(name+'-error.json')),{'error':str(exc)})
    for name,command in"""
controller=controller.replace(needle,addition)
(O/'source/memory_pointer.py').write_text(controller,encoding='utf-8')
print('Prepared original/modified pointer controls and controller',flush=True)
