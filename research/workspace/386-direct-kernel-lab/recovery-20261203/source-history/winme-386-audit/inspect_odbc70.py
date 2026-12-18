from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'inspect_msdart70.py').read_text().replace('regsvr32-msdart-live','regsvr32-odbc-live').replace('MSDART32.DLL','ODBC32.DLL').replace('0x1edc','0x383d').replace('0x1800','0x3800').replace('0x150','0x100')
exec(compile(s,str(__file__),'exec'))
