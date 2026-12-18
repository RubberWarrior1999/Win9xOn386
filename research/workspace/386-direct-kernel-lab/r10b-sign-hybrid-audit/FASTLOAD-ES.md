Actualización: véase [la auditoría final de recetas](SUPEROPT-ES.md) para la comparación corregida, los conteos de ejecución y los límites actuales de integración. La auditoría NE con procedencia corregida está en [este informe](NE-fastload-project-audit-classified.json).

El texto siguiente conserva etapas históricas de la investigación; las notas de pruebas pendientes de esas etapas no sustituyen el estado final enlazado. La igualdad posterior a fixups se refiere a la longitud común original de los segmentos comparados, no a todos los auxiliares añadidos.

# Reconstrucción fastload de binarios NE

El fallo de lectura801EAFF0h procede de metadatos fastload antiguos después de ampliar DIBENG. El constructor privado reconstruye el área sin alterar el manejador de páginas ni fabricar PTE. El posterior #GP0417:0935 tiene otra causa: bytes de plantillas alterados por R3. Véase [plantillas](TEMPLATES-ES.md).

| On-disk NE field | Contract |
|---|---|
|32h WORD|Logical sector alignment shift; zero uses9. Unit=1<<effectiveShift.|
|37h BYTE bit08h|Windows fastload enabled.|
|38h WORD|Fastload start, in logical sectors, not raw bytes.|
|3Ah WORD|Fastload length, in logical sectors, not raw bytes.|

Estos campos se interpretan exclusivamente en el encabezado de disco Windows NE compatible. Los campos de un encabezado NE ya cargado son reutilizados por el loader; no se comparan como si conservaran la disposición del archivo. Tampoco se reinterpretan campos antiguos o de OS/2 sin su contrato correspondiente.

## Prueba causal en FE

Original area[620h,20FA0h), length20980h; stale R3 segment5 at31830h, sizeE51Ch. Windows cache base801B9DE0h, end801DA760h. Computed source=base+(31830h−620h)=801EAFF0h:10890h beyond the cache end. CS013F:14F9 executes `F3 66 A5`, operand32/address16 REP MOVSD, DS:SI with SI0. The first DWORD atFF0h does not cross the next4KB boundary.

CR3=006B7000h; PDE physical006B7800h=0101D267h; PTE physical0101D7A8h=0006A000h; #PF error4. P=0 makes the PTE contents software state, not a valid frame address. The Windows handler distinguishes this source read from the earlier recoverable destination write. Full page-history evidence: [memory differential](MEMORY-ES.md).

## Reconstrucción y controles

Se clona el área original completa, incluido el relleno desconocido; se añaden los cuerpos preload desplazados con todas sus tablas de fixups. Se actualizan posiciones físicas y campos fastload, con límites de WORD, EOF y alineación comprobados. Se conservan copias antiguas, recursos y offsets de nombres; no se supone que el relleno esté libre. Segmento sin sector físico significa BSS, no una lectura de64KB desde el archivo. Tamaño o asignación codificados como cero requieren sus reglas de64KB.

FE reconstructed start3FDD0h, length2EF20h (192288 bytes), segment5 file60750h; cache grows58784 bytes. This conservative reconstruction preserves unknown contents; it is not a size/performance optimization. Conventional control clears37h bit08h and both38h/3Ah words.

Se compararon DIBENG original/fastload original, ampliado/fastload reconstruido y ampliado/carga convencional con la misma configuración Cirrus/Cx486DLC32MB. En original y reconstruido, el área cacheada completa coincide byte por byte con el archivo; los11 segmentos preload respaldados por archivo (1–8,18,19,21), incluidos fixups, se copian dentro de límites y con bytes exactos. El control convencional no utiliza fastload. Original termina8/8 fases; ambos ampliados alcanzan el #GP de las plantillas. Después de restaurarlas, el módulo reconstruido completa8/8 en DLC y Am386.

Loaded post-fixup comparison:11 common preload payloads identical between original and template-repaired DLC;164 internal fixup sites resolve exactly and33 external fields match. Am386/DLC differences at six external sites are KERNEL.#178 __WINFLAGS values, not broken selectors. Segment5 E51Ch/minE51Ch has effective limitE51Fh; object19 size/min3138h has limit313Fh, with valid data and executable aliases. No descriptor limit widening was used.

## Auditoría automática y reproducción

[`source/ne_fastload.py`](source/ne_fastload.py) contains the shared parser, audit and finalize modes.19 regression tests cover field units, bounds, omitted fixups,64KB/BSS cases, conventional loading and conservative reconstruction. The private constructor builds six NE variants across FE/SE/Me; the historical constructor is unchanged. [Regression results](fastload-regressions.json), [full cache/copy comparison](gangload-comparison.json), [cross-project inventory](NE-fastload-project-audit.json). Cross-project results distinguish hash-linked modified binaries from unpaired variants; lack of a manifest is not evidence a file was modified. Inventory exclusions and errors remain explicit. No other OS binaries are rewritten.

Use the template-safe constructor only after generating source-bound read certificates, as described in [template report](TEMPLATES-ES.md). Fastload coherence alone does not authorize a code transformation or establish runtime compatibility. ISO integration remains withheld while the extended matrix comparison is unresolved.

Field interpretation reference: [Wine NE field correction](https://list.winehq.org/hyperkitty/list/wine-gitlab%40list.winehq.org/message/FS6OAW42EHRPNINC37CK7HSJQ2HTZJSB/). [Intel80386 paging](https://www.scs.stanford.edu/05au-cs240c/lab/i386/s05_02.htm). Runtime addresses, bounds and copied-byte results above are project measurements.
