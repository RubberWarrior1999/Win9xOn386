"""Document SE independently; preserve FE/Me historical reports and media."""
from pathlib import Path
import json,hashlib,shutil
D=Path(__file__).resolve().parent;R=D.parent/'win98se-386-audit';O=R/'cpu-detection';V=R/'reports/se-automatic-v1'
def main(directory=D):
 patch=json.loads((O/'patch-build.json').read_text());tests=json.loads((O/'tests.json').read_text());iso=json.loads((O/'iso-build.json').read_text());cab=json.loads((O/'cabinet-verification.json').read_text())
 status=json.loads((V/'progress.json').read_text()) if (V/'progress.json').exists() else {'state':'First fresh installation attempt started; complete installation and desktop boot have not been verified.','state_es':'Primer intento de instalación nueva iniciado; todavía no se ha verificado la instalación completa ni el arranque del escritorio.','fresh_installation_attempts':1,'completed_installations':0}
 v2=json.loads((O/'iso-build-v2.json').read_text())
 shutil.copyfile(O/'iso-build-v2.json',directory/'SE-iso-build-v2.json')
 shutil.copyfile(V/'installed-sysdm-check.json',directory/'SE-installed-sysdm-check.json')
 for name in ['patch-build','tests','cabinet-build','cabinet-verification','iso-build']:
  shutil.copyfile(O/(name+'.json'),directory/('SE-'+name+'.json'))
 (directory/'SE-progress.json').write_text(json.dumps(status,indent=2),encoding='utf-8')
 en='''# Windows 98 Second Edition on a 386 — patch report

## Status and scope

{{STATE}}

This report covers the original English Windows 98 SE media supplied by the user, not FE or the Windows Me installation. The earlier SE experiment replaced a late JNE with JMP at W98SETUP.BIN file offset 0x4ACD; it had four isolated gate cases and no verified full installation. The present patch starts from the original SE files and does not retain that experimental late-branch change.

## Exact binary changes

{{TABLE}}

Totals: **3 original instructions changed at 3 sites**, comprising **1 TEST and 2 JE instances**; **5 changed binary bytes**, **0 added instructions**, and **2 modified binaries**. File lengths, NE segment tables, relocations and resources remain unchanged. CAB directory changes and ISO metadata are packaging changes, not additional x86 instruction patches. The diagnostic MBR is separate boot preparation and is not included in these totals.

The early TEST mask changes from 6 to 2: the setup flags for a 386 pass while the 286 still fails. Start setup with `/NM /IS`; `/NM` sets the separate minimum-hardware guard at DS:0772 to zero. `/IS` skips ScanDisk; the test boot floppy additionally uses `/IE` to skip creation of a startup disk.

## Automatic processor identification

SE's original VMM32 DOS loader already performs a real EFLAGS AC check, at file offsets 0x1310–0x132F. Its caller at 0x18CB uses carry to distinguish a 386 and sets the 486 feature bit at DS:00D6 only on the 486 path. The loader and CPUID probe are left byte-for-byte unchanged. Transplanting Me's different loader patch would target unrelated SE code.

In SYSDM's existing non-CPUID name routine, an AMD vendor or missing/unknown vendor could reach the registry-writing block with an empty name. The two JE targets now return to segment 1 offset 0x0FB4, immediately after the existing GetWinFlags call: AX and DX are saved and the existing Intel non-CPUID family branch at 0x111F chooses `80386` or `80486`. Windows then writes its computed Identifier and the existing General page reads/displays it. No fixed `Identifier=80386` is inserted into the registry or installation batch. Intel's existing family path remains usable. The tests cover missing vendor, AuthenticAMD, GenuineIntel and UnknownCPU, not every historical vendor-specific probe.

The CPUID-capable fallthroughs remain unchanged. These two branch tests do not claim complete validation of every CPUID CPU model or every Windows component. Additional instruction compatibility repairs, if exposed during installation or runtime, must be audited separately; no Me runtime DLL substitutions were copied into SE.

## Cabinet and ISO integration

SE splits `sysdm.cpl` across WIN98_25.CAB and WIN98_26.CAB. The original continued member is retained as `sysdm.old` in both cabinets, preserving its continued-folder offsets. A complete patched `sysdm.cpl` is added to an independent MSZIP folder in each cabinet. The new folder is inserted between the first and last original folders so the original LZX continuation and dictionaries remain valid. The original compressed CFDATA streams, set ID, cabinet index and previous/next links remain unchanged.

Native libmspack extraction checked **319 member instances across the two cabinets**: **315 other original member instances identical**, two exact patched SYSDM copies, and two exact reassembled original `sysdm.old` copies. The backup name is not referenced by Setup's file list. This validates native extraction, while actual Setup use is covered by the separate VM attempt.

Replacement CAB extents are appended to the ISO. ISO9660 and Joliet directory extents/sizes and volume lengths are updated, and the single setup-mask byte is changed in its original extent. Both directory trees retain **366 directories and 3,533 files per namespace**. All file payloads except W98SETUP.BIN and those two CABs are identical; the original boot catalog/image is retained. There are 57 changed bytes in the original ISO area, including metadata. The source ISO is preserved.

{{HASHES}}

## Validation and attempts

- 8 early setup-gate cases: original/patched × 286/386/486/586.
- 2 `/NM` guard cases, enabled/disabled.
- 6 original CPU-name/General-page cases and 8 patched cases.
- 2 CPUID-capable branch fallthrough cases.
- 24 cases executing SE's original AC code and its caller: 386/486 × four stack alignments × three incoming feature masks. Unicorn's generic CPU is constrained with explicit 386 POPFD AC masking; this is an isolated model, not a full emulator boot.
- **50 isolated binary-path cases passed**, plus **2 separate diagnostic MBR boot-selection cases**. Registry/string/UI APIs in the name tests are modeled; the actual SE code performs the control flow and writes the computed value to that model.

Two development runs of the isolated harness stopped on harness checks before AC validation (an incorrect expected byte-span length and an oversized memory mapping write). Both were corrected; these were not VM crashes or additional installation attempts. The old experiment's four gate cases are historical and are not added to the new 50-case suite.

{{STATE}} Fresh-install attempts for this revision: {{ATTEMPTS}}; completed installations: {{COMPLETE}}. These counts do not claim an exhaustive history of manual resets.

## 86Box test and use

The independent VM is `Windows 98 SE - 386 - automatic detection` under `win98se-386-audit/vm70`. It uses 86Box 7.0 alpha build 10294 from the existing hash-verified archive, ASUS ISA-386C, Intel i386DX 33 MHz, 387 FPU, 32 MiB RAM, ISA VGA, no network, a fresh 504 MiB FAT16 disk, and the patched ISO. Existing FE, Me and old SE disks are preserved. The batch file uses ordinary name/organization defaults and does not contain a product key.

The boot floppy runs `R:\\WIN98\\SETUP.EXE /NM /IS /IE C:\\MSBATCH.INF`. The test disk MBR boots the floppy until IO.SYS exists, then boots the HDD; this avoids repeating Setup on every reboot. For another VM, mount the patched ISO, boot a suitable DOS/98 startup disk with a CD driver, and run `X:\\WIN98\\SETUP.EXE /NM /IS`, replacing X with the CD drive letter. After setup, open Control Panel → System and check for 80386. A complete install/desktop screenshot remains a separate required verification while the status above is pending.

## Reproduction and evidence

The SE audit directory contains `inspect_cpu_media.py`, `inspect_sysdm.py`, `dump_se_cpu.py`, `build_se_patch.py`, `test_se_patch.py`, `build_se_cabinets.py`, `verify_se_cabinets.py`, `build_se_iso.py`, `prepare_se_vm70.py` and `configure_se_batch.py`. Builders check original bytes/hashes; ISO and VM preparation refuse to overwrite existing results. Stop the associated VM before editing any disk or boot floppy. The original SE ISO is required for a rebuild.

Self-contained records: [binary changes](SE-patch-build.json), [path tests](SE-tests.json), [CAB build](SE-cabinet-build.json), [native CAB verification](SE-cabinet-verification.json), [ISO verification](SE-iso-build.json), [VM progress](SE-progress.json), and [source script hashes](SE-source-evidence-sha256.json). No product keys or Windows binaries are included in the documentation package.
'''
 es='''# Windows 98 Second Edition en un 386 — informe del parche

## Estado y alcance

{{STATE}}

Este informe corresponde a la ISO original en inglés de Windows 98 SE facilitada por el usuario, independiente de FE y de la instalación de Me. El experimento SE anterior cambiaba un JNE tardío por JMP en el desplazamiento de archivo 0x4ACD de W98SETUP.BIN; tenía cuatro casos aislados del control y ninguna instalación completa verificada. El parche actual parte de los archivos originales de SE y no conserva aquel salto experimental.

## Cambios binarios exactos

{{TABLE}}

Totales: **3 instrucciones originales modificadas en 3 puntos**, **1 instancia de TEST y 2 de JE**, **5 bytes binarios cambiados**, **0 instrucciones añadidas** y **2 binarios modificados**. Se conservan las longitudes, tablas de segmentos NE, reubicaciones y recursos. Los cambios del directorio CAB y los metadatos ISO son empaquetado, no más instrucciones x86 parcheadas. El MBR de diagnóstico pertenece a la preparación del arranque y queda fuera de estos recuentos.

La máscara del TEST inicial pasa de 6 a 2: permite las banderas de un 386 y sigue rechazando el 286. Hay que ejecutar Setup con `/NM /IS`; `/NM` pone a cero la protección separada de hardware mínimo en DS:0772. `/IS` omite ScanDisk; el disquete de prueba también usa `/IE` para omitir la creación del disco de inicio.

## Identificación automática del procesador

El cargador DOS original de VMM32 en SE ya comprueba realmente el bit AC de EFLAGS, en los desplazamientos de archivo 0x1310–0x132F. La llamada en 0x18CB usa carry para distinguir el 386 y activa el bit de características 486 en DS:00D6 solo por la ruta del 486. El cargador y la prueba CPUID se conservan idénticos. Trasplantar el parche del cargador de Me modificaría código diferente en SE.

La rutina de nombre sin CPUID de SYSDM podía llegar a la escritura del registro con un nombre vacío cuando el fabricante era AMD, faltaba o era desconocido. Los dos JE ahora vuelven al desplazamiento 0x0FB4 del segmento 1, justo después de la llamada existente a GetWinFlags: guarda AX y DX y reutiliza la ruta Intel sin CPUID en 0x111F para elegir `80386` o `80486`. Windows escribe el Identifier calculado y la página General existente lo lee y muestra. No se introduce un `Identifier=80386` fijo en el registro ni en el lote de instalación. La ruta Intel original sigue disponible. Las pruebas cubren fabricante ausente, AuthenticAMD, GenuineIntel y UnknownCPU, no todas las sondas específicas de fabricantes históricos.

Las rutas con CPUID continúan por sus instrucciones originales. Los dos casos de salto no prueban todos los modelos con CPUID ni todos los componentes de Windows. Si aparecen instrucciones incompatibles durante instalación o uso, habrá que auditarlas por separado; no se copiaron sustituciones de DLL de Me a SE.

## Integración en CAB e ISO

SE reparte `sysdm.cpl` entre WIN98_25.CAB y WIN98_26.CAB. El miembro original dividido se conserva como `sysdm.old` en ambos CAB, con sus desplazamientos de continuación. Se añade un `sysdm.cpl` completo y parcheado a una carpeta MSZIP independiente en cada CAB. La carpeta nueva se coloca entre la primera y la última originales para conservar la continuación y los diccionarios LZX. Los bloques comprimidos CFDATA originales, identificador de conjunto, índice CAB y enlaces anterior/siguiente permanecen idénticos.

La extracción nativa con libmspack verificó **319 instancias de miembros entre ambos CAB**: **315 instancias de otros miembros originales idénticas**, dos copias exactas del SYSDM parcheado y dos reconstrucciones exactas del original `sysdm.old`. Setup no referencia el nombre de respaldo en su lista de archivos. Esto valida la extracción nativa; el uso real por Setup pertenece al intento de máquina virtual separado.

Los CAB nuevos se añaden al final de la ISO. Se actualizan ubicaciones/tamaños en ISO9660 y Joliet y longitudes del volumen; se cambia el byte de máscara del instalador en su ubicación original. Cada espacio de nombres mantiene **366 directorios y 3.533 archivos**. Todos los contenidos salvo W98SETUP.BIN y esos dos CAB son idénticos; se conserva el catálogo y la imagen de arranque. Cambian 57 bytes en la zona original de la ISO, incluidos metadatos. La ISO fuente se conserva.

{{HASHES}}

## Pruebas e intentos

- 8 casos del control inicial: original/parcheado × 286/386/486/586.
- 2 casos de la protección `/NM`, activada/desactivada.
- 6 casos originales y 8 parcheados de nombre de CPU/página General.
- 2 casos que conservan la continuación del salto cuando hay CPUID.
- 24 casos del código AC original de SE y su llamada: 386/486 × cuatro alineaciones de pila × tres máscaras iniciales de características. Se modela explícitamente que POPFD no puede activar AC en un 386; es una prueba aislada en Unicorn, no un arranque completo de 86Box.
- **50 casos aislados de rutas binarias superados**, además de **2 casos separados del MBR de diagnóstico**. Las API de registro, cadenas e interfaz están modeladas; el código real de SE decide el flujo y escribe el valor calculado en ese modelo.

Dos ejecuciones de desarrollo del banco de pruebas se detuvieron antes de validar AC por comprobaciones del propio banco (longitud esperada de bytes incorrecta y escritura mayor que la memoria reservada). Se corrigieron; no fueron fallos de la máquina virtual ni nuevos intentos de instalación. Los cuatro casos del antiguo experimento son históricos y no se suman a los 50 nuevos.

{{STATE}} Intentos de instalación nueva de esta revisión: {{ATTEMPTS}}; instalaciones completas: {{COMPLETE}}. Los recuentos no pretenden cubrir todos los reinicios manuales históricos.

## Prueba y uso en 86Box

La máquina independiente es `Windows 98 SE - 386 - automatic detection`, en `win98se-386-audit/vm70`. Usa 86Box 7.0 alpha compilación 10294 del archivo existente con hash verificado, ASUS ISA-386C, Intel i386DX de 33 MHz, coprocesador 387, 32 MiB de RAM, VGA ISA, sin red, disco FAT16 nuevo de 504 MiB e ISO parcheada. Se conservan los discos de FE, Me y del SE anterior. El lote usa valores corrientes de nombre/organización y no incluye clave de producto.

El disquete ejecuta `R:\\WIN98\\SETUP.EXE /NM /IS /IE C:\\MSBATCH.INF`. El MBR de prueba inicia el disquete hasta que existe IO.SYS y después arranca el disco duro, evitando repetir Setup en cada reinicio. En otra máquina, monta la ISO, inicia DOS o un disquete de 98 con controlador CD y ejecuta `X:\\WIN98\\SETUP.EXE /NM /IS`, sustituyendo X por la letra del CD. Tras instalar, abre Panel de control → Sistema y comprueba que figure 80386. Mientras el estado anterior esté pendiente, falta la verificación separada de instalación completa y captura del escritorio.

## Reproducción y evidencias

La auditoría SE contiene `inspect_cpu_media.py`, `inspect_sysdm.py`, `dump_se_cpu.py`, `build_se_patch.py`, `test_se_patch.py`, `build_se_cabinets.py`, `verify_se_cabinets.py`, `build_se_iso.py`, `prepare_se_vm70.py` y `configure_se_batch.py`. Los constructores comprueban bytes/hashes originales; las preparaciones de ISO y máquina se niegan a sobrescribir resultados existentes. Hay que detener la máquina antes de modificar su disco o disquete. La reconstrucción requiere la ISO SE original.

Registros independientes: [cambios binarios](SE-patch-build.json), [pruebas](SE-tests.json), [CAB](SE-cabinet-build.json), [extracción CAB nativa](SE-cabinet-verification.json), [verificación ISO](SE-iso-build.json), [progreso de la máquina](SE-progress.json) y [hashes de scripts fuente](SE-source-evidence-sha256.json). El paquete documental no incluye claves de producto ni binarios de Windows.
'''
 for lang,body in [('EN',en),('ES',es)]:
  if lang=='EN':
   correction='''## Copy error at 79% and recovery with media v2

The first ISO stopped at 79% with "The file 'sysdm.cpl' on Windows 98 Second Edition CD-ROM cannot be found", source R:\\WIN98. The earlier libmspack tests establish extraction integrity only: they did not establish compatibility with Windows 98 Setup. The exact legacy CAB-parser reason is not proven. The v1 CAB method below is historical and is superseded for this running installation.

Version 2 preserves every original CAB byte-for-byte and adds the patched SYSDM.CPL as a loose file in WIN98. It retains the same W98SETUP mask change. Both ISO9660 and Joliet retain 366 directories and 3,533 original files, plus one new file. Only W98SETUP.BIN changes among original payloads. The complete 1.44 MiB El Torito floppy and boot catalog parameters were verified identical. The original source and v1 ISO are preserved.

The new CD was mounted without rebooting. The dialog cleared and copy progressed to 80%. A read-only consistent FAT snapshot found WINDOWS\\SYSTEM\\SYSDM.CPL with the original binary hash, not the patched hash: this retry copied the original CAB member despite the loose patched file. Therefore v2 resolves this copy failure but does not yet establish automatic installation of the CPU-name modification. No new clean installation of v2 has been tested.

The prepared `apply_se_installed_sysdm.py` can check the installed file read-only, or apply the two audited JE changes with `--apply` after the VM has shut down. Apply requires exclusive Windows access to disk.img, validates the complete original file, saves a file backup, changes only four operand bytes without altering FAT metadata, and verifies the complete patched file afterward. It has been run in check mode only; application and the live CPU label remain pending. No fixed processor name is written to the registry. The instruction totals remain unchanged.

Three ISO-v2 builder runs were needed: the first rejected a changed Joliet filename case; the second rejected the inferred hidden boot-floppy length. The final build preserves original filename case and explicitly retains all 2,880 boot-floppy sectors, including the original single-sector El Torito initial-load parameter. These were builder checks, not guest crashes or fresh installation attempts.

Current recovery medium: `Windows 98 SE - 386 automatic CPU detection v2.iso`. [v2 ISO verification](SE-iso-build-v2.json), [installed file check](SE-installed-sysdm-check.json).

'''
   body=body.replace('## Exact binary changes',correction+'## Exact binary changes').replace('## Cabinet and ISO integration','## Historical v1 cabinet and ISO integration — Setup copy failure')
  else:
   correction='''## Error de copia al 79% y recuperación con el medio v2

La primera ISO se detuvo al 79% con "The file 'sysdm.cpl' on Windows 98 Second Edition CD-ROM cannot be found", origen R:\\WIN98. Las pruebas anteriores de libmspack solo demuestran integridad de extracción: no demostraban compatibilidad con Setup de Windows 98. No se ha probado la causa exacta en el lector CAB antiguo. El método CAB v1 descrito más abajo es histórico y queda sustituido para esta instalación en curso.

La versión 2 conserva cada CAB original byte por byte y añade el SYSDM.CPL parcheado como archivo suelto en WIN98. Mantiene el mismo cambio de máscara en W98SETUP. ISO9660 y Joliet conservan 366 directorios y los 3.533 archivos originales, más un archivo nuevo. Entre los contenidos originales solo cambia W98SETUP.BIN. Se verificaron idénticos el disquete completo de arranque El Torito de 1,44 MiB y los parámetros de su catálogo. Se conservan la fuente y la ISO v1.

Se montó el CD nuevo sin reiniciar. Desapareció el error y la copia pasó al 80%. Una lectura con FAT coherente encontró WINDOWS\\SYSTEM\\SYSDM.CPL con el hash original, no el parcheado: este reintento copió el miembro original del CAB pese al archivo suelto parcheado. Por tanto, v2 resuelve este fallo de copia, pero todavía no demuestra la instalación automática de la modificación del nombre de CPU. No se ha probado una instalación nueva completa de v2.

El script preparado `apply_se_installed_sysdm.py` comprueba el archivo instalado en modo de lectura, o aplica los dos JE auditados con `--apply` después de apagar la máquina virtual. La aplicación exige acceso exclusivo de Windows a disk.img, valida el archivo original completo, guarda una copia del archivo, cambia solo cuatro bytes de operandos sin modificar metadatos FAT y comprueba después el archivo parcheado completo. Solo se ha ejecutado en modo de comprobación; quedan pendientes la aplicación y el nombre de CPU en pantalla. No se escribe un nombre fijo de procesador en el registro. No cambian los recuentos de instrucciones.

Se necesitaron tres ejecuciones del constructor ISO v2: la primera rechazó un cambio de mayúsculas en el nombre Joliet; la segunda rechazó la longitud inferida del disquete oculto de arranque. El resultado conserva el nombre original y los 2.880 sectores del disquete completo, incluido el parámetro original de carga inicial El Torito de un sector. Fueron comprobaciones del constructor, no fallos del invitado ni intentos nuevos de instalación.

Medio actual de recuperación: `Windows 98 SE - 386 automatic CPU detection v2.iso`. [Verificación ISO v2](SE-iso-build-v2.json), [comprobación del archivo instalado](SE-installed-sysdm-check.json).

'''
   body=body.replace('## Cambios binarios exactos',correction+'## Cambios binarios exactos').replace('## Integración en CAB e ISO','## Integración histórica v1 en CAB e ISO — fallo de copia en Setup')
  header='File | File offset | Before | After | Instruction' if lang=='EN' else 'Archivo | Desplazamiento de archivo | Antes | Después | Instrucción'
  table='| '+header+' |\n| --- | --- | --- | --- | --- |\n'+'\n'.join('| '+' | '.join([r['file'],r['file_offset'],r['before'],r['after'],r['instruction']])+' |' for r in patch['changes'])
  h='## Media and binary hashes' if lang=='EN' else '## Hashes de medios y binarios'
  hs=h+'\n\n| '+('Artifact' if lang=='EN' else 'Artefacto')+' | SHA256 |\n| --- | --- |\n'
  hs+='| Original SE ISO | '+iso['source_sha256']+' |\n| Windows 98 SE - 386 automatic CPU detection.iso | '+iso['output_sha256']+' |\n'
  hs+='| Windows 98 SE - 386 automatic CPU detection v2.iso | '+v2['output_sha256']+' |\n'
  for f in patch['files']:hs+='| '+f['file']+' original | '+f['original_sha256']+' |\n| '+f['file']+' patched | '+f['patched_sha256']+' |\n'
  body=body.replace('{{STATE}}',status['state'] if lang=='EN' else status['state_es']).replace('{{TABLE}}',table).replace('{{HASHES}}',hs).replace('{{ATTEMPTS}}',str(status['fresh_installation_attempts'])).replace('{{COMPLETE}}',str(status['completed_installations']))
  (directory/('Windows-98-SE-386-'+lang+'.md')).write_text(body,encoding='utf-8')
 scripts=['inspect_cpu_media.py','inspect_sysdm.py','dump_se_cpu.py','build_se_patch.py','test_se_patch.py','build_se_cabinets.py','verify_se_cabinets.py','build_se_iso.py','prepare_se_vm70.py','configure_se_batch.py','read_se_install_progress.py','sample_se_execution.py']
 scripts+=['build_se_iso_v2.py','find_se_staged_sysdm.py','apply_se_installed_sysdm.py']
 evidence=[{'path':str(R/name),'sha256':hashlib.sha256((R/name).read_bytes()).hexdigest()} for name in scripts]
 (directory/'SE-source-evidence-sha256.json').write_text(json.dumps(evidence,indent=2),encoding='utf-8')
 p=directory/'README.md';text=p.read_text(encoding='utf-8');row='| Windows 98 SE — parche actual / current patch | [Informe en español](Windows-98-SE-386-ES.md) | [English report](Windows-98-SE-386-EN.md) |'
 if row not in text:text=text.replace('| Windows Me |',row+'\n| Windows Me |')
 marker='## Windows 98 SE — 2026-10-06'
 if marker in text:text=text[:text.index(marker)].rstrip()+'\n'
 text+='\n'+marker+'\n\n3 instrucciones originales en 3 puntos (1 TEST, 2 JE), 5 bytes, 0 instrucciones nuevas. 50 pruebas aisladas y 2 de MBR. / 3 original instructions at 3 sites (1 TEST, 2 JE), 5 bytes, 0 added instructions; 50 isolated cases and 2 MBR cases.\n\n'+status['state_es']+' / '+status['state']+'\n'
 p.write_text(text,encoding='utf-8');print('Updated independent SE English/Spanish reports and evidence.')
 if (R.parent/'386-cpu-identification-audit/setup-identity/interactive-boot-media.json').exists():
  import add_setup_identity_update
  add_setup_identity_update.main(directory)
 if (R/'reports/se-msxml-load-error/status.json').exists():
  import add_se_runtime_update
  add_se_runtime_update.main(directory)
if __name__=='__main__':main()
