from pathlib import Path
import json
root=Path(__file__).resolve().parent;r=root/'reports/install-386-v2/boot-failure'
p=r/'last-boot-validation.json';j=json.loads(p.read_text());j.update(pid=int((root/'vm70/Me - 386 - boot diagnosis/pid.txt').read_text()),current_setup_stage='Normal reboot after successful six COM registrations and XMLDSO4/DAJAVA repair; first Explorer launch showed MSOERT2 invalid page fault during DLL detach. Awaiting normal-boot reproduction.',explorer_fault={'module':'MSOERT2.DLL','code':'0xc0000005','pc':'0x78a24ffc','rva':'0x4ffc','context':'DLL_PROCESS_DETACH cleanup; no MSOERT2 patch applied'},java_packages_verified_on_disk=True,desktop_verified=False,installation_complete=False,vm_left_running=True,windows98_paused=True)
p.write_text(json.dumps(j,indent=2))
p=r/'diagnostico-arranque-386.md';s=p.read_text();a=s.index('Estado al ');e=s.index('\n\n',a)
s=s[:a]+'Estado al 5 de octubre de 2026: Windows 98 sigue pausado. Reparación de COM y Java completada: seis S_OK, XMLDSO4/DAJAVA etapa 12=0 y COMPLETE=0. Las seis namespaces persistieron en SYSTEM.DAT y sus ZIP reales pasan CRC. Primer Explorer falló en MSOERT2 durante limpieza al descargar DLL. Se prueba un arranque normal sin reparador, PID '+str(j['pid'])+'. Escritorio aún no verificado.'+s[e:]
title='## Explorer después de la reparación COM/Java'
if title not in s:
 s+='\n\n'+title+'\n\nEn el disco se verificaron las seis namespaces y los ZIP PBVNHZBZ (48 entradas XML) y U331VRFJ (169 entradas DirectAnimation), sin error CRC. SYSTEM.INI volvió a shell=Explorer.exe y WIN.INI run quedó vacío. Se conserva disk-after-com-java-success.img.\n\nFAULTLOG y captura de RAM muestran C0000005 en 78A24FFC, MSOERT2 RVA4FFC. La instrucción es MOV EAX,[78A2F484], compatible con 386; la pila retorna a DllMain durante DLL_PROCESS_DETACH. Es posible que sea un error secundario del cierre y no se atribuye a CPU todavía. No se modifica MSOERT2. Se repite un arranque normal sin cargar el reparador y se capturan primeros registros de excepción de manera de solo lectura.\n'
p.write_text(s);print('Successful repair and unverified Explorer fault recorded.')
