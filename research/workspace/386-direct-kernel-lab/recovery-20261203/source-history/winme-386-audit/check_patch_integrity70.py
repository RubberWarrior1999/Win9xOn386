"""Read-only verification of installed patched files against expected hashes."""
from pathlib import Path
import contextlib,io,json,hashlib
root=Path(__file__).resolve().parent;r=root/'reports/install-386-v2/boot-failure'
out=r/'patch-integrity70/installed'
expected={
'VMM32.VXD':'e50edfe9aa1a3db9fd230ebccd0883e79d0ea36817353ef71551439c50796fca',
'KERNEL32.DLL':'ac9bf4fc4f6d03e1ccc1f0a9293b3e5d196aa9d8bad825629ab533f65e804a25',
'SHLWAPI.DLL':'f6434825e55789373c9840bee59337ea5b9f24a7964f04d39f55f2d8dacae6f4',
'TCPIP.SYS':'8f63dccd0a57aed5301c6b6924cdf850cc6d1c5ddfa4322c0c6510c55e9279fe',
'MSXML.DLL':'fb499b2cd497bbdb1ccbb6a3267d11c76e4f4c27fd560657e51358862a5767ca',
'MSDART32.DLL':'652f7832c6a54a9ab0c25cdd7bc2f67afdd9094a9140e46509c117a102c3ed63',
'ODBC32.DLL':'fa2b176b3c438a59eed8e95c2a8cc31412c2fb47ef769969084727d5af460dfe',
'SQLOLEDB.DLL':'b60c72fb3a58600be2f2eefbaf2a91bfebfa4a224c40414628c3e0c2824e51c8',
'MTXDM.DLL':'6e5d9040d7a9c824bfa546064bcee291de2bf4258d3e4b9a02cc620e9fe3ac71',
'MSJAVA.DLL':'bba37b68a307e3394b1d16c2934da75e37791daca1e0c2bbea24f102c3d7e266',
'MSOERT2.DLL':'56f82e0b988d227887ceb45642e882cd758c1a89bb00772e0eb73c2f2ef0f979',
'REGFIX.EXE':'2431e244f57f650e94b358f34697621af056c415305d60cfc80d5bfb49a3c87e'}
s=(root/'extract_boot_files.py').read_text()
s=s.replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/patch-integrity70/installed'")
s=s.replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'")
s=s.replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("if depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']:","if depth<10:")
old="['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']"
assert old in s;s=s.replace(old,repr(list(expected)))
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
records=[]
for name,sha in expected.items():
 files=list(out.rglob(name));assert files,name
 for p in files:
  actual=hashlib.sha256(p.read_bytes()).hexdigest()
  records.append({'path':str(p.relative_to(out)),'sha256':actual,'expected':sha,'match':actual==sha})
(out.parent/'integrity.json').write_text(json.dumps(records,indent=2))
for record in records:print(record['path'], 'OK' if record['match'] else 'HASH CHANGED')
assert all(x['match']for x in records),'Installed patch hash changed'
