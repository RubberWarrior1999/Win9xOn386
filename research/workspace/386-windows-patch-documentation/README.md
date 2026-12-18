# Windows 98 and Windows Me 386 patch documentation

Documentación del trabajo hasta el 5 de octubre de 2026, primero Windows 98 y después Windows Me. Los documentos incluyen modificaciones binarias, preparación, recuperación, reparación de registros, pruebas, límites e intentos documentados. Se conservan separados los resultados de Windows 98 FE, la prueba preliminar SE y Windows Me.

Documentation of work through 5 October 2026, ordered Windows 98 first and Windows Me second. The reports include binary changes, preparation, recovery, registration repair, validation, limitations and recorded attempts. Windows 98 FE results, the preliminary SE test and Windows Me are kept distinct.

| Sistema / System | Español | English |
| --- | --- | --- |
| Windows 98 FE y experimento SE | [Informe en español](Windows-98-386-ES.md) | [English report](Windows-98-386-EN.md) |
| Windows 98 SE — parche actual / current patch | [Informe en español](Windows-98-SE-386-ES.md) | [English report](Windows-98-SE-386-EN.md) |
| Windows Me | [Informe en español](Windows-Me-386-ES.md) | [English report](Windows-Me-386-EN.md) |

## Recuentos históricos / Historical counts — 2026-10-05

- Windows 98 FE: 1 byte, 1 TEST, 1 punto; 8 pruebas. SE preliminar: 1 byte, JNE → JMP, 1 punto; 4 pruebas. Son experimentos distintos.
- Windows Me: 72 instancias incompatibles, 41 CMPXCHG + 16 XADD + 15 BSWAP; incluye una instancia preventiva de MSJAVA. 73 puntos del sistema y 1 del instalador. Cambian bytes de 156 instrucciones originales contando el instalador; las regiones escritas abarcan 158 posiciones porque dos MOV conservan sus bytes. Excluye código nuevo, REGFIX, MBR y datos.
- Me: 2 instalaciones desde cero, 14 etapas binarias del sistema y 1 del instalador; 15 conjuntos de trazas conservados y 5 hashes distintos de REGFIX. No representan el total exacto de reinicios manuales.
- 74,280 recorded runtime semantic/API cases plus 8 Me installer cases. These are recorded suite sizes, not cumulative reruns or boot attempts.

## Archivos de auditoría Audit files

- [instruction-inventory.json](instruction-inventory.json): definitions, totals, stage counts and original decoded instructions.
- [instruction-sites.csv](instruction-sites.csv): 73 runtime entry regions with offsets, original bytes, assembly, script and provenance.
- [attempt-ledger.json](attempt-ledger.json): distinct attempt measures and retained trace/helper identities.
- [source-evidence-sha256.json](source-evidence-sha256.json): hashes of source scripts, manifests and original bytes used in the audit.
- [audit_counts.py](audit_counts.py): read-only evidence audit; does not touch VM disks or launch emulators.
- [build_documents.py](build_documents.py): regenerates these documents from the audited inventory and bilingual text.

Los informes no incluyen claves de producto ni copias de medios de Windows. Los enlaces a evidencias conservadas dependen de las carpetas originales de auditoría. El ZIP de documentación contiene los documentos y el inventario, no las imágenes de disco ni las DLL de Microsoft.

The reports contain no product keys or Windows media. Links to original evidence depend on the original audit directories. The documentation ZIP includes the reports and inventory, not disk images or Microsoft DLLs.

## Actualización / Update — 2026-10-06

Los cuatro informes incluyen la mejora de detección automática y las ISO nuevas. / All four reports include automatic processor detection and the new ISO copies.

- FE: dos JE adicionales, 4 bytes; 3 instrucciones/puntos contando el instalador, 5 bytes binarios. 16 pruebas de nombre. La ISO nueva incluye SYSDM automático; el disco FE existente sigue pendiente de aplicación.
- Me: comprobación AC real y JE de SYSDM, 2 instrucciones originales/puntos adicionales y 17 instrucciones nuevas; 44 + 2 bytes y 61 pruebas. En el conjunto completo instalado: 76 puntos, 158 codificaciones originales modificadas y 160 posiciones; los 72 opcodes incompatibles no cambian.
- ISO Me: installer gate + base VMM32 AC + automatic SYSDM. The fourteen historical runtime repair stages remain separate. No new full installation of either ISO has been tested.
- 570 unchanged CAB members compared byte-for-byte; three modified members reproduced exactly. Both original ISO copies are preserved.
- [detection-improvement-inventory.json](detection-improvement-inventory.json), [iso-build.json](iso-build.json), [cabinet-verification.json](cabinet-verification.json), [detection-source-evidence-sha256.json](detection-source-evidence-sha256.json).

ISO de 98 FE / FE ISO: `Windows 98 FE - 386 automatic CPU detection.iso`.
ISO de Me / Me ISO: `Windows Me - 386 automatic CPU detection.iso`.

## Limpieza de medios / Media cleanup — 2026-10-06

Se borraron 4 ISO antiguas y 26 discos duros antiguos por petición del usuario; quedan las 2 ISO nuevas y 2 discos por sistema. / At the user's request, 4 old ISOs and 26 old HDD images were removed; the 2 new ISOs and 2 disks per OS remain. Historical preservation claims do not mean the deleted whole-image backups are still available.

[media-cleanup.json](media-cleanup.json) registra todos los archivos conservados y borrados / records every retained and deleted file.

## Auditoría de copia / Copy audit — 2026-10-06

FE/Me: 12 pruebas FDI y seis extracciones con EXTRACT.EXE original en un 386, todas correctas. 570 miembros sin cambios comparados; ISO actuales conservadas. Falta la instalación completa nueva. / FE/Me: 12 host FDI runs and six original EXTRACT.EXE cases on a 386 passed. 570 unchanged members compared; current ISOs retained. New full installations remain unverified.

[copy-compatibility-audit.json](copy-compatibility-audit.json)

## Windows 98 SE — 2026-10-06

3 instrucciones originales en 3 puntos (1 TEST, 2 JE), 5 bytes, 0 instrucciones nuevas. 50 pruebas aisladas y 2 de MBR. / 3 original instructions at 3 sites (1 TEST, 2 JE), 5 bytes, 0 added instructions; 50 isolated cases and 2 MBR cases.

La primera instalación nueva llegó al 79% y Setup no encontró sysdm.cpl en el CD v1. Se montó el medio v2 sin reiniciar; desapareció el error y la copia llegó al 80%. Una lectura con FAT coherente confirma que este reintento copió el SYSDM.CPL original, por lo que falta aplicar la modificación del nombre de CPU al archivo instalado después de apagar la máquina. Siguen sin verificarse la instalación completa, el arranque desde disco duro y el nombre de CPU en pantalla. El usuario introducirá la clave de SE cuando se solicite. / The first fresh installation reached 79%, then Setup could not find sysdm.cpl on the v1 CD. Media v2 was mounted without restarting; the error cleared and copy reached 80%. A consistent read-only FAT snapshot confirms that this retry copied original SYSDM.CPL, so the CPU-name modification must still be applied to the installed file after shutdown. Full installation, HDD boot and live CPU label remain unverified. The user will enter the SE key manually when requested.

## Identidad en Setup / Setup identity — 2026-10-06

Los nombres de prueba estaban en los disquetes externos, no en las ISO. Tres imágenes de inicio nuevas dejan nombre/organización vacíos y muestran la página. / Test names came from external startup floppies, not the ISOs. Three new startup images leave identity fields blank and display the page.

[interactive-boot-media.json](interactive-boot-media.json)

<!-- SE_RUNTIME_INDEX -->

## SE: reparación de componentes / Component repair

Se aplicaron nueve DLL al disco original: 25 instancias incompatibles (24 CMPXCHG y un XADD). Pasaron 1.304 pruebas ABI de MSXML, 8.256 de MSJAVA, 22.528 de otras siete DLL y 46 casos del programa de registro. Hay un registro real de MSXML S_OK en una copia de diagnóstico; la recuperación conjunta y la finalización de Setup original siguen pendientes. La ISO completa v3 ya contiene las correcciones; sigue pendiente terminar la auditoría nativa y probar Setup nuevo completo. / Nine DLLs were applied to the original disk: 25 incompatible instances (24 CMPXCHG and one XADD). Passed 1,304 MSXML ABI cases, 8,256 MSJAVA cases, 22,528 cases for seven other DLLs and 46 registration-helper flow cases. A diagnostic clone has a real MSXML S_OK log; combined recovery and original Setup completion remain pending. The complete v3 ISO now contains the corrections; native auditing and a fresh full Setup remain unfinished.

[Estado / Status](SE-runtime-status.json), [Additional DLL patches](SE-data-runtime-patches.json), [Verified application](SE-data-runtime-applied.json), [MSXML guest S_OK](SE-MSXML-guest-S_OK.json), [Registration helper](SE-registration-helper-build.json).

[ISO completa SE v3 / Complete SE v3 ISO](SE-complete-ISO-v3.json), [CAB extraction through Microsoft FDI](SE-complete-host-FDI.json).
