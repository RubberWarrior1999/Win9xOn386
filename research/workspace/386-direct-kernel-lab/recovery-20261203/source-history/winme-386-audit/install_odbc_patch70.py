from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'install_msxml_patch70.py').read_text().replace('rundll32-kernel32-live/modules','regsvr32-odbc-live/installed').replace('MSXML','ODBC32').replace('msxml','odbc')
exec(compile(s,str(__file__),'exec'))
