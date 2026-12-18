from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'extract_msxml_validation70.py').read_text().replace('after-msxml70','after-odbc70').replace("'MSXML.DLL'","'MSXML.DLL','MSDART32.DLL','ODBC32.DLL'")
exec(compile(s,str(__file__),'exec'))
