"""Add named identity diagnostics to the existing read-only exporter only."""
import __main__ as main
from pathlib import Path
import ast
assert main.tag == 'me-apps-7' and main.uid.hex() == '90988392aad08eb76fcced52ee7b17a3'
source = (main.E/'integration-round2/source/native_journal_snapshot_extension.py').read_text()
tree = ast.parse(source)
body = next(n.value.value for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'code' for t in n.targets))
functions = ast.parse(body)
node = next(n for n in functions.body if isinstance(n, ast.FunctionDef) and n.name == '_export_live_native_journal')
code = ast.get_source_segment(body, node)
code = code.replace("h=mailmod.header(signed,uid);assert h is not None", "h=mailmod.header(signed,uid);assert h is not None, 'VirtualSheaderinvalid;magic='+signed[:8].hex()+';UID='+signed[0x3c0:0x3d0].hex()")
needle = "assert struct.unpack_from('<I',raw)[0]==0x10e2da7a and raw[16:32]==uid"
replacement = "write(f'windows/{tag}/live-native-identity-check-'+ident+'.json',{'UTC':now(),'UID':uid.hex(),'S_mapping_physical':mappings[0]['physical'],'locator_physical':mail,'S_header_UID':signed[0x3c0:0x3d0].hex(),'J_prefix32':raw[:32].hex(),'J_UID':raw[16:32].hex(),'count':count})\n assert struct.unpack_from('<I',raw)[0]==0x10e2da7a,'Jmagicinvalid:'+raw[:4].hex()\n assert raw[16:32]==uid,'JUIDmismatch:'+raw[16:32].hex()"
assert needle in code
code = code.replace(needle, replacement)
code = code.replace("assert last_saved<=count", "assert last_saved<=count,'Jlastsavedlargerthancurrentcount'")
exec(compile(code, 'Me7-named-native-journal-identity-diagnostics', 'exec'), main.__dict__)
main.write(f'windows/{main.tag}/native-journal-identity-diagnostics-installed.json', {
    'UTC': main.now(), 'UID': main.uid.hex(), 'no_VM_RPC_during_install': True,
    'source_sha256': main.sha(main.E/'integration-round2/source/diagnose_native_journal_identity.py'),
    'expected_identity_mismatch_remains_nonfatal': True,
})
