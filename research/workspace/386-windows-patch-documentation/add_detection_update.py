"""Append the 6 October CPU-detection and ISO update to regenerated reports."""
from pathlib import Path
import json,hashlib
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent;AUDIT=ROOT/'386-cpu-identification-audit';MEDIA=AUDIT/'iso-update'

def main(directory=HERE):
 directory=Path(directory)
 media=json.loads((MEDIA/'iso-build.json').read_text());fe=next(r for r in media if r['system']=='98fe');me=next(r for r in media if r['system']=='me')
 cabinets=json.loads((MEDIA/'cabinet-build.json').read_text());cab_tests=json.loads((MEDIA/'cabinet-verification.json').read_text())
 prep=json.loads((AUDIT/'98fe/automatic-family-patch/preparation.json').read_text());ac=json.loads((MEDIA/'me/ac-media-build-and-tests.json').read_text());sysdm=json.loads((AUDIT/'me/post-ac-diagnostics/sysdm-patch-tests.json').read_text())
 assert sum(r['unchanged_members_extracted_and_compared'] for r in cab_tests)==570
 assert ac['tests']==45 and sysdm['legacy_cases_passed']+sysdm['CPUID_present_branch_checks']==16
 inventory={
  'date':'2026-10-06','scope':'CPU-detection additions to the historical patches; ISO outputs retain installer gate patches but do not integrate the fourteen historical Me runtime patch stages.',
  'windows_98_fe':{'new_modified_instructions':2,'new_instances':2,'new_entry_sites':2,'new_added_instructions':0,'SYSDM_changed_bytes':4,'installer_plus_CPU_name_changed_instructions':3,'installer_plus_CPU_name_uncompressed_file_changed_bytes':5,'CPU_name_tests':16,'new_ISO_full_installation_tests':0,'installed_VM_patch_applied':False},
  'windows_me':{'new_modified_original_instructions':2,'new_instances':2,'new_entry_sites':2,'new_stub_instructions':17,'replacement_call_and_nops_instructions':3,'loader_changed_bytes':44,'SYSDM_changed_bytes':2,'new_incompatible_opcode_replacements':0,'historical_plus_detection_entry_sites_including_installer':76,'historical_plus_detection_changed_original_encodings_including_installer':158,'historical_plus_detection_entry_instruction_positions_including_installer':160,'runtime_binary_patch_stages_after_additions':16,'recorded_cases_including_CPU_detection_excluding_installer':74341,'new_detection_cases':61,'ISO_installer_plus_detection_uncompressed_file_changed_bytes':47,'new_ISO_full_installation_tests':0,'installed_VM_AC_and_SYSDM_patch_applied':True},
  'media':media,'cabinet_verification':cab_tests,'ISO_build_attempts':{'failed_pre_write_Joliet_case_lookup':1,'successful_output_builds':2,'guest_boot_attempts_for_these_ISOs':0},
  'earlier_AC_development':'The initial isolated assembly test caught an operand-size RET problem. The 46-byte final stub uses RET16; no defective variant was installed.',
 }
 (directory/'detection-improvement-inventory.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
 # Self-contained evidence is included in the documentation ZIP, without binaries.
 for source,dest in [(MEDIA/'iso-build.json','iso-build.json'),(MEDIA/'iso-tree-verification.json','iso-tree-verification.json'),(MEDIA/'cabinet-build.json','cabinet-build.json'),(MEDIA/'cabinet-verification.json','cabinet-verification.json'),(AUDIT/'98fe/automatic-family-patch/tests.json','98fe-CPU-name-tests.json'),(AUDIT/'me/post-ac-diagnostics/sysdm-patch-tests.json','Me-CPU-name-tests.json'),(MEDIA/'me/ac-media-build-and-tests.json','Me-media-AC-tests.json')]:
  (directory/dest).write_bytes(source.read_bytes())
 evidence_paths=[AUDIT/'98fe/automatic-family-patch/prepare.py',AUDIT/'98fe/automatic-family-patch/test_patch.py',AUDIT/'98fe/automatic-family-patch/preparation.json',AUDIT/'me/post-ac-diagnostics/build_sysdm_patch.py',AUDIT/'me/ac-detection-patch/build_patch.py',AUDIT/'me/ac-detection-patch/boot-verification.json',MEDIA/'build_ac_media.py',MEDIA/'build_cabinets.py',MEDIA/'verify_cabinets.py',MEDIA/'build_isos.py',MEDIA/'iso-build.json',MEDIA/'cabinet-build.json',MEDIA/'cabinet-verification.json',MEDIA/'verify_iso_trees.py',MEDIA/'iso-tree-verification.json']
 records=[{'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in evidence_paths]
 (directory/'detection-source-evidence-sha256.json').write_text(json.dumps(records,indent=2),encoding='utf-8')

 def media_section(row,lang):
  name=Path(row['output_iso']).name
  common=f"""| {'Output ISO' if lang=='EN' else 'ISO de salida'} | `{name}` |
| SHA256 | `{row['output_sha256']}` |
| {'ISO bytes' if lang=='EN' else 'Bytes de la ISO'} | {row['output_bytes']:,} |
| {'Changed bytes in the old ISO area' if lang=='EN' else 'Bytes cambiados en el área anterior de la ISO'} | {row['original_area_changed_bytes']} |
"""
  if lang=='EN':
   text='''### ISO integration and reproduction

The new ISO is a separate copy of the earlier experimental installer ISO. The existing early CPU gate change remains present; continue starting Setup with `/NM` using the DOS/CD-ROM startup environment described earlier. These source discs had no El Torito boot catalog, and this update does not add one.

The patch is inside the CAB member Setup extracts. It is not an added registry label or a loose demonstration file. The original cabinets use solid compression and belong to a cabinet chain. To preserve all of that data, `build_cabinets.py` inserts one independent MSZIP folder between the first and last folders and directs the selected file record to it. The original compressed streams, cabinet set ID/index and previous/next links stay byte-identical. Other file records still resolve to their original stream and offset. Microsoft `makecab.exe` creates the new MSZIP stream.

The replacement cabinets are appended to the ISO. ISO 9660 and Joliet directory records point to the new extents, and both volume-size fields are updated. A full byte comparison confirms that only these metadata fields change in the old area; the old CAB bytes remain there as unreferenced data. This explains why ISO size and changed-byte counts differ from the few changed bytes in the extracted binaries.

| Item | Value |
| --- | --- |
'''+common+'''
Reproduction uses [build_ac_media.py](../386-cpu-identification-audit/iso-update/build_ac_media.py), [build_cabinets.py](../386-cpu-identification-audit/iso-update/build_cabinets.py), [verify_cabinets.py](../386-cpu-identification-audit/iso-update/verify_cabinets.py), then [build_isos.py](../386-cpu-identification-audit/iso-update/build_isos.py). The first script is needed only for Me. These scripts use the existing audit files and dependency directories; they are not universal patchers. The ISO builder verifies the exact source hash and refuses to overwrite an existing output.

Across both systems, the native cabinet extractor reproduced all three patched members exactly and compared **570 other extracted files byte-for-byte**. Every original CFDATA stream was also compared directly. Both ISO directory trees resolve the replacements, and the early installer gate is still patched. See [iso-build.json](iso-build.json), [cabinet-verification.json](cabinet-verification.json) and [detection-improvement-inventory.json](detection-improvement-inventory.json).

There was one ISO preparation failure before any output write: Joliet directory names use different letter case. Resolving the observed Joliet paths fixed it, after which both copies were built successfully. These are packaging attempts, not installation attempts. **No new full installation or guest boot of these ISO copies has been performed.**

The cabinet structure reference is Microsoft's [MS-CAB specification](https://download.microsoft.com/download/4/D/A/4DA14F27-B4EF-4170-A6E6-5B1EF85B1BAA/%5BMS-CAB%5D.pdf).
'''
  else:
   text='''### Integración en la ISO y reproducción

La nueva ISO es una copia independiente de la ISO experimental anterior. Conserva el cambio inicial de comprobación de CPU; se sigue iniciando Setup con `/NM` desde el entorno DOS con CD-ROM descrito antes. Estos discos de origen no tenían catálogo de arranque El Torito y esta actualización no añade uno.

El parche está dentro del archivo CAB que extrae Setup. No consiste en añadir una etiqueta al registro ni un archivo suelto de demostración. Los CAB originales utilizan compresión sólida y forman una cadena. Para conservar esos datos, `build_cabinets.py` inserta una carpeta MSZIP independiente entre la primera y la última, y dirige a ella la entrada del archivo seleccionado. Los flujos comprimidos originales, el identificador/índice de la cadena y los enlaces anterior/siguiente permanecen idénticos. Las otras entradas siguen apuntando a su flujo y offset originales. Microsoft `makecab.exe` crea el nuevo flujo MSZIP.

Los CAB sustitutos se añaden al final de la ISO. Las entradas de directorio ISO 9660 y Joliet apuntan a las nuevas ubicaciones, y se actualizan ambos campos de tamaño del volumen. La comparación completa confirma que solo cambian esos campos de metadatos en el área anterior; los CAB antiguos quedan allí como datos sin referencias. Por eso el tamaño y los bytes modificados de la ISO no equivalen a los pocos bytes cambiados de los binarios extraídos.

| Elemento | Valor |
| --- | --- |
'''+common+'''
La reproducción utiliza [build_ac_media.py](../386-cpu-identification-audit/iso-update/build_ac_media.py), [build_cabinets.py](../386-cpu-identification-audit/iso-update/build_cabinets.py), [verify_cabinets.py](../386-cpu-identification-audit/iso-update/verify_cabinets.py) y después [build_isos.py](../386-cpu-identification-audit/iso-update/build_isos.py). El primer script solo se necesita para Me. Utilizan los archivos de auditoría y las carpetas de dependencias existentes; no son parcheadores universales. El generador de ISO exige el hash exacto de origen y rechaza sobrescribir una salida existente.

Entre ambos sistemas, el extractor nativo reprodujo exactamente los tres archivos parcheados y comparó **otros 570 archivos extraídos byte por byte**. También se compararon directamente todos los flujos CFDATA originales. Ambos árboles de directorios de las ISO resuelven las sustituciones y conservan la modificación inicial del instalador. Véanse [iso-build.json](iso-build.json), [cabinet-verification.json](cabinet-verification.json) y [detection-improvement-inventory.json](detection-improvement-inventory.json).

Hubo un fallo de preparación de ISO antes de escribir ninguna salida: los nombres de directorio Joliet utilizan otras mayúsculas/minúsculas. Se corrigió resolviendo las rutas Joliet observadas y después se generaron las dos copias. Son intentos de empaquetado, no de instalación. **No se ha realizado una instalación completa nueva ni un arranque invitado con estas ISO.**

La referencia de estructura CAB es la [especificación MS-CAB de Microsoft](https://download.microsoft.com/download/4/D/A/4DA14F27-B4EF-4170-A6E6-5B1EF85B1BAA/%5BMS-CAB%5D.pdf).
'''
  return text

 fe_table='''| Segment 1 / Segmento 1 | File offset / Offset de archivo | Before / Antes | After / Después | Destination / Destino |
| --- | --- | --- | --- | --- |
| `0x1148` | `0x2198` | `0F 84 06 01` | `0F 84 B8 FE` | `0x1252` → `0x1004` |
| `0x14A6` | `0x24F6` | `0F 84 A8 FD` | `0F 84 5A FB` | `0x1252` → `0x1004` |
'''
 fe_hash=f"""| SYSDM.CPL before / antes | `{prep['SYSDM_source_sha256']}` |
| SYSDM.CPL after / después | `{prep['SYSDM_patched_sha256']}` |
"""
 me_hash=f"""| SYSDM.CPL before / antes | `{sysdm['original_sha256']}` |
| SYSDM.CPL after / después | `{sysdm['patched_sha256']}` |
| Setup VMM32.VXD before / antes | `{ac['original_sha256']}` |
| Setup VMM32.VXD after / después | `{ac['patched_sha256']}` |
| Installed / instalado VMM32.VXD after / después | `5c01623cfe198ae6ee0dbaf5335e44765d2c5a661f799348487c9453c0b0ac6a` |
"""
 sections={
 ('Windows-98-386','EN'):'''## Update — 6 October 2026: automatic processor naming

System Properties now has a patched naming path that uses Windows' own `GetWinFlags` result for processors without CPUID. It chooses the existing `80386` or `80486` text from the reported family. It does not hard-code 80386 or require a manually entered `Identifier`. Windows still uses the normal CPU registry value as a generated cache, which System Properties then reads.

The earlier installed FE machine already reported family 386 correctly; its missing label was a presentation-path problem. Its CPU was subsequently changed to Intel i386DX at 33 MHz. The old workaround added `Identifier=80386` manually. That workaround remains historical evidence, but is not included in this ISO update.

### Exact SYSDM change

The GenuineIntel path already saved `GetWinFlags` at segment offset `0x1004` and selected the legacy family at `0x10F1`. The no-CPUID paths for AuthenticAMD and missing/unrecognized vendors jumped to `0x1252` without generating a name. Two conditional branches now go to `0x1004`, reusing the existing local-variable save and family selection. AX/DX come from the immediately preceding real `GetWinFlags` call. The CPUID-present branch is unchanged. The original Intel path and its optional 80387 suffix remain available.

'''+fe_table+'''
This changes **two JE instructions, two instances and four operand bytes**, with **zero added instructions**. File size, NE segment tables, relocations and resources remain unchanged. Together with the one-byte installer TEST change, the FE media now contains **three modified original instruction instances/sites and five changed bytes in the uncompressed binaries**. This count excludes CAB/ISO metadata and compression.

| SHA256 item | Value |
| --- | --- |
'''+fe_hash+'''
### Validation and installed-machine status

Six original-path cases, eight patched cases and two CPUID-present branch checks passed: **16 cases**. They execute the actual CPU-name routine and General-page read/display code in Unicorn with registry/string/UI APIs modeled. Patched cases start without `Identifier`, cover missing, AuthenticAMD, GenuineIntel and unknown vendors, and require 80386 for family 386 and 80486 for family 486. Full naming on modern CPUID processors was not retested. See [98fe-CPU-name-tests.json](98fe-CPU-name-tests.json).

The same two-branch candidate passed before ISO packaging; no additional machine-code revision was needed for the ISO. A stopped-disk registry cleanup was staged to remove the previous manual label while preserving all other **10,111 live keys**, allocation and file size. The user stopped Computer Use with Escape before that guest-disk installation. **The FE virtual disk has not received this automatic-name patch; the new ISO has.** Updating an ISO does not update an existing guest installation. For an existing FE guest, use the backed-up offline replacement and cleanup procedure in [prepare.py](../386-cpu-identification-audit/98fe/automatic-family-patch/prepare.py) and [install.py](../386-cpu-identification-audit/98fe/automatic-family-patch/install.py), with the VM stopped and fresh source verification. Those scripts are tied to the preserved local files; do not write a running VM's disk.

'''+media_section(fe,'EN'),
 ('Windows-98-386','ES'):'''## Actualización — 6 de octubre de 2026: nombre automático del procesador

Propiedades del sistema dispone ahora de una ruta parcheada que utiliza el resultado real de `GetWinFlags` para procesadores sin CPUID. Elige el texto existente `80386` o `80486` según la familia detectada. No fija 80386 ni exige introducir `Identifier` manualmente. Windows sigue utilizando el valor normal del registro de CPU como caché generado, que después lee Propiedades.

La máquina FE ya devolvía correctamente la familia 386; la etiqueta vacía era un problema de la ruta de presentación. Su CPU se cambió posteriormente a Intel i386DX de 33 MHz. La solución anterior añadió `Identifier=80386` manualmente. Se conserva como evidencia histórica, pero no se incluye en esta actualización de ISO.

### Cambio exacto de SYSDM

La ruta GenuineIntel ya guardaba `GetWinFlags` en el offset de segmento `0x1004` y elegía la familia antigua en `0x10F1`. Las rutas sin CPUID para AuthenticAMD y fabricante ausente/no reconocido saltaban a `0x1252` sin generar el nombre. Dos saltos condicionales apuntan ahora a `0x1004`, reutilizando el guardado de variables locales y la selección de familia existentes. AX/DX proceden de la llamada real a `GetWinFlags` inmediatamente anterior. Se conserva la ruta con CPUID. También se conserva la ruta Intel original y su sufijo opcional 80387.

'''+fe_table+'''
Se modifican **dos instrucciones JE, dos instancias y cuatro bytes de operandos**, con **cero instrucciones añadidas**. Se conservan tamaño, tablas de segmentos NE, reubicaciones y recursos. Sumando el TEST del instalador, el medio FE contiene **tres instancias/puntos de instrucciones originales modificadas y cinco bytes cambiados en los binarios sin comprimir**. No se incluyen metadatos CAB/ISO ni diferencias de compresión.

| Elemento SHA256 | Valor |
| --- | --- |
'''+fe_hash+'''
### Validación y estado de la máquina instalada

Pasaron seis casos originales, ocho parcheados y dos comprobaciones de la rama con CPUID: **16 casos**. Ejecutan el código real de generación del nombre y de lectura/presentación de la página General en Unicorn, con modelos de las API de registro/cadenas/interfaz. Los casos parcheados empiezan sin `Identifier`, cubren fabricantes ausente, AuthenticAMD, GenuineIntel y desconocido, y exigen 80386 para familia 386 y 80486 para familia 486. No se volvió a probar la identificación completa de CPU modernas con CPUID. Véase [98fe-CPU-name-tests.json](98fe-CPU-name-tests.json).

El mismo candidato de dos saltos había superado las pruebas antes de empaquetar la ISO; no necesitó otra revisión de código. Se preparó una limpieza del registro para retirar la etiqueta manual conservando las otras **10.111 claves activas**, asignación y tamaño. El usuario detuvo Computer Use con Escape antes de aplicarlo al disco invitado. **El disco virtual FE todavía no tiene este parche de nombre automático; la ISO nueva sí.** Modificar una ISO no actualiza una instalación existente. Para FE ya instalado, utilizar la sustitución y limpieza offline con copia de seguridad de [prepare.py](../386-cpu-identification-audit/98fe/automatic-family-patch/prepare.py) e [install.py](../386-cpu-identification-audit/98fe/automatic-family-patch/install.py), con la máquina detenida y verificando de nuevo el origen. Esos scripts dependen de los archivos locales conservados; no escribir sobre el disco de una máquina en ejecución.

'''+media_section(fe,'ES'),
 ('Windows-Me-386','EN'):'''## Update — 6 October 2026: real family detection and automatic CPU name

Two additional binary changes repair the CPU family and System Properties naming. Both were applied to the existing Me guest; System Properties was observed displaying **80386 and 32 MB RAM**. The new ISO includes the corresponding source-file changes. It adds neither a fixed registry label nor a fictitious CPUID/vendor result.

### Real AC-bit processor test in the DOS loader

Me's VMM32 DOS loader unconditionally executed `OR word ptr [0xF6],1` at file offset `0x107C`, setting its 486 feature flag even on the 386. It is replaced by `E8 51 BF 90 90`: a near CALL and two NOPs. The call reaches a **46-byte, 17-instruction** routine at file offset `0xCFD0`. The routine clears the old family flag, attempts to set EFLAGS.AC, reads it back, and sets the 486 flag only if the bit is writable. It preserves EAX, the stack and incoming flags. The existing CPUID probe is unchanged. No CMPXCHG, XADD or BSWAP is introduced.

The stub occupies checked zero padding above the initial downward-growing DOS stack. The MZ page count changes from 103 to 104 so that DOS loads the stub: loaded end `0xCE00` → `0xD000`. The file and protected-mode container keep their size and layout. The final near return is RET16, matching the call; an initial isolated development test had caught Keystone's RET32 encoding before installation.

This is **one modified original instruction/instance/site**, three replacement-site instructions and 17 newly added stub instructions. The binary differs in **44 bytes**, including the header field. Forty-five modeled AC/register/flag cases pass for 386 and 486. In the existing guest, one recorded post-AC boot reached the desktop; resident `GetWinFlags` changed from `0x1829` to `0x1825`, with WF_CPU386 set, WF_CPU486 clear and CPUID clear. Captured internal VMM flags also cleared the 486 bit. Evaluation of the actual installed KERNEL32 GetSystemInfo code using these captured flags returned dwProcessorType 386. That evaluation is isolated machine-code execution, not a new API call in the guest.

For the ISO, the same verified loader change was rebuilt against Setup's **464,878-byte base VMM32.VXD**, not the larger combined container from the installed machine. All 45 cases passed again. Bytes at and after `0xD000` remain identical to this setup source. The base container's SHA256 therefore differs from the installed container's hash.

### SYSDM automatic no-CPUID fallback

At NE segment 1 offset `0xF79`, file offset `0x2019`, `0F 84 ED 00` (JE `0x106A`, vendor check) becomes `0F 84 00 01` (JE `0x107D`, existing real-family fallback). GetWinFlags was already saved in the local variables. The fallback tests the 486 flag and selects the existing 80486 or 80386 string. This bypasses vendor-dependent naming only when CPUID is absent.

This is **one JE instruction, one instance/site and two operand bytes**, with zero added instructions. NE headers, relocations, resources and file size remain unchanged. SYSDM generates the normal registry `Identifier` itself; Windows still uses that generated cache for the General page. No installer writes a fixed 80386 value.

Fourteen actual CPU-name/General-page code cases plus two CPUID-present branch checks passed: **16 cases**. The patched no-CPUID cases cover missing vendor, AuthenticAMD, GenuineIntel and CyrixInstead, with both 386 and 486 flags. Full modern CPUID naming was not retested. See [Me-CPU-name-tests.json](Me-CPU-name-tests.json), [Me-media-AC-tests.json](Me-media-AC-tests.json) and the earlier [boot-verification.json](../386-cpu-identification-audit/me/ac-detection-patch/boot-verification.json).

| SHA256 item | Value |
| --- | --- |
'''+me_hash+'''
### Updated counts and remaining scope

Together the new changes modify **two original instruction instances at two sites**, add 17 stub instructions, and change **46 bytes in two uncompressed binaries**. Including this ISO's one-byte installer gate gives **47 binary bytes and three original instruction instances**. These figures exclude CAB/ISO metadata and compression changes.

Across the complete historical installed-system patch set, the entry-site count including the installer rises from 74 to **76**, actually changed original instruction encodings from 156 to **158**, and original instruction positions intersecting entry write ranges from 158 to **160**. Runtime binary stages rise from fourteen to **sixteen**. The 72 incompatible opcode targets remain **41 CMPXCHG + 16 XADD + 15 BSWAP**; these naming/detection fixes do not add incompatible-opcode replacements. New suite sizes are **45 + 16 = 61**; combined with the recorded historical 74,280 this is **74,341 cases**, plus eight installer cases. These are distinct recorded suite sizes, not cumulative reruns or boot counts.

**This ISO contains the installer gate, the base VMM32 AC test and the SYSDM name fix. It does not integrate the fourteen earlier runtime component repair stages or the COM/Java recovery changes.** Those stages remain necessary for the demonstrated installed 386 environment. A newly installed Me system still requires the separately documented runtime repairs; this ISO alone is not a verified complete 386 installation solution. Existing installed VMs are not changed by editing media.

MSINFO32 remains unresolved: MSINFO and HelpCtr processes started and the HCP association launch succeeded, but no information window was observed. Static absence of incompatible opcodes in the two EXEs does not prove all dependencies are compatible. The exception watch did not capture a new invalid-opcode fault for that attempt; this does not establish that no such fault is possible. The CPU-name improvement must not be described as an MSINFO32 fix.

'''+media_section(me,'EN'),
 ('Windows-Me-386','ES'):'''## Actualización — 6 de octubre de 2026: detección real de familia y nombre automático

Dos cambios binarios adicionales corrigen la familia y el nombre en Propiedades del sistema. Ambos se aplicaron al invitado Me existente; se observó Propiedades mostrando **80386 y 32 MB de RAM**. La nueva ISO incluye los cambios correspondientes en sus archivos de origen. No añade una etiqueta fija al registro ni inventa CPUID o fabricante.

### Prueba real del bit AC en el cargador DOS

El cargador DOS de VMM32 ejecutaba incondicionalmente `OR word ptr [0xF6],1` en el offset de archivo `0x107C`, marcando el indicador 486 incluso en el 386. Se sustituye por `E8 51 BF 90 90`: CALL cercano y dos NOP. La llamada alcanza una rutina de **46 bytes y 17 instrucciones** en el offset `0xCFD0`. Borra el indicador de familia anterior, intenta activar EFLAGS.AC, vuelve a leerlo y solo marca 486 si el bit admite escritura. Conserva EAX, la pila y las banderas de entrada. La prueba CPUID existente no cambia. No introduce CMPXCHG, XADD ni BSWAP.

La rutina utiliza relleno cero verificado, por encima de la pila inicial DOS que crece hacia abajo. El número de páginas MZ pasa de 103 a 104 para que DOS cargue la rutina: final cargado `0xCE00` → `0xD000`. El archivo y el contenedor protegido conservan tamaño y distribución. El retorno final es RET16, correspondiente al CALL; una prueba aislada inicial detectó el RET32 emitido por Keystone antes de instalar nada.

Es **una instrucción/instancia/punto original modificado**, tres instrucciones de sustitución en la entrada y 17 nuevas en la rutina añadida. Cambian **44 bytes**, incluido el campo de cabecera. Pasan 45 casos modelados de AC/registros/banderas para 386 y 486. En el invitado existente, un arranque posterior a AC registrado alcanzó el escritorio; `GetWinFlags` residente pasó de `0x1829` a `0x1825`, con WF_CPU386 activo, WF_CPU486 desactivado y CPUID desactivado. Los indicadores internos VMM capturados también tenían el bit 486 desactivado. La evaluación del código KERNEL32 GetSystemInfo instalado, usando esas banderas capturadas, devolvió dwProcessorType 386. Fue ejecución aislada de código máquina, no una llamada nueva a la API dentro del invitado.

Para la ISO se reconstruyó el mismo cambio validado sobre el **VMM32.VXD base de Setup de 464.878 bytes**, no sobre el contenedor combinado más grande de la instalación. Volvieron a pasar los 45 casos. Los bytes desde `0xD000` permanecen idénticos al origen de Setup. Por eso el SHA256 del contenedor base difiere del contenedor instalado.

### Ruta automática de SYSDM sin CPUID

En el offset `0xF79` del segmento NE 1, offset de archivo `0x2019`, `0F 84 ED 00` (JE `0x106A`, comprobar fabricante) pasa a `0F 84 00 01` (JE `0x107D`, ruta existente de familia real). GetWinFlags ya estaba guardado en las variables locales. La ruta comprueba el indicador 486 y elige la cadena 80486 u 80386 existente. Solo evita la identificación dependiente del fabricante cuando no hay CPUID.

Es **una instrucción JE, una instancia/punto y dos bytes de operandos**, con cero instrucciones añadidas. Se conservan cabeceras NE, reubicaciones, recursos y tamaño. SYSDM genera por sí mismo el `Identifier` normal del registro; Windows sigue utilizando ese caché generado para la página General. Ningún instalador escribe un valor fijo 80386.

Pasaron catorce casos del código real de nombre/página General y dos comprobaciones de la rama con CPUID: **16 casos**. Los casos parcheados sin CPUID cubren fabricante ausente, AuthenticAMD, GenuineIntel y CyrixInstead, con banderas tanto 386 como 486. No se repitió la identificación completa de CPU modernas con CPUID. Véanse [Me-CPU-name-tests.json](Me-CPU-name-tests.json), [Me-media-AC-tests.json](Me-media-AC-tests.json) y la [boot-verification.json](../386-cpu-identification-audit/me/ac-detection-patch/boot-verification.json) anterior.

| Elemento SHA256 | Valor |
| --- | --- |
'''+me_hash+'''
### Recuentos actualizados y alcance pendiente

Ambos cambios modifican **dos instancias de instrucciones originales en dos puntos**, añaden 17 instrucciones de rutina y cambian **46 bytes en dos binarios sin comprimir**. Sumando el byte inicial del instalador de esta ISO son **47 bytes binarios y tres instancias de instrucciones originales**. Se excluyen metadatos CAB/ISO y diferencias de compresión.

En el conjunto histórico completo del sistema instalado, los puntos contando el instalador pasan de 74 a **76**, las codificaciones originales realmente modificadas de 156 a **158**, y las posiciones originales que intersectan las escrituras de entrada de 158 a **160**. Las etapas binarias de ejecución pasan de catorce a **dieciséis**. Los 72 objetivos incompatibles siguen siendo **41 CMPXCHG + 16 XADD + 15 BSWAP**; estas correcciones no añaden sustituciones de opcodes incompatibles. Las nuevas suites suman **45 + 16 = 61**; con los 74.280 casos históricos registrados son **74.341 casos**, más ocho del instalador. Son tamaños registrados de suites distintas, no suma de repeticiones ni número de arranques.

**Esta ISO contiene el control del instalador, la prueba AC del VMM32 base y el nombre SYSDM. No integra las catorce etapas anteriores de reparación de componentes de ejecución ni la recuperación COM/Java.** Esas etapas siguen siendo necesarias para el entorno instalado demostrado en 386. Una instalación nueva de Me todavía requiere las reparaciones de ejecución documentadas aparte; esta ISO sola no es una solución completa de instalación 386 verificada. Editar el medio no modifica máquinas ya instaladas.

MSINFO32 sigue sin resolverse: se iniciaron procesos MSINFO y HelpCtr y funcionó el lanzamiento mediante la asociación HCP, pero no se observó ventana informativa. La ausencia estática de opcodes incompatibles en ambos EXE no demuestra compatibilidad de todas sus dependencias. La captura de excepciones no registró un nuevo fallo de opcode inválido en ese intento; no demuestra que sea imposible. La mejora del nombre de CPU no debe describirse como arreglo de MSINFO32.

'''+media_section(me,'ES')}
 for (base,lang),section in sections.items():
  p=directory/(base+'-'+lang+'.md');text=p.read_text(encoding='utf-8')
  # The generator starts with the historical report, then applies this update.
  marker='\n## Update — 6 October 2026:' if lang=='EN' else '\n## Actualización — 6 de octubre de 2026:'
  text=text.split(marker)[0]
  if lang=='EN':
   text=text.replace('The documentation records the work through 5 October 2026. Product keys are omitted.','The historical sections below record work through 5 October 2026; the 6 October update adds automatic CPU naming and revised ISO copies. Product keys are omitted.')
   text=text.replace('The record covers work through 5 October 2026.','The historical record below covers work through 5 October 2026; the 6 October update documents real CPU detection, automatic naming and revised ISO copies.')
   text=text.replace('## What the instruction counts mean','## Historical instruction counts through 5 October 2026')
   text=text.replace('## Final installed file hashes','## Historical installed file hashes through 5 October 2026')
   text=text.replace('SYSDM.CPL and the CPU label were not patched.','At that historical checkpoint SYSDM.CPL and the CPU label had not been patched. The 6 October update below supersedes that naming status.')
  else:
   text=text.replace('El informe comprende el trabajo hasta el 5 de octubre de 2026.','Las secciones históricas comprenden el trabajo hasta el 5 de octubre de 2026; la actualización del 6 de octubre añade nombre automático e ISO revisadas.')
   text=text.replace('El registro comprende el trabajo hasta el 5 de octubre de 2026.','El registro histórico comprende el trabajo hasta el 5 de octubre de 2026; la actualización del 6 de octubre añade detección real, nombre automático e ISO revisadas.')
   text=text.replace('## Significado de los recuentos de instrucciones','## Recuentos históricos de instrucciones hasta el 5 de octubre de 2026')
   text=text.replace('La documentación recoge el trabajo hasta el 5 de octubre de 2026.','Las secciones históricas recogen el trabajo hasta el 5 de octubre de 2026; la actualización del 6 de octubre añade la detección y las ISO revisadas.')
   text=text.replace('## Qué significan los recuentos de instrucciones','## Recuentos históricos de instrucciones hasta el 5 de octubre de 2026')
   text=text.replace('## Hashes finales de archivos instalados','## Hashes históricos de archivos instalados hasta el 5 de octubre de 2026')
   text=text.replace('No se parchearon SYSDM.CPL ni la etiqueta del procesador.','En aquel punto histórico no se habían parcheado SYSDM.CPL ni la etiqueta del procesador. La actualización del 6 de octubre sustituye ese estado de identificación.')
  p.write_text(text.rstrip()+'\n\n'+section.strip()+'\n',encoding='utf-8')
 # Keep the smaller reports from the CPU investigation current as well.
 for base,lang in [('98fe/automatic-family-patch','EN'),('98fe/automatic-family-patch','ES'),('me/post-ac-diagnostics','EN'),('me/post-ac-diagnostics','ES')]:
  report_base='Windows-98-386' if base.startswith('98fe') else 'Windows-Me-386'
  (AUDIT/base/('Implementation-'+lang+'.txt')).write_text(sections[report_base,lang],encoding='utf-8')
 for lang in ('EN','ES'):
  p=AUDIT/('CPU-identification-'+lang+'.txt');text=p.read_text(encoding='utf-8');marker='\nUPDATE 2026-10-06: AUTOMATIC CPU IDENTIFICATION' if lang=='EN' else '\nACTUALIZACION 2026-10-06: IDENTIFICACION AUTOMATICA'
  text=text.split(marker)[0]
  message='''
UPDATE 2026-10-06: AUTOMATIC CPU IDENTIFICATION
The trace above is historical. Me now has the real AC-bit family test and
SYSDM no-CPUID name fallback installed; System Properties displayed 80386.
FE's two-branch automatic-name patch is validated and integrated into its
new ISO, but has not been applied to the existing FE virtual disk.
Both revised ISO copies preserve the installer gate. The new Me ISO does
not integrate the historical fourteen runtime repair stages. MSINFO32 is
not fixed. No fresh full installation using either revised ISO was tested.
See ../386-windows-patch-documentation/Windows-98-386-EN.md and
../386-windows-patch-documentation/Windows-Me-386-EN.md for exact offsets,
hashes, instruction counts, case counts, packaging and current limitations.
''' if lang=='EN' else '''
ACTUALIZACION 2026-10-06: IDENTIFICACION AUTOMATICA
El rastreo anterior es historico. Me ya tiene instaladas la comprobacion
real del bit AC y la ruta SYSDM sin CPUID; Propiedades mostro 80386.
El parche automatico de dos saltos de FE esta validado e incorporado a su
ISO nueva, pero no se ha aplicado al disco virtual FE existente.
Ambas ISO conservan el control del instalador. La nueva ISO Me no integra
las catorce etapas historicas de reparacion de componentes. MSINFO32 no
esta resuelto. No se probo una instalacion completa nueva con estas ISO.
Ver ../386-windows-patch-documentation/Windows-98-386-ES.md y
../386-windows-patch-documentation/Windows-Me-386-ES.md para offsets,
hashes, recuentos, pruebas, empaquetado y limites actuales.
'''
  p.write_text(text.rstrip()+'\n'+message,encoding='utf-8')
 p=directory/'README.md';text=p.read_text(encoding='utf-8')
 text=text.replace('## Recuentos comprobados Verified counts','## Recuentos históricos / Historical counts — 2026-10-05')
 text=text.split('\n## Actualización / Update — 2026-10-06')[0]
 text+='''
## Actualización / Update — 2026-10-06

Los cuatro informes incluyen la mejora de detección automática y las ISO nuevas. / All four reports include automatic processor detection and the new ISO copies.

- FE: dos JE adicionales, 4 bytes; 3 instrucciones/puntos contando el instalador, 5 bytes binarios. 16 pruebas de nombre. La ISO nueva incluye SYSDM automático; el disco FE existente sigue pendiente de aplicación.
- Me: comprobación AC real y JE de SYSDM, 2 instrucciones originales/puntos adicionales y 17 instrucciones nuevas; 44 + 2 bytes y 61 pruebas. En el conjunto completo instalado: 76 puntos, 158 codificaciones originales modificadas y 160 posiciones; los 72 opcodes incompatibles no cambian.
- ISO Me: installer gate + base VMM32 AC + automatic SYSDM. The fourteen historical runtime repair stages remain separate. No new full installation of either ISO has been tested.
- 570 unchanged CAB members compared byte-for-byte; three modified members reproduced exactly. Both original ISO copies are preserved.
- [detection-improvement-inventory.json](detection-improvement-inventory.json), [iso-build.json](iso-build.json), [cabinet-verification.json](cabinet-verification.json), [detection-source-evidence-sha256.json](detection-source-evidence-sha256.json).

ISO de 98 FE / FE ISO: `Windows 98 FE - 386 automatic CPU detection.iso`.
ISO de Me / Me ISO: `Windows Me - 386 automatic CPU detection.iso`.
'''
 p.write_text(text,encoding='utf-8')
 cleanup_path=AUDIT/'old-media-cleanup-result.json'
 if cleanup_path.exists():
  cleanup=json.loads(cleanup_path.read_text(encoding='utf-8-sig'))
  if cleanup['AllPlannedDeletionsCompleted']:
   (directory/'media-cleanup.json').write_text(json.dumps(cleanup,indent=2),encoding='utf-8')
   for base in ('Windows-98-386','Windows-Me-386'):
    for lang in ('EN','ES'):
     p=directory/(base+'-'+lang+'.md');text=p.read_text(encoding='utf-8')
     note='''
## Media retention update — 6 October 2026

At the user's request, four older ISO copies and 26 older HDD images were deleted to reclaim space. Two ISO copies remain: the new automatic CPU-detection ISO for each OS. Two HDD images remain per OS: the current VM disk and the most recent backup. Boot floppies, binary patch artifacts, scripts, traces and documentation were retained.

Earlier statements that original media and disk backups were preserved describe their state when those experiments were performed. Those older complete images are no longer available locally. Rebuilding from the earlier ISO sources now requires restoring media with the recorded hashes. The historical verification results remain unchanged. See [media-cleanup.json](media-cleanup.json) for the exact retained/deleted paths and sizes.
''' if lang=='EN' else '''
## Actualización de conservación de medios — 6 de octubre de 2026

A petición del usuario se borraron cuatro ISO anteriores y 26 imágenes antiguas de disco duro para liberar espacio. Quedan dos ISO: la nueva de detección automática de CPU de cada sistema. Quedan dos discos duros por sistema: el disco actual de la máquina y su copia de seguridad más reciente. Se conservaron disquetes de arranque, binarios parcheados, scripts, trazas y documentación.

Las afirmaciones anteriores sobre conservación de medios originales y copias de disco describen el estado al realizar aquellos experimentos. Esas imágenes completas antiguas ya no están disponibles localmente. Para reconstruir desde las ISO anteriores hay que restaurar medios con los hashes registrados. Los resultados históricos de verificación no cambian. Véase [media-cleanup.json](media-cleanup.json) para rutas y tamaños exactos conservados/borrados.
'''
     p.write_text(text.rstrip()+'\n'+note,encoding='utf-8')
   p=directory/'README.md';text=p.read_text(encoding='utf-8')
   text+='''
## Limpieza de medios / Media cleanup — 2026-10-06

Se borraron 4 ISO antiguas y 26 discos duros antiguos por petición del usuario; quedan las 2 ISO nuevas y 2 discos por sistema. / At the user's request, 4 old ISOs and 26 old HDD images were removed; the 2 new ISOs and 2 disks per OS remain. Historical preservation claims do not mean the deleted whole-image backups are still available.

[media-cleanup.json](media-cleanup.json) registra todos los archivos conservados y borrados / records every retained and deleted file.
'''
   p.write_text(text,encoding='utf-8')
 print('Updated four reports, index, detection inventory and self-contained JSON evidence.')
 if (MEDIA/'microsoft-validation/copy-compatibility-audit.json').exists():
  import add_copy_audit
  add_copy_audit.main(directory)

if __name__=='__main__':main()
