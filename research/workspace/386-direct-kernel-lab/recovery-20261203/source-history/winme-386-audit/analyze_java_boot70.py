from pathlib import Path
import contextlib,io,json,collections,sys
root=Path(__file__).resolve().parent
folder=sys.argv[1]if len(sys.argv)>1 else 'msjava-patch-boot70'
s=(root/'analyze_rundll32_fault70.py').read_text().replace('rundll32-kernel32-live',folder)
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
j=json.loads((root/'reports/install-386-v2/boot-failure'/folder/'exception-analysis.json').read_text())
print(collections.Counter((h['code'],h['pc'])for h in j['hits']))
