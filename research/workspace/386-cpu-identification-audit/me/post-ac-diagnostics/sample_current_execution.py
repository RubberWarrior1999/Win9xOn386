from pathlib import Path
import sys
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
src=ROOT/'winme-386-audit/sample_execution70.py'
code=src.read_text().replace("root/'reports/install-386-v2/boot-failure/post-setup-gray-second70/execution-samples.json'",'Path('+repr(str(OUT/'execution-samples.json'))+')')
code=code.replace('range(400)','range(1000)').replace('time.sleep(.02)','time.sleep(.01)')
exec(compile(code,str(src),'exec'),{'__file__':str(src)})
