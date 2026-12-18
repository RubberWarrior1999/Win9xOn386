from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent;out=root/'reports/install-386-v2/boot-failure'
path=out/'last-boot-validation.json';j=json.loads(path.read_text())
p=out/'after-msxml70/installed/WINDOWS/SYSTEM/MSXML.DLL'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='fb499b2cd497bbdb1ccbb6a3267d11c76e4f4c27fd560657e51358862a5767ca'
with (root/'vm/install-386-v2/disk.img').open('rb')as f:original=hashlib.file_digest(f,'sha256').hexdigest()
assert original=='8f2fd01beb21295f399e65ae48e38994f1c5affd7c24557f241caf378a8b8a27'
j.update({'pid':8276,'msxml_root_fault':'C000001D at 77BED602, CMPXCHG [ECX],EDX',
 'msxml_patch_applied':True,'msxml_api_contract_tests':1304,'msxml_direct_branch_checks':27970,
 'msxml_patch_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'msxml_real_fault_retest_complete':False,
 'msxml_real_fault_retest_pending_reason':'First Windows login dialog requires user interaction; RunOnceEx completion has not yet been verified',
 'normal_boot_automatic':True,'scandisk_completed':True,'first_login_dialog_reached':True,
 'current_setup_stage':'Enter Windows Password, user 386 Test, blank password field',
 'installation_complete':False,'desktop_verified':False,'vm_left_running':True,'cpu_trace_stopped':True,
 'original_disk_sha256':original,'original_disk_unchanged':True,'windows98_vm_closed':True})
path.write_text(json.dumps(j,indent=2))
report=out/'diagnostico-arranque-386.md';s=report.read_text(encoding='utf-8')
s=s.replace('La copia reinició en modo normal y volvió a la interfaz gráfica, PID 8276; está pendiente verificar que pase la operación de RunOnceEx y termine Setup.', 'La copia reinició en modo normal, ScanDisk terminó y llegó al primer diálogo «Enter Windows Password», usuario 386 Test, PID 8276. No apareció un nuevo error. La herramienta no permite automatizar ese diálogo de autenticación; está pendiente la intervención del usuario para verificar RunOnceEx, la finalización de Setup y el escritorio.')
s=s.replace('El primer reinicio entra en modo gráfico; la validación de RunOnceEx está en curso.', 'El primer reinicio entra en modo gráfico, completa ScanDisk y presenta «Enter Windows Password». La lectura del disco confirma MSXML parcheado. No hay nuevas entradas en FAULTLOG; SETUPLOG aún termina con RunOnceEx, por lo que no se declara verificada esa operación ni terminada la instalación.')
s+='\n\nActualización de MSXML: se deja solo Me en ejecución en el primer diálogo de inicio de Windows. El original se volvió a comprobar por SHA-256 y conserva su contenido. La octava etapa se conserva en `runtime-patch/msxml-atomics-patch.json`, `runtime-patch/disk-msxml-patch.json` y `after-msxml70/`. Falta intervención del usuario en el cuadro de autenticación para continuar la validación real.\n'
report.write_text(s,encoding='utf-8')
print('MSXML patch verified on disk; normal boot and first login observed; RunOnceEx and desktop remain unverified. Original disk SHA-256 unchanged.')
