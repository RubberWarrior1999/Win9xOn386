from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp');s=(T/'win9x-r6-glu-loadtest.py').read_text().replace('graphics-selector','graphics-selector-strict').replace('loadtest','loadtest-strict')
exec(compile(s,'strict-three-site-Windows-load-test','exec'),{'__name__':'strict_GLU_loadtest_builder'})
