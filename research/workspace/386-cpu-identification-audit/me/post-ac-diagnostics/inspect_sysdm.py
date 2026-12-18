from pathlib import Path
import contextlib,io
OUT=Path(__file__).resolve().parent
root=OUT.parents[1]
src=(root/'inspect_sysdm_ne98.py').read_text()
src=src.replace("(root/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL')",'Path('+repr(str(OUT/'installed/WINDOWS/SYSTEM/SYSDM.CPL'))+')')
for name in ('sysdm-ne-metadata.json','sysdm-references.txt','sysdm-strings.json'):
    src=src.replace("root/'98fe/"+name+"'",'Path('+repr(str(OUT/name))+')')
with contextlib.redirect_stdout(io.StringIO()) as buf:exec(compile(src,str(root/'inspect_sysdm_ne98.py'),'exec'),{'__file__':str(root/'inspect_sysdm_ne98.py')})
print(buf.getvalue()[:18000])
