from pathlib import Path
import json
root=Path(__file__).resolve().parent;r=root/'reports/install-386-v2/boot-failure'
p=r/'last-boot-validation.json';j=json.loads(p.read_text())
j.update(pid=int((root/'vm70/Me - 386 - boot diagnosis/pid.txt').read_text()),
 current_setup_stage='Normal boot after twelve MTXDM CMPXCHG replacements; registration repair for five interrupted DLLs pending',
 mtxdm_patch_applied=True,mtxdm_semantic_tests=12288,mtxdm_direct_branch_checks=1135,
 mtxdm_patch_sha256='6e5d9040d7a9c824bfa546064bcee291de2bf4258d3e4b9a02cc620e9fe3ac71',
 sqloledb_patch_applied=True,sqloledb_api_contract_tests=832,
 windows98_vm_paused=True,windows98_state_note='Paused by explicit user request to prioritize Me',
 registration_probe_sha256='0b7732cce00db9d6820de7416bbfa13a193eea5a2434d7708ea61995f494a8a1',
 pending_component_registration_checks=json.loads((r/'registration-repair70/probe-build.json').read_text())['target_dlls'])
p.write_text(json.dumps(j,indent=2))
p=r/'diagnostico-arranque-386.md';s=p.read_text();a=s.index('Estado al ');e=s.index('\n\n',a)
s=s[:a]+'Estado al 5 de octubre de 2026: se han aplicado doce etapas de parches de CPU en la copia de diagnóstico. El último fallo es C000001D en MTXDM.DLL, al registrar MSORCL32.DLL. Se sustituyeron doce LOCK CMPXCHG, se pasaron 12.288 pruebas de equivalencia y se verificó la lectura del disco. Me se ha reiniciado en modo normal, PID '+str(j['pid'])+'. Windows 98 queda pausado por petición del usuario. Aún no se han verificado la finalización de Setup, los cinco registros interrumpidos ni el escritorio.'+s[e:]
s+='''\n\n## Etapa MTXDM y registro Oracle\n\nRegsvr32 mostró MTXDM.DLL durante el registro de MSORCL32.DLL. La captura conservó C000001D en 69A25E1D, LOCK CMPXCHG [ECX],EDX. Se sustituyeron los doce sitios RVA 5D5B, 5DBE, 5E1D, 5E61, 5EBA, 5EE2, 5F01, 5F4F, 5F90, 5FAF, 6026 y 6073. El puente común ocupa relleno de .text y los trampolines relleno de .reloc; esta última sección se hace ejecutable y residente. El directorio de reubicaciones conserva exactamente sus bytes y tamaño, sin imports nuevos ni crecimiento de archivo.\n\nSe compararon 12.288 casos, doce sitios, dos bases y dos estados de banderas, conservando registros, banderas, memoria y pila activa. Se revisaron 1.135 saltos/llamadas directos y las reubicaciones. SHA-256: 6e5d9040d7a9c824bfa546064bcee291de2bf4258d3e4b9a02cc620e9fe3ac71. Copia completa previa: disk-before-mtxdm-patch.img.\n\nREGFIX incluye ahora cinco componentes, añadiendo C:\\WINDOWS\\SYSTEM\\MSORCL32.DLL. Nueve pruebas de flujo pasan; el ejecutable conserva sus 13.312 bytes y el disco se verificó después de escribir. SHA-256: 0b7732cce00db9d6820de7416bbfa13a193eea5a2434d7708ea61995f494a8a1. La validación real sigue pendiente mientras Setup continúa.\n'''
p.write_text(s)
print('Status updated; completion remains unverified.')
