from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/prepare_memory_controls.py').read_text(encoding='utf-8')
before="[('dlc-original','cx486dlc','cl_gd5422_migrated_isa',stock),('dlc-modified','cx486dlc','cl_gd5422_migrated_isa',r3),('am386-modified','am386dx','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3)]"
after="[('original','cx486dlc','cl_gd5422_migrated_isa',stock),('reconstructed','cx486dlc','cl_gd5422_migrated_isa',O/'fastload-reconstruction/98fe/reconstruct/dibeng.dll'),('conventional','cx486dlc','cl_gd5422_migrated_isa',O/'fastload-reconstruction/98fe/conventional/dibeng.dll')]"
assert before in s;s=s.replace(before,after).replace("/'memory-differential'","/'gangload-controls'").replace("'memory-differential/preparation.json'","'gangload-controls/preparation.json'")
exec(compile(s,'generated_gangload_preparation','exec'))
c=(O/'source/memory_pointer.py').read_text(encoding='utf-8')
c=c.replace("['dlc-original','dlc-modified','am386-modified','am386-vga']","['original','reconstructed','conventional']").replace("/'memory-pointer'","/'gangload-controls'").replace("O/'emulator-memory-pointer/app/","O/'emulator-gangload/app/")
needle="    layout=prep['DIBENG_layout'];"
assert needle in c
c=c.replace(needle,"    from ne_fastload import parse\n    module_bytes=Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes();module=parse(module_bytes)\n    c.command(f\"w9g config {module['fastload_start']} {module['fastload_length'] if module['fastload_enabled'] else 0}\")\n    for segment in module['segments']:\n        if segment['file_start']:c.command(f\"w9g segment {segment['index']} {segment['file_start']} {segment['file_body_size']} {segment['fixup_bytes']}\")\n"+needle,1)
needle="finally:\n    for which,name in"
assert needle in c
dump="""finally:
    try:
        snapshots=rpc('w9g metadata');save(str(case.relative_to(O)/'gangload-snapshots.json'),snapshots)
        snapshot_dir=case/'snapshots';snapshot_dir.mkdir(exist_ok=True)
        for kind,rows in [('copy',snapshots['records']),('cache',snapshots['caches'])]:
            for record in rows:
                data=bytearray()
                for first in range(0,record['length'],8192):data.extend(bytes.fromhex(rpc(f\"w9g {kind} {record['index']} {first} {min(8192,record['length']-first)} 0\")['data']))
                (snapshot_dir/f\"{kind}-{record['index']:03}.bin\").write_bytes(data)
    except Exception as exc:save(str(case.relative_to(O)/'gangload-snapshots-error.json'),{'error':str(exc)})
    for which,name in"""
c=c.replace(needle,dump,1)
(O/'source/gangload_controls.py').write_text(c,encoding='utf-8')
print('Prepared three signed, single-use Cx486DLC/Cirrus controls',flush=True)
