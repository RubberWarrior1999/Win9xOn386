# Reproduction / Reproducción

R10 is research evidence, not an ISO revision. R10 contiene evidencias de investigación; no es una revisión de ISO.

## Fresh output / Directorio nuevo

Use a new, absent directory inside Downloads and outside the original R10 folder. The helper verifies prior hashes and never overwrites an existing run. It copies its Python sources and preserved Z3 5.4.1 package. Existing R6/R8/R9 sources, stock binaries, Python 3.14, Capstone/Unicorn/Keystone tool directories and retained FE/Me source disks remain prerequisites. Full mode reuses the captured private emulator executable; it does not rebuild another project's emulator.

Utiliza una carpeta nueva, inexistente, dentro de Descargas y fuera de R10. El programa verifica los hashes previos y conserva las ejecuciones existentes. Copia sus fuentes y Z3 permanente. Requiere las fuentes R6/R8/R9, binarios originales, Python 3.14, las bibliotecas Capstone/Unicorn/Keystone y los discos fuente FE/Me. El modo completo reutiliza el emulador privado capturado y no recompila otro proyecto.

```powershell
$reproduceR10 = 'C:\Users\user\Downloads\386-direct-kernel-lab\r10-performance-integration\source\reproduce.py'
python $reproduceR10 --mode proof --dry-run --output 'C:\Users\user\Downloads\win9x-r10-proof-new'
python $reproduceR10 --mode proof --output 'C:\Users\user\Downloads\win9x-r10-proof-new'
```

Proof mode independently repeats nine full-state UNSAT comparisons and 2,304 paired USE16 machine executions. It does not launch Windows or claim a Windows speedup. It has been verified in fresh output directories, including the permanent solver package.

El modo proof repite nueve comparaciones UNSAT del estado completo y 2.304 ejecuciones USE16 emparejadas. No inicia Windows ni afirma una aceleración del sistema. Se verificó en carpetas nuevas, incluyendo Z3 permanente.

```powershell
python $reproduceR10 --mode full --output 'C:\Users\user\Downloads\win9x-r10-full-new'
```

Full mode runs the five CPU cost profiles, exact-size/block alternatives, operand tests, real #PF fixture, and the five completed Windows scenarios per OS (r3–r7). It then generates the resource model, JSON tables, six CSVs and bilingual reports. Every emulator launch is hidden; two independent cases run at most concurrently. Ten private HDDs require about 5.3 GB at peak, plus emulator dependencies and evidence. Superseded private HDD copies are removed only after successful completion; the latest r7 copy per OS remains. Original source disks and ISOs are never modified. Individual stages were run and verified in the original R10; the new all-stages orchestration has not been rerun end to end. Proof mode has been rerun independently.

El modo full ejecuta los cinco perfiles de costes, las variantes del bloque, pruebas de operandos, el ensayo #PF real y cinco escenarios de Windows por sistema (r3–r7). Genera el modelo de recursos, JSON, seis CSV e informes bilingües. Todas las ventanas quedan ocultas; se ejecutan como máximo dos casos independientes. Los diez HDD privados ocupan unos 5,3 GB en el momento máximo, más dependencias y evidencias. Solo se retiran las copias intermedias después de completar la ejecución; queda la última r7 por sistema. No se modifican los originales ni las ISO. Se verificaron todas las etapas por separado en R10; el orquestador completo nuevo aún no se ha repetido de principio a fin. Sí se repitió proof independientemente.

SE runtime profiling requires a new installed SE disk. Identical byte sequences can share CPU measurements; Windows entry frequencies cannot be borrowed from FE or Me.

El perfil de Windows SE requiere un disco instalado nuevo. Las secuencias idénticas pueden compartir mediciones de CPU, pero no frecuencias de FE o Me.

## Evidence / Evidencias

- `source/prepare_priority.py`: exact 22-record selection, full-register/flag Z3 queries and independent machine comparisons.
- `source/priority_timing.py`: actual protected CS.D=0, identical 32-bit far-call harness, exact original operand/address sizes.
- `source/measure_exact2194.py`, `measure_block2194.py`: rejected C7 form and both full-block paths.
- `source/block2194_fault_rom_final.py`: actual emulated IDT #PF, saved frame, PTE repair and IRETD. Instruction-fetch EIP/CR2 move with code layout; CS is compared as its architectural 16-bit selector. Upper padding in its 32-bit stack slot is unspecified and can differ. This does not certify the Windows handler or Ring3 COW paths.
- `source/windows_profile_r7.py`: three original sites plus the DIBENG OR-path counter. Module identity uses live non-fixup code fingerprints, not a guessed selector.
- `source/windows_profile_r5.py`, `r6.py`: controlled two-boot DPI traces, independently repeated using registry/file markers. These only change disposable guest copies.
- `source/helper_queue.py`: six exact-fit CMPXCHG proposals and four over-budget rejections. These are not approved Windows patches.
- `source/resource_allocator.py`: binary decision/placement model and exhaustive fixture cross-checks.
- `catalogue/*.csv`: typed Artifact Tool export and complete value round-trip verification. Empty frequencies mean unknown.
- `tools/prover-manifest.json`: permanent solver copy and license metadata, independent of Temp cleanup.

The `measurements.csv` cycle deltas are model measurements with common harness overhead canceled; full baseline totals still include the harness. They are not measurements on physical AMD/Intel processors. The R9 estimates are not substituted for the new USE16 results. The ordinary Windows profiles use the compatibility DIBENG already present in R6e, not the new arithmetic candidates. No patched-vs-original Windows throughput claim is available.

Los deltas de `measurements.csv` son mediciones del modelo con la misma sobrecarga de prueba; los totales originales incluyen esa sobrecarga. No proceden de procesadores AMD/Intel físicos. Las estimaciones R9 no sustituyen las nuevas medidas USE16. Los perfiles de Windows utilizan la DIBENG de compatibilidad ya incluida en R6e; no los candidatos aritméticos nuevos. No hay una comparación de rendimiento de Windows parcheado frente al original.

## Previous ISO regeneration / Regeneración de ISO previas

The existing recovery store reconstructs 31 recorded ISO revisions byte for byte without the discarded old ISOs. It does not reconstruct installed HDD states byte for byte. Keep the recovery payload store and manifests; the small documentation ZIP alone does not contain OS payloads.

El almacén existente reconstruye exactamente 31 revisiones de ISO sin necesitar las ISO antiguas eliminadas. No reconstruye estados instalados de HDD byte por byte. Conserva el almacén y sus manifiestos: el ZIP pequeño de documentación no contiene los datos del sistema operativo.

```powershell
$recoverR10 = 'C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\recover_iso.py'
python $recoverR10 list --system 98fe
python $recoverR10 list --system 98se
python $recoverR10 list --system me
# Choose the exact release ID from list. Always use a NEW output filename.
# Elige el identificador exacto de list y un nombre de salida NUEVO.
python $recoverR10 restore --release windows-98-fe-386-isa-r6e-experimental --output 'C:\Users\user\Downloads\98fe-R6e-recovered-new.iso'
python $recoverR10 verify --system 98fe
```

Follow the same procedure for SE and Me using their listed IDs. Verify SHA-256, CAB chain extraction and relevant install/boot/component behavior before replacing any active ISO. R10's research candidates must not be silently installed into a regenerated R6e image.

Aplica el mismo procedimiento a SE y Me con sus identificadores. Verifica SHA-256, extracción de cadenas CAB y las pruebas pertinentes antes de sustituir una ISO activa. Los candidatos R10 no deben instalarse silenciosamente sobre una imagen R6e regenerada.
