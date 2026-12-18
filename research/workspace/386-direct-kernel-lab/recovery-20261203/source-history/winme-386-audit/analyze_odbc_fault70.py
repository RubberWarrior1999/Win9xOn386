from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'analyze_msdart_fault70.py').read_text().replace('regsvr32-msdart-live','regsvr32-odbc-live').replace('MSDART32.DLL','ODBC32.DLL')
exec(compile(s,str(__file__),'exec'))
