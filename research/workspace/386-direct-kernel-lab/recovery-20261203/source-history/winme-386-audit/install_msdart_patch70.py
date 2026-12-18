from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'install_msxml_patch70.py').read_text().replace('rundll32-kernel32-live/modules','regsvr32-msdart-live/installed').replace('MSXML','MSDART32').replace('msxml','msdart')
exec(compile(s,str(__file__),'exec'))
