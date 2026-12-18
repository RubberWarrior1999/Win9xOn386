from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'extract_sql_fault70.py').read_text().replace('regsvr32-sqloledb-live','regsvr32-mtxdm-live').replace("'SQLOLEDB.DLL'","'MTXDM.DLL','MSORCL32.DLL'").replace(".rglob('MTXDM.DLL','MSORCL32.DLL')",".rglob('MTXDM.DLL')")
exec(compile(s,str(__file__),'exec'))
print((root/'reports/install-386-v2/boot-failure/regsvr32-mtxdm-live/installed/WINDOWS/FAULTLOG.TXT').read_text(encoding='cp1252',errors='replace').split('**********************************************************************')[-1])
