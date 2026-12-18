from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/prepare_memory_controls.py').read_text(encoding='utf-8')
before="[('dlc-original','cx486dlc','cl_gd5422_migrated_isa',stock),('dlc-modified','cx486dlc','cl_gd5422_migrated_isa',r3),('am386-modified','am386dx','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3)]"
after="[('original','cx486dlc','cl_gd5422_migrated_isa',stock),('reconstructed','cx486dlc','cl_gd5422_migrated_isa',O/'fastload-reconstruction/98fe/reconstruct/dibeng.dll'),('veto-dlc','cx486dlc','cl_gd5422_migrated_isa',O/'template-safe-modules/98fe/dibeng.dll'),('veto-am386','am386dx','cl_gd5422_migrated_isa',O/'template-safe-modules/98fe/dibeng.dll')]"
assert before in s;s=s.replace(before,after).replace("/'memory-differential'","/'template-controls'").replace("'memory-differential/preparation.json'","'template-controls/preparation.json'")
exec(compile(s,'generated_template_preparation','exec'))
c=(O/'source/gangload_controls.py').read_text(encoding='utf-8').replace("['original','reconstructed','conventional']","['original','reconstructed','veto-dlc','veto-am386']").replace("/'gangload-controls'","/'template-controls'").replace("O/'emulator-gangload/app/","O/'emulator-template/app/")
# Use existing read-only GP evidence to stop immediately after a fatal GP935.
# The old text API parser can miss a real blue screen; a timeout is never its evidence.
needle="        if n%10==0:\n"
assert needle in c;c=c.replace(needle,"        if n>=45:\n            observed=rpc('w9t metadata')\n            if observed['GP_seen']:\n                outcome='observed_guest_GP0935';break\n"+needle,1)
needle="finally:\n    try:\n        snapshots=rpc('w9g metadata');"
assert needle in c
dump="""finally:
    try:
        detail=rpc('w9t metadata');save(str(case.relative_to(O)/'template-metadata.json'),detail)
        with gzip.open(case/'generated-code-writes.jsonl.gz','wt',encoding='utf-8') as out:
            for first in range(0,detail['changes'],8):
                for row in rpc(f'w9t changes {first} 8')['records']:out.write(json.dumps(row)+'\\n')
        for stage,description in enumerate(detail['stages']):
            if not description['captured']:continue
            target=case/f'post-fixup-stage-{stage}';target.mkdir(exist_ok=True)
            requests=[(0,r['index']-1,r['length'],f\"segment-{r['index']:02}.bin\") for r in description['segments'] if r['base'] and r['length']]
            requests+=[(1,0,description['LDT_bytes'],'LDT.bin'),(2,0,description['GDT_bytes'],'GDT.bin'),(3,0,4096,'loaded-NE-header.bin')]
            for what,index,length,name in requests:
                data=bytearray()
                for first in range(0,length,8192):data.extend(bytes.fromhex(rpc(f'w9t read {stage} {what} {index} {first} {min(8192,length-first)}')['data']))
                (target/name).write_bytes(data)
    except Exception as exc:save(str(case.relative_to(O)/'template-dump-error.json'),{'error':str(exc)})
    try:
        snapshots=rpc('w9g metadata');"""
c=c.replace(needle,dump,1)
(O/'source/template_controls.py').write_text(c,encoding='utf-8')
print('Prepared four signed template/descriptor controls',flush=True)
