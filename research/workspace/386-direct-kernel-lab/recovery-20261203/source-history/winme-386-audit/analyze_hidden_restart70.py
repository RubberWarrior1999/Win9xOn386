from pathlib import Path
import contextlib,io,json,collections
root=Path(__file__).resolve().parent
s=(root/'analyze_rundll32_fault70.py').read_text().replace('rundll32-kernel32-live','hidden-me-before-restart70')
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
j=json.loads((root/'reports/install-386-v2/boot-failure/hidden-me-before-restart70/exception-analysis.json').read_text())
print(collections.Counter((h['code'],h['pc'])for h in j['hits']))
