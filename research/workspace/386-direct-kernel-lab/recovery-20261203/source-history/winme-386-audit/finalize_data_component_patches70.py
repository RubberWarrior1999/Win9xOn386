from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parent;out=root/'reports/install-386-v2/boot-failure'
path=out/'last-boot-validation.json';j=json.loads(path.read_text());pid=int((root/'vm70/Me - 386 - boot diagnosis/pid.txt').read_text())
j.update({'pid':pid,'current_setup_stage':'Normal boot after MSDART32 and ODBC32 compatibility patches; awaiting RunOnce continuation',
 'msdart_patch_applied':True,'msdart_semantic_tests':6656,'msdart_patch_sha256':'652f7832c6a54a9ab0c25cdd7bc2f67afdd9094a9140e46509c117a102c3ed63',
 'odbc_patch_applied':True,'odbc_semantic_tests':14336,'odbc_patch_sha256':'fa2b176b3c438a59eed8e95c2a8cc31412c2fb47ef769969084727d5af460dfe',
 'pending_component_registration_checks':['C:\\PROGRA~1\\COMMON~1\\System\\ado\\msado15.dll','C:\\PROGRA~1\\COMMON~1\\System\\oledb~1\\msdasql.dll'],
 'msxml_real_fault_retest_pending_reason':'Setup progressed beyond previous RunOnceEx stall; exact MSXML registration not separately verified',
 'installation_complete':False,'desktop_verified':False,'vm_left_running':True,'windows98_vm_closed':False,
 'windows98_state_note':'Another 98 instance was observed during diagnosis; it was not modified in this turn'})
path.write_text(json.dumps(j,indent=2))
report=out/'diagnostico-arranque-386.md';s=report.read_text(encoding='utf-8');lines=s.splitlines()
lines[2]=f'Estado al 5 de octubre de 2026: los nuevos errores de Regsvr32 en MSDART32.DLL y ODBC32.DLL son C000001D por LOCK CMPXCHG. Se aplicaron dos etapas adicionales a la copia, con 20.992 pruebas de equivalencia y lectura del disco verificada. Diez etapas de parches en total. Setup avanzó por ADO/MSADC/OLE DB después de MSDART32 y se reinició con ambas correcciones, PID {pid}. Pendiente comprobar las inscripciones interrumpidas de MSADO15/MSDASQL, la finalización de Setup y el escritorio. No se modificó el disco original.'
report.write_text('\n'.join(lines)+'\n',encoding='utf-8');print('Data component patches documented; real registration verification remains pending.')
