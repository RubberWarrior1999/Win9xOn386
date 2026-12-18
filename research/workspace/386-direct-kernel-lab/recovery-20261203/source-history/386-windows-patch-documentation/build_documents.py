"""Generate bilingual documentation from the audited inventory and explicit history."""
from pathlib import Path
import json

d=Path(__file__).resolve().parent
j=json.loads((d/'instruction-inventory.json').read_text())
ledger=json.loads((d/'attempt-ledger.json').read_text())
rt=d.parent/'winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch'
evidence=d.parent/'winme-386-audit/reports/install-386-v2/boot-failure'

def save(name,text):
    (d/name).write_text(text.strip()+'\n',encoding='utf-8')

save('Windows-98-386-EN.md',r'''
# Windows 98 patches for an Am386DX

Windows 98 First Edition reached the graphical installer and then the installed desktop on an emulated Am386DX at 40 MHz. The user subsequently confirmed completing its installation. The FE installer patch changes one byte in one `TEST` instruction. No installed FE kernel or driver instruction replacement is recorded in this experiment. A separate earlier Windows 98 Second Edition patch is documented below as a preliminary test, not as the FE patch.

The documentation records the work through 5 October 2026. Product keys are omitted.

## Versions and machine

The completed Windows 98 experiment uses **First Edition RTM**, `en_windows_98_a_101_rtm.iso`, corresponding to Windows 98 4.10.1998. Do not use these offsets for SE or another release.

The machine uses an ASUS ISA-386C, AMD Am386DX at 40 MHz, 32 MB RAM, a configured 387, ISA VGA, serial Microsoft mouse and ISA IDE. The FAT16 disk image is 528,482,304 bytes, or 504 MiB. Dynamic recompilation is disabled. Windows runs on the emulated 386; it is not using the host processor's instruction set.

Initial installer verification used 86Box 5.2 build 8000. The VM was later copied to 86Box 7.0 development build 10294, with the matching ROM tree. The development build source commit is `e18708b7697f4df2c5171d66aef0339c4ef38c41`. The archive and copied emulator files were checked against the downloaded package. The old VM was preserved.

## Why the installer refused the 386

`WIN98/W98SETUP.BIN` checks flags obtained from `GetWinFlags` before parsing command line options. The mask `06h` tests the CPU286 and CPU386 bits. Either bit causes rejection. `/NM` controls a later minimum hardware check and therefore cannot, by itself, bypass this earlier rejection.

The FE late check was identified at file offset `0x4AAB`. Its call is guarded by `DS:0772`; `/NM` clears that flag at file offset `0x32F3`. The CPU detector tests the EFLAGS AC bit. These locations were analysed, but were not patched in the final FE ISO.

## Exact FE modification

| Item | Value |
| --- | --- |
| Internal file | `WIN98/W98SETUP.BIN` |
| Instruction start in that file | `0x2E73` |
| Changed operand byte in that file | `0x2E77` |
| Changed byte in the ISO | `0x7071677` |
| Original mask | `06` |
| New mask | `02` |
| Total changed ISO bytes | **1** |
| Original instructions modified | **1 TEST** |
| Patch sites | **1** |

The original and patched nine byte sequences are:

```asm
; Original
F6 06 E6 57 06 0F 85 14 02
test byte ptr [57E6h], 06h
jne rejection

; Patched
F6 06 E6 57 02 0F 85 14 02
test byte ptr [57E6h], 02h
jne rejection
```

The conditional jump is unchanged. The new mask still rejects a 286 and allows a 386. It does not pretend that the 386 is a 486 or add missing CPU instructions.

| File | Recorded hash |
| --- | --- |
| Original ISO SHA1 | `13028dca2d703066728f8a574cfdf2ca79210c58` |
| Patched ISO SHA256 | `4193b15ddd12bea023e26b69bfa5baa35234184955d9b8968efcd3f5333dd56c` |
| Original W98SETUP.BIN SHA256 | `0e20b1e10686b48638937021815efab16c774d90e56dcb262deeb5c276859066` |

The output is `Windows 98 FE - 386 installer experimental.iso`. The full ISO comparison found exactly one different byte. The original ISO hash was checked again after writing the copy.

## Preparation and installation sequence

1. Extract and inspect the FE setup executable, its resources, relocations and CPU detector. Locate the early family gate and the later optional minimum hardware gate.
2. Run the original and patched early gate in Unicorn in 16 bit mode. Check the expected branch for four flag patterns: 286 `13h`, 386 `15h`, 486 `19h`, and the alternate 486 pattern `29h`.
3. Copy the original ISO, verify the original instruction bytes and file extent, write only the mask byte, and compare the complete ISO pair.
4. Prepare an independent FAT16 test disk and a DOS boot floppy with CD-ROM support. The floppy is based on Windows 98 SE DOS; the **installation payload remains FE from the FE CD**.
5. Use the recorded setup command:

```text
R:\WIN98\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF
```

6. `/NM` disables the later hardware checks; `/IS` skips the initial ScanDisk step; `/IE` skips creation of the emergency disk. The response file initially contains no product key. The key was entered by the user.
7. Verify that the graphical wizard starts, preparation completes and Setup reaches Product Key. The setup log records `version=262154,1998` and `Init:Setup initialization successful.`
8. Copy the stopped machine, disk, configuration and NVR to `win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7`. Configure keyboard capture; the observed release shortcut is Ctrl+Shift+G. The old 5.2 machine remains available.
9. Continue installation in 7.0. Pause or close the FE VM when prioritising Me. The FE desktop was visually observed with icons, taskbar, Welcome to Windows 98 and Channel Bar. The user subsequently reported completing the installation.

The changes to floppy boot files, response file, machine configuration and capture preference are supporting preparation. They are not additional binary CPU patches to installed Windows 98.

## Tests and attempts

There is **one preserved FE installer patch variant** and **eight gate test cases**: four CPU flag patterns for each of the original and patched versions. All passed. Installer execution was verified with two emulator versions. Those are two environments, not an exact count of installation attempts.

The 5.2 and 7.0 VM directories represent an original machine and a copied continuation. They do not establish two fresh installations. Manual starts, resets and user actions were not all logged separately, so the exact total of boot attempts cannot be recovered. A subsequent FE reboot has not been independently documented here after the user's final installation confirmation.

## Earlier Windows 98 SE experiment

The separate `win98se-386-audit` work produced a **one byte preliminary patch** to the later minimum hardware check in SE `WIN98/W98SETUP.BIN`:

```asm
; Original at file offset 0x4ACB
0B C0 75 1A       ; or ax,ax / jne success

; Experimental
0B C0 EB 1A       ; or ax,ax / jmp success
```

Only file offset `0x4ACD` changes: `75` to `EB`. This modifies **one JNE into JMP**, one site and one byte. Four branch tests passed, using detector result AX=0 and AX=1 for the original and experimental versions.

The input binary SHA256 is `b4e9c0d0cedd11ae480e83e14c45810606f4315f9bec614ff3fbdf2de3bf40f7`; the experimental binary SHA256 is `8da44af78ea5cb19610637c14d4b3ba5f0a2055d73fcca24cfa5183e90bdd6e2`. The archived record does not verify a complete SE installation or installed SE desktop. This experiment must not be described as the one byte FE early gate patch.

Across these two distinct Windows 98 experiments there are two changed instructions in two different setup binaries. The completed FE VM requires the FE patch, not the sum of both patches.

## Reproduction and recovery

The FE generator is [patch_installer.py](../win98fe-386-audit/patch_installer.py). Its assertions bind it to the recorded ISO, original bytes and file extent. It refuses to overwrite an existing output ISO. It is an experiment script with local dependency paths, not a general installer patcher. Use a copy of the matching media and an isolated disk.

Original FE media and the old VM were preserved. Restoring the original ISO removes the installer gate change; it does not undo an existing installation. Keep a stopped disk backup before further guest file changes. Do not run two emulator instances on the same disk image.

## Evidence

- [FE patch manifest](../win98fe-386-audit/reports/installer-patch.json)
- [FE gate analysis](../win98fe-386-audit/reports/cpu-gate.json)
- [7.0 preparation](../win98fe-386-audit/reports/86box70-preparation.json)
- [SE preliminary generator](../win98se-386-audit/patch_setup.py)
- [SE preliminary manifest](../win98se-386-audit/reports/experimental-patch.json)
- [Attempt ledger](attempt-ledger.json) and [evidence hashes](source-evidence-sha256.json)

These results verify this media and configuration. They do not establish compatibility for every Windows 98 edition, processor variant, application or peripheral.
''')

save('Windows-98-386-ES.md',r'''
# Parches de Windows 98 para un Am386DX

Windows 98 First Edition llegó al instalador gráfico y después al escritorio del sistema instalado en un Am386DX emulado a 40 MHz. El usuario confirmó posteriormente que completó su instalación. El parche del instalador FE cambia un byte de una instrucción `TEST`. En este experimento no consta ninguna sustitución de instrucciones del núcleo o los controladores de FE instalado. El parche anterior de Windows 98 Second Edition se documenta aparte como prueba preliminar.

El informe comprende el trabajo hasta el 5 de octubre de 2026. Se omiten las claves de producto.

## Versiones y máquina

El experimento de Windows 98 completado utiliza **First Edition RTM**, `en_windows_98_a_101_rtm.iso`, correspondiente a Windows 98 4.10.1998. Estos offsets no deben aplicarse a SE ni a otra edición.

La máquina utiliza ASUS ISA-386C, AMD Am386DX a 40 MHz, 32 MB de RAM, 387 configurado, VGA ISA, ratón Microsoft serie e IDE ISA. El disco FAT16 tiene 528.482.304 bytes, equivalentes a 504 MiB. La recompilación dinámica está desactivada. Windows ejecuta las instrucciones del 386 emulado, no las del procesador anfitrión.

La primera verificación del instalador se hizo con 86Box 5.2 build 8000. Posteriormente se copió la máquina a 86Box 7.0 de desarrollo, build 10294, con su árbol de ROM correspondiente. El commit de esa compilación es `e18708b7697f4df2c5171d66aef0339c4ef38c41`. Se verificaron el archivo descargado y los ejecutables copiados. La máquina anterior se conservó.

## Por qué el instalador rechazaba el 386

`WIN98/W98SETUP.BIN` consulta las banderas obtenidas mediante `GetWinFlags` antes de interpretar los parámetros. La máscara `06h` comprueba los bits CPU286 y CPU386; cualquiera de ellos provoca el rechazo. `/NM` controla una comprobación posterior de requisitos mínimos y, por sí solo, no evita este rechazo anterior.

La rama posterior de FE se identificó en el offset de archivo `0x4AAB`. Su llamada depende de `DS:0772`; `/NM` pone esa bandera a cero en el offset `0x32F3`. El detector de CPU comprueba el bit AC de EFLAGS. Se analizaron esas ubicaciones, pero no se modificaron en la ISO FE final.

## Modificación exacta de FE

| Elemento | Valor |
| --- | --- |
| Archivo interno | `WIN98/W98SETUP.BIN` |
| Inicio de la instrucción en el archivo | `0x2E73` |
| Byte del operando modificado | `0x2E77` |
| Byte modificado dentro de la ISO | `0x7071677` |
| Máscara original | `06` |
| Máscara nueva | `02` |
| Bytes diferentes en toda la ISO | **1** |
| Instrucciones originales modificadas | **1 TEST** |
| Puntos de parche | **1** |

Las secuencias originales y modificadas de nueve bytes son:

```asm
; Original
F6 06 E6 57 06 0F 85 14 02
test byte ptr [57E6h], 06h
jne rechazo

; Parche
F6 06 E6 57 02 0F 85 14 02
test byte ptr [57E6h], 02h
jne rechazo
```

El salto condicional conserva sus bytes. La máscara nueva sigue rechazando el 286 y permite el 386. No presenta el 386 como un 486 ni añade instrucciones que la CPU no tenga.

| Archivo | Hash registrado |
| --- | --- |
| ISO original SHA1 | `13028dca2d703066728f8a574cfdf2ca79210c58` |
| ISO parcheada SHA256 | `4193b15ddd12bea023e26b69bfa5baa35234184955d9b8968efcd3f5333dd56c` |
| W98SETUP.BIN original SHA256 | `0e20b1e10686b48638937021815efab16c774d90e56dcb262deeb5c276859066` |

La salida es `Windows 98 FE - 386 installer experimental.iso`. La comparación completa de las dos ISO encontró exactamente un byte distinto. Después de escribir la copia se volvió a verificar el hash de la ISO original.

## Preparación y secuencia de instalación

1. Extraer y analizar el ejecutable de Setup FE, sus recursos, reubicaciones y detector de CPU. Localizar el rechazo temprano por familia y la comprobación posterior opcional de requisitos mínimos.
2. Ejecutar las versiones original y parcheada de la rama en Unicorn de 16 bits. Comprobar cuatro patrones: 286 `13h`, 386 `15h`, 486 `19h` y variante de 486 `29h`.
3. Copiar la ISO, verificar los bytes originales y la ubicación del archivo interno, escribir solo el byte de la máscara y comparar las dos ISO completas.
4. Preparar un disco FAT16 independiente y un disquete DOS con soporte de CD-ROM. El disquete procede de Windows 98 SE DOS; **el sistema instalado procede del CD de FE**.
5. Ejecutar el comando registrado:

```text
R:\WIN98\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF
```

6. `/NM` desactiva las comprobaciones posteriores de hardware; `/IS` omite ScanDisk inicial; `/IE` omite la creación del disquete de emergencia. El archivo de respuestas inicialmente no contiene clave. El usuario la introdujo.
7. Verificar que aparece el asistente gráfico, termina su preparación y llega a Product Key. El registro de Setup contiene `version=262154,1998` e `Init:Setup initialization successful.`
8. Copiar la máquina detenida, el disco, la configuración y NVR a `win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7`. Configurar captura del teclado; el atajo observado para liberarlo es Ctrl+Mayús+G. Conservar la máquina anterior de 5.2.
9. Continuar la instalación en 7.0. Pausar o cerrar FE cuando se prioriza Me. Se observó el escritorio de FE con iconos, barra de tareas, Welcome to Windows 98 y Channel Bar. El usuario confirmó después que completó la instalación.

Los cambios de archivos del disquete, archivo de respuestas, configuración de la máquina y preferencia de captura son preparación auxiliar. No son parches binarios adicionales de CPU en Windows 98 instalado.

## Pruebas e intentos

Se conserva **una variante del parche FE** y **ocho pruebas de la rama**: cuatro patrones de CPU para cada versión, original y parcheada. Todas pasaron. El instalador se verificó en dos versiones del emulador. Son dos entornos, no un recuento exacto de intentos de instalación.

Los directorios de 5.2 y 7.0 representan una máquina original y una copia de continuación. No demuestran dos instalaciones desde cero. No se registraron individualmente todos los arranques, reinicios y acciones manuales; no se puede reconstruir su total exacto. No se ha documentado aquí un nuevo reinicio de FE después de la confirmación final del usuario.

## Experimento anterior de Windows 98 SE

El trabajo separado de `win98se-386-audit` produjo un **parche preliminar de un byte** en la comprobación posterior de requisitos mínimos de `WIN98/W98SETUP.BIN` de SE:

```asm
; Original en offset de archivo 0x4ACB
0B C0 75 1A       ; or ax,ax / jne éxito

; Experimental
0B C0 EB 1A       ; or ax,ax / jmp éxito
```

Solo cambia el offset `0x4ACD`: `75` pasa a `EB`. Se modifica **una JNE a JMP**, un punto y un byte. Pasaron cuatro pruebas con AX=0 y AX=1 para la versión original y la experimental.

El SHA256 del binario original es `b4e9c0d0cedd11ae480e83e14c45810606f4315f9bec614ff3fbdf2de3bf40f7`; el experimental es `8da44af78ea5cb19610637c14d4b3ba5f0a2055d73fcca24cfa5183e90bdd6e2`. Los registros conservados no verifican una instalación completa de SE ni su escritorio instalado. Este experimento no debe confundirse con el parche temprano de FE.

Entre los dos experimentos de Windows 98 se modificaron dos instrucciones en dos binarios distintos. La máquina FE completada utiliza su parche FE, no la suma de los dos.

## Reproducción y recuperación

El generador de FE es [patch_installer.py](../win98fe-386-audit/patch_installer.py). Sus comprobaciones exigen la ISO, los bytes originales y la ubicación del archivo registrados. Rechaza sobrescribir una ISO de salida existente. Es un script experimental con rutas locales de dependencias, no un parcheador universal. Utilizar una copia del medio correspondiente y un disco independiente.

Se conservaron el medio original y la máquina anterior. Restaurar la ISO original elimina el cambio del instalador, pero no revierte una instalación existente. Antes de modificar archivos del invitado, guardar una copia del disco detenido. No abrir dos emuladores que escriban sobre el mismo disco.

## Evidencias

- [Manifest del parche FE](../win98fe-386-audit/reports/installer-patch.json)
- [Análisis de las comprobaciones FE](../win98fe-386-audit/reports/cpu-gate.json)
- [Preparación de 7.0](../win98fe-386-audit/reports/86box70-preparation.json)
- [Generador preliminar SE](../win98se-386-audit/patch_setup.py)
- [Manifest preliminar SE](../win98se-386-audit/reports/experimental-patch.json)
- [Registro de intentos](attempt-ledger.json) y [hashes de evidencias](source-evidence-sha256.json)

Los resultados verifican estos medios y esta configuración. No establecen compatibilidad con todas las ediciones de Windows 98, variantes de CPU, aplicaciones o periféricos.
''')

en_me=r'''
# Windows Me patches for an Am386DX

Windows Me 4.90.3000 reached the normal desktop on an emulated Am386DX at 40 MHz with 32 MB RAM, and returned to the desktop after an observed restart. Achieving this required the installer gate patch, fourteen runtime binary patch stages, recovery and startup changes, and repair of interrupted COM and Java registration. The original installation disk and media were preserved.

The record covers work through 5 October 2026. The CPU configuration remains `am386dx`, 40,000,000 Hz, dynamic recompilation disabled, ASUS ISA-386C, configured 387 and ISA VGA. Initial work used 86Box 5.2 build 8000; the final diagnostic copy uses 86Box 7.0 development build 10294. Product keys are omitted.

## What the instruction counts mean

Four different counts describe different aspects of the patch:

- **72 incompatible static instruction instances** were replaced or bypassed: **41 CMPXCHG, 16 XADD and 15 BSWAP**. One CMPXCHG instance in MSJAVA is preventive. The other 71 belong to component patches developed after captured CPU faults; not every additional instance in each component was individually observed faulting.
- **73 runtime entry patch sites** include those 72 replacements or bypasses and the one MSOERT2 relocation block. The installer adds one site, for **74 sites** overall.
- **155 original instruction encodings actually differ at runtime entries**; with the installer, **156 original instructions have at least one encoding byte changed**. This includes compatible instructions overwritten while adding redirects, not just the incompatible target opcodes.
- **157 original instruction positions intersect the runtime entry write ranges**. Including the installer's TEST operand change gives **158 original instruction positions**. Two initial MOV instructions in the rewritten MSJAVA routine retain identical bytes, explaining the difference from 156. This count includes prologues and neighboring instructions displaced to make room for a jump, and includes partially overwritten instructions. It is not 158 incompatible opcodes.

These are static counts of the final recorded patches, not dynamic executions or total instructions in Windows. `LOCK` is an instruction prefix, not another instruction. Some bypassed opcodes remain physically present in the old function body but are no longer reached through its patched entry.

Separating prefix forms, the 72 targets are 5 unprefixed CMPXCHG, 36 LOCK CMPXCHG, 4 unprefixed XADD, 12 LOCK XADD and 15 BSWAP EAX. These figures are a breakdown of the same 72 instances, not additional targets.

The 158 count excludes newly added trampoline and bridge instructions, REGFIX code, the recovery MBR, data strings, PE/LE headers and relocation records. There is no meaningful single count that adds those different categories together. [instruction-inventory.json](instruction-inventory.json) defines the counting rules; [instruction-sites.csv](instruction-sites.csv) lists every entry region and its original assembly.

## Installer media and exact gate change

The source is `Windows Me (101 - Retail Full).iso`, SHA256 `147316e775bb7f9394f8847fced5a082920278a9244d8fa124010eff20a7783a`. It has no El Torito boot catalog. A prepared DOS startup floppy with CD-ROM support was therefore used; the original boot test reported Windows 98 DOS 7.1, version 4.10.2222, and CD-ROM drive R:.

The Me setup binary is `WIN9X/W9XSETUP.BIN`. The early family gate occurs before option parsing, despite displaying a message saying that the processor is not at least 150 MHz. On this path it tests CPU family flags, not a measured 150 MHz result. `/NM` only reaches the later optional check.

| Item | Value |
| --- | --- |
| Original instruction start in W9XSETUP.BIN | `0x341F` |
| Operand byte changed | `0x3423` |
| Byte offset in the ISO | `0x9882C23` |
| Change | `06` to `02` |
| Instructions modified | 1 TEST |
| Changed ISO bytes | 1 |
| Patched ISO SHA256 | `d81be503ee4340e105498a68e8e3ab06e86c2f6ce3a7c13f87e57585b565de0e` |

```asm
; Original: F6 06 C6 5C 06 0F 85 C0 01
test byte ptr [5CC6h], 06h
jne rejection

; Patched: F6 06 C6 5C 02 0F 85 C0 01
test byte ptr [5CC6h], 02h
jne rejection
```

The mask continues rejecting CPU286, permits CPU386 and leaves the branch unchanged. Eight original/patched flag tests passed. A full ISO comparison verified one changed byte and preservation of the source ISO. The later `/NM` flag write at `0x3849` and guard at `0x3435` were analysed, not patched.

The recorded setup command is:

```text
R:\WIN9X\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF
```

The response file initially had no key; the second fresh attempt incorporated the user-supplied key locally. The compact installation was selected. The prepared floppy is auxiliary DOS media; the installed Windows files come from the Me CD.

## Initial copy failure and recovery

The first fresh installation, `install-386-v1`, reached Copying files at 10%. CPU samples identified SETUPX.DLL's CRC calculation, using data from `WIN_21.CAB` around CAB offset `0x730000`. The shift helper was executing with changing indices. Slow progress and absence of disk writes did not establish a hang, and the CRC routine was not patched.

A later spontaneous restart left an Invalid system disk message because Setup had written a partition boot sector before installing a populated IO.SYS. The recovery MBR originally relied on the changed partition boot sector. It was revised to boot the DOS floppy until root IO.SYS exists with data, then boot the HDD. The recovery code is 171 bytes; the partition table was preserved. Two execution tests verified the floppy and HDD paths. The earlier spontaneous restart's exact cause was not identified.

The v1 disk was retained. `install-386-v2` was a new FAT16 disk with the revised recovery MBR, the same CPU and the same patched ISO. It passed the product key step and progressed through copying. This rules out an unconditional rejection of that key in the second configuration; it does not explain the first disk's restart.

## Runtime patch stages and counts

RVA means address relative to the PE module base; VMM and NTKERN locations below are LE object offsets, not PE RVAs. The table counts entry regions, incompatible instances and original instruction encodings that actually change at entries. The API and semantic case column is a sum of recorded final patch test cases, not a count of emulator boot attempts.

{{STAGE_TABLE}}

### VMM and NTKERN inside VMM32.VXD

The first installed boot repeatedly returned to BIOS. Saved fault state placed EIP at `C022D064`, where VMM executed `CMPXCHG [ECX],EDX`. The combined VMM32 container was inspected as W3/W4 with embedded LE drivers; interpreting the whole file as linear DOS code would not provide valid evidence.

VMM object 18, offset `1D70`, was redirected to a stub at `5E30`. The stub compares memory, stores on equality and returns the old value on mismatch. It uses PUSHFD/CLI and restores IF and the arithmetic flags. This atomicity method assumes the single emulated CPU; it is not a multiprocessor implementation.

The next fault was NTKERN `LOCK XADD [ECX],EAX` at `C002DBA5`. Five helpers were redirected: exchange_spin at object offset `EE1C`, decrement `EE25`, increment `EE30`, compare_exchange `EE40`, and exchange_add `EE81`. These cover two CMPXCHG and three XADD instances. Replacement stubs use 386 loads, stores, ADD/CMP and interruption control, preserving tested registers, stack, memory and flags.

A further NTKERN fault at `C002A96E` identified inline `LOCK CMPXCHG [EDX],ECX`. Five instances at `BB87`, `BBB8`, `BBFE`, `BC2E` and `BD7B` were replaced. Each nine byte entry region contains CMPXCHG plus MOV EAX,0; the subsequent JNE/INC decisions remain in place, with their flags preserved.

The W3 patch artifacts were repacked to W4 and unpacked again to check exact container equality. VMM32's on-disk size grew from 1,044,352 to 1,121,141 bytes after the first repack, then to 1,121,266 and finally 1,121,357 bytes. Much of the first growth reflects container packing, not an equal amount of new machine code. The first FAT write needed nine additional clusters; later stages reused the allocation.

### KERNEL32 and SHLWAPI

Msgsrv32 reported a KERNEL32 error during hardware finalisation. The captured illegal instruction was XADD at `BFF6431F`. Four existing atomic paths were redirected to KERNEL32's already present NTKERN/VxD fallbacks, rather than using CLI in user mode:

| Operation | Site RVA | New bytes | Fallback RVA |
| --- | --- | --- | --- |
| Increment | `431F` | `EB 05` | `4326` |
| Decrement | `4346` | `EB 05` | `434D` |
| Compare exchange | `4383` | `EB 04` | `4389` |
| Exchange add | `43B0` | `EB 04` | `43B6` |

Exactly eight bytes changed. Three XADD and one CMPXCHG are bypassed. This stage has byte/target verification and guest boot evidence; it has no separately recorded standalone semantic case count.

ScanDisk then failed in SHLWAPI at `631972B1`, a LOCK CMPXCHG. The helper entry at RVA `172A5` was redirected to a 168 byte area at `46358`, including code, padding and API name strings. It resolves KERNEL32.InterlockedCompareExchange through existing imports. The API contract preserves return value, memory, nonvolatile registers and stdcall stack; it does not require preserving caller-volatile registers or arithmetic flags. ScanDisk subsequently completed.

### TCPIP.SYS

A protection error at `C29BED2F` mapped to TCPIP RVA `13DAF`, BSWAP EAX. All fifteen identified BSWAP EAX instances in that component were replaced with:

```asm
pushfd
xchg al,ah
rol eax,16
xchg al,ah
popfd
; Execute displaced original instruction(s), then jump back.
```

The flags are restored because BSWAP does not modify them. Complete neighboring instructions were displaced into each trampoline. The original 224,912 byte file grew to 225,216 bytes. The final .reloc section was extended, made executable and retained in memory; its original relocation directory stayed intact in this first stage.

The next protection error, `C29D55E0`, was TCPIP RVA `2A660`, LOCK XADD. Nine instances were replaced by protected 386 load/add/old-value code that restores IF and arithmetic flags and repeats displaced instructions. The final file is 225,632 bytes. The last site's absolute PUSH operand relocation moved from RVA `2A665` to `37146`; a 12 byte relocation block was added in available padding. The active stack is preserved, while temporary scratch space below ESP is excluded from the semantic comparison. The final TCPIP case count is 8,400 plus 3,600, or 12,000.

### MSXML and the data access components

MSXML's original C000001D at `77BED602` was CMPXCHG. A recursive MSVCRT40 exception filter produced secondary stack overflow/KERNEL32 symptoms. Two helpers, RVA `D5F6` and `D608`, were redirected to KERNEL32.InterlockedCompareExchange and InterlockedExchangeAdd, respectively. Their added areas are 168 and 164 bytes, including strings and padding. Only the API contract is promised for volatile registers and flags.

MSDART32 failed at `79CD18A3`. Two six byte regions at RVA `18A3` and `1EF2` contain LOCK CMPXCHG followed by TEST/CMP. Bridges preserve registers and repeat those trailing operations so later branches receive the correct flags. The file size remains 24,848 bytes.

ODBC32 failed at `1F7D385D`. Fourteen LOCK CMPXCHG instances call a common API bridge and reconstruct the original CMPXCHG flags. RVA `2D325` required special treatment: a following MOV was also a short branch target, so the entry was moved back to `2D322`, relocating the preceding MOV EDX,[EBP-8]. The branch target and its absolute MOV relocation remain in place. Added .text content occupies 346 bytes, including code and data; no new imports or changed relocation directory are needed.

SQLOLEDB failed at `75371D2B`. Its helper entry RVA `1D1E` was redirected to a bridge at `6459A`, using the same InterlockedCompareExchange API approach as SHLWAPI. The occupied area is 168 bytes; imports, relocations and file size remain unchanged.

MTXDM failed at `69A25E1D`. Twelve six byte regions, each LOCK CMPXCHG followed by TEST/CMP, were redirected through a helper at `6D16` and trampolines beginning at `A64C`. .text and .reloc virtual extents were extended into existing zero padding; .reloc was kept executable and resident. The file size is still 33,040 bytes and its relocation directory is unchanged.

### Preventive MSJAVA change

One 18 byte exchange routine at RVA `1860` used a CMPXCHG retry loop. It was replaced with memory XCHG, which is atomic on the 386, with final flags reconstructed by CMP EAX,EAX:

```asm
; Original
mov ecx,[esp+4]
mov edx,[esp+8]
mov eax,[ecx]
retry: cmpxchg [ecx],edx
jne retry
ret 8

; Replacement
mov ecx,[esp+4]
mov edx,[esp+8]
mov eax,edx
xchg [ecx],eax
cmp eax,eax
ret 8
nop
```

All 8,256 recorded cases pass. Imports, exports, relocations, file size and CPUID sites are unchanged. This patch is **preventive**: the inspected 386 dispatch selects an existing compatible path, so this routine was not established as the cause of the previous gray screen.

### MSOERT2 relocation and successful desktop

After COM/Java repair, Explorer and then Rundll32 independently showed C0000005 in MSOERT2 at `78A24FFC`, RVA `4FFC`, during DLL_PROCESS_DETACH. The faulting five byte MOV crosses a 4 KiB instruction page boundary. The exception records report a read from FFFFFFFF although the decoded absolute operand addresses data in the module.

The workaround relocates the six instruction, 26 byte block from `4FEF` to `E0A0`, preserving both MOV operations, CMP operations and JNE destinations, then jumps back to `5009`. The original site receives JMP plus NOP padding. The two HIGHLOW relocations at `4FF0` and `4FFD` move to `E0A1` and `E0AE`. A relocation block and section virtual sizes are updated; the file remains 90,112 bytes, with unchanged imports and exports.

8,624 register/flag/control-flow comparisons, including a different load base, passed. A first generated variant needed correction of the .reloc section's virtual size; the installed final hash is listed in the appendix. The page-boundary explanation remains a hypothesis about the emulation/loading path, not a proven internal 86Box defect. The patch avoids the boundary while preserving the operation; it does not skip cleanup or invent a read result.

The first patched normal boot reached the complete desktop and System Properties, which showed Me 4.90.3000 and 32 MB. A later observed desktop → Me splash → Explorer → desktop transition verified a restart. No MSOERT2 error dialog was observed in either patched desktop session.

## Startup changes and registration repair

The supporting changes below are separate from the 72 incompatible opcode instances.

1. Configure MSDOS.SYS in the diagnostic copy for automatic normal boot: BootMenu=1, BootMenuDefault=1, BootMenuDelay=3, BootWarn=0, BootSafe=0. Preserve file attributes and size, and retain the prior file. Safe mode had reached graphics, but Setup required normal mode for device detection.
2. Observe Setup completing hardware/settings and WMI import. The recorded WMI import took 332.740 guest seconds and created a 2,146,275 byte repository. WMI warning codes do not establish functional failure without a query test; WMI is not comprehensively validated.
3. Investigate SFP catalogue trust messages. Change the diagnostic guest's RTC to 2000-06-15 12:00 with time synchronisation disabled, retaining disk, NVR and configuration backups. File timestamps confirm the guest date. This is an experimental date adjustment; a date-related trust root cause was not proved and the certificates were not patched.
4. Identify interrupted `xmldso4.cab` installation from the current PDB/command line. Restore its JavaPkgMgr_Install task as `386XMLRetry` in RunOnceEx\910 alongside the retained DAJAVA task. The structured CREG edit used the existing 654 byte allocation; the restored record uses 276 bytes. Other live keys and values, file size and FAT allocation were verified unchanged.
5. Build REGFIX.EXE to repeat interrupted DLL registrations and record their stages/results in REGFIX.BIN. Earlier versions ran from WIN.INI run, which is too late to repair classes before RunOnceEx.
6. After DAJAVA reported Class not registered, temporarily use `SYSTEM.INI shell=C:\REGFIX.EXE`. Register six DLLs: MSXML, MSADO15, MSDASQL, SQLOLEDB, MSORCL32 and MSJAVA. Only after all return S_OK, install XMLDSO4 and DAJAVA in sequence.
7. The first shell repair loaded five DLLs successfully but MSDASQL returned load error 1157. Its sibling dependency MSDATL2.DLL existed. Change the helper to `LoadLibraryExA(absolute_path, NULL, LOAD_WITH_ALTERED_SEARCH_PATH)` with flag 8 so dependencies are searched relative to the loaded DLL. No missing DLL had to be replaced.
8. Verify actual guest checkpoints: all six DllRegisterServer calls returned S_OK; both Java namespace validations returned zero; COMPLETE stage 9 returned zero. JavaPkgMgr_Install's return is not interpreted as an HRESULT. Its result is validated by registry paths and real package contents.
9. Verify four XML namespaces and two DirectAnimation namespaces. XML package `PBVNHZBZ.ZIP` contains 48 entries and is 155,995 bytes; DirectAnimation package `U331VRFJ.ZIP` contains 169 entries and is 558,142 bytes. CRC checks passed. The namespace class checks cover dso, om, parser, util, dxmedia and rawcom.
10. Restore `SYSTEM.INI shell=Explorer.exe`, clear WIN.INI run, and launch Explorer. The final helper remains on disk but is not configured to run at startup. Its PE size is 13,312 bytes and code size 2,467 bytes. Fifteen final flow tests cover success, absent DLL/export, failed HRESULT/OLE initialisation, missing namespace and log failures.

COM/package verification does not establish full functionality of every Java applet or data access provider. Gray screens were investigated with CPU/PDB samples; grpconv.exe, dlimport.exe, Rundll32 wmp.inf and setupx ols.inf demonstrated continued first-session work rather than proving a static hang. Synthetic guest input was unreliable; native 86Box controls and the user's physical input were used when available. No emulator CPU instruction implementation was modified.

## Attempt counts and revisions

| Measure | Recorded count |
| --- | --- |
| Fresh Me installation lineages | 2, v1 and v2 |
| Additional named boot/setup test VMs | 3, not fresh completed installations |
| Installer binary patch stages | 1 |
| Runtime binary patch stages | 14 |
| Preserved named boot trace sets | 15 |
| Distinct preserved REGFIX executable hashes | 5 |
| MSOERT2 errors reproduced before its patch | 2, Explorer and Rundll32 |
| Patched desktop observations | 2, including return after restart |

These measures must not be added to obtain a fictitious number of attempts. A trace directory can contain many samples; some trace files were reused; some manual resets have no separate record. The **exact total of all boot/restart attempts is unknown**. The two fresh installation lineages are verifiable, and the copied 7.0 diagnostic machine continues v2.

The runtime manifests record **74,280 semantic/API comparison cases**, plus eight installer branch cases. These are final recorded suite sizes, not cumulative reruns or a formal proof of all concurrency/fault behavior. KERNEL32 has direct patch verification and real boot evidence instead of a separate suite count. MSJAVA compares against the intended exchange contract; user mode API bridges compare against API contracts, while inline/kernel changes test stronger register/flag preservation.

## Applying the recorded stages

The artifact generators are the fourteen `patch_*.py` scripts listed in the inventory. They use exact byte assertions, PE/LE mapping, Capstone, Keystone and Unicorn. Their local paths and intermediate W3 files make them experiment scripts rather than universal patches.

The sequence is installer → VMM → NTKERN helpers → NTKERN inline → KERNEL32 → SHLWAPI → TCPIP BSWAP → TCPIP XADD → MSXML → MSDART32 → ODBC32 → SQLOLEDB → MTXDM → MSJAVA → MSOERT2. Registration repairs occurred between component stages and before the MSOERT2 workaround. This is the recorded dependency order, not a claim that applying every stage to arbitrary Me media is safe or sufficient.

Guest disk writes were made only with the target VM stopped. The FAT16 writers verified original bytes, allocation, new hashes and readback, with full disk backups for the recorded repair stages and preserved original files. TCPIP's first and second outputs are sequential versions; install the final combined version, not one over the other in reverse order. VMM32 similarly incorporates all three kernel stages.

Some installer scripts bind to an old process ID or refuse to overwrite an existing backup/output. Do not blindly rerun them on a current running VM. Match the source hashes and intermediate inputs, adapt paths/guards to a fresh stopped copy, regenerate, verify and read back. [audit_counts.py](audit_counts.py) only reads archived evidence and writes documentation inventory; it does not apply a patch.

## Final validation and limits

The recorded file integrity check verified eleven modified Windows files plus the retained REGFIX helper. Normal desktop and return after restart were visually verified with the CPU still configured as Am386DX. A 120 second RAM watch took 128 samples; a later 180 second watch took 210 samples. Neither found an MSOERT2 candidate. Other candidate memory patterns were not treated as proof of unhandled failures; absence in a sampled scan is not a guarantee of no internal exception.

Application, network, full Java/WMI and peripheral compatibility remain partly untested. The preventive MSJAVA modification and the MSOERT2 page-boundary hypothesis are explicitly distinguished from captured incompatible-instruction faults. The missing processor label in System Properties was investigated separately: both guests' CentralProcessor\0 keys contained only Update Status in the read snapshot, and both SYSDM binaries contain the text 80386. SYSDM.CPL and the CPU label were not patched.

{{HASH_TABLE}}

## Evidence and rollback

- [Instruction inventory](instruction-inventory.json), [all entry sites](instruction-sites.csv), [attempt ledger](attempt-ledger.json), and [source hashes](source-evidence-sha256.json).
- [Installer manifest](../winme-386-audit/reports/installer-patch.json).
- [Runtime manifests](../winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch).
- [Actual COM registration results](../winme-386-audit/reports/install-386-v2/boot-failure/registration-repair70/registration-results.json).
- [Actual Java package verification](../winme-386-audit/reports/install-386-v2/boot-failure/java-verification70/verification.json).
- [Final boot validation](../winme-386-audit/reports/install-386-v2/boot-failure/last-boot-validation.json).
- [GetWinFlags reference implementation](https://github.com/wine-mirror/wine/blob/master/dlls/krnl386.exe16/krnl386.exe16.spec), [DllRegisterServer contract](https://learn.microsoft.com/en-us/windows/win32/api/olectl/nf-olectl-dllregisterserver), [LoadLibraryExA search flags](https://learn.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibraryexa).

The original `winme-386-audit/vm/install-386-v2/disk.img` was retained, with recorded SHA256 `8f2fd01beb21295f399e65ae48e38994f1c5affd7c24557f241caf378a8b8a27`. The diagnostic copy is `vm70/Me - 386 - boot diagnosis/disk.img`. Its backup set includes before-runtime, before-NTKERN, before-inline, before-TCPIP, before-TCPIP-atomics, before-MSDART, before-ODBC, before-SQLOLEDB, before-MTXDM, before-RTC, before-XML-task-restore, before-MSJAVA, before-registration-shell/search-path and before-MSOERT2 images, plus `disk-after-com-java-success.img`. Per-stage manifests retain the exact backup names.

For rollback, stop the target VM and restore the corresponding full disk backup and, for the RTC experiment, its NVR/configuration pair. A full disk restore also restores the older installation state. Restoring only one DLL can leave newer registration/startup state in place, so it is not equivalent to restoring the recorded checkpoint.

## Original assembly at every entry patch site

The following appendix is generated from original archived bytes or original bytes explicitly retained in manifests. A trailing asterisk marks an instruction whose encoding is only partly covered by the entry write. Its remaining old bytes are bypassed by the new jump. Stub code, data and relocation edits are described above and in their generators.

{{SITE_TABLE}}
'''

es_me=r'''
# Parches de Windows Me para un Am386DX

Windows Me 4.90.3000 llegó al escritorio normal en un Am386DX emulado a 40 MHz con 32 MB de RAM y volvió al escritorio después de un reinicio observado. Para conseguirlo se necesitaron el parche del instalador, catorce etapas de parche binario del sistema, cambios de recuperación y arranque, y reparación de registros COM y Java interrumpidos. Se conservaron el disco de instalación original y los medios.

El registro comprende el trabajo hasta el 5 de octubre de 2026. La CPU sigue configurada como `am386dx`, 40.000.000 Hz, recompilación dinámica desactivada, ASUS ISA-386C, 387 configurado y VGA ISA. El trabajo inicial utilizó 86Box 5.2 build 8000; la copia final de diagnóstico utiliza 86Box 7.0 de desarrollo, build 10294. Se omiten las claves de producto.

## Significado de los recuentos de instrucciones

Cuatro cifras describen aspectos diferentes del parche:

- Se sustituyeron o evitaron **72 instancias estáticas de instrucciones incompatibles**: **41 CMPXCHG, 16 XADD y 15 BSWAP**. Una CMPXCHG de MSJAVA es preventiva. Las otras 71 pertenecen a componentes parcheados después de capturar fallos de CPU; no se observó fallar individualmente cada instancia adicional de esos componentes.
- Hay **73 puntos de parche del sistema**: los correspondientes a esas 72 sustituciones o desvíos y el bloque reubicado de MSOERT2. El instalador añade un punto, para **74 puntos** en conjunto.
- En las entradas del sistema cambian efectivamente los bytes de **155 instrucciones originales**; con el instalador son **156 instrucciones originales con al menos un byte de codificación diferente**. Incluye instrucciones compatibles sobrescritas al añadir desvíos, no solo los opcodes incompatibles.
- Las regiones escritas en los puntos de entrada abarcan **157 posiciones de instrucciones originales del sistema**. Con el cambio del operando TEST del instalador son **158 posiciones**. Los dos MOV iniciales de la rutina MSJAVA reescrita conservan sus bytes, explicando la diferencia con 156. Incluye prólogos, instrucciones vecinas desplazadas e instrucciones parcialmente sobrescritas. No son 158 opcodes incompatibles.

Son recuentos estáticos de los parches finales registrados, no de ejecuciones ni de todas las instrucciones de Windows. `LOCK` es un prefijo, no otra instrucción. Algunos opcodes evitados permanecen físicamente en el cuerpo anterior de la función, pero su entrada parcheada ya no conduce a ellos.

Separando los prefijos, las 72 instancias son 5 CMPXCHG sin LOCK, 36 LOCK CMPXCHG, 4 XADD sin LOCK, 12 LOCK XADD y 15 BSWAP EAX. Es el desglose de las mismas 72 instancias, no objetivos adicionales.

El recuento de 158 excluye las instrucciones nuevas de puentes y trampolines, REGFIX, MBR de recuperación, cadenas de datos, cabeceras PE/LE y entradas de reubicación. No sería útil sumar esas categorías distintas en una sola cifra sin definirlas. [instruction-inventory.json](instruction-inventory.json) define el criterio; [instruction-sites.csv](instruction-sites.csv) enumera las regiones modificadas y su ensamblador original.

## Medio de instalación y cambio exacto

El origen es `Windows Me (101 - Retail Full).iso`, SHA256 `147316e775bb7f9394f8847fced5a082920278a9244d8fa124010eff20a7783a`. No contiene catálogo de arranque El Torito. Se preparó un disquete DOS con soporte de CD-ROM; la prueba inicial identificó Windows 98 DOS 7.1, versión 4.10.2222, y CD-ROM R:.

El binario de Setup Me es `WIN9X/W9XSETUP.BIN`. El rechazo temprano por familia ocurre antes de interpretar los parámetros, aunque su mensaje diga que el procesador no alcanza 150 MHz. Esa ruta comprueba banderas de familia, no un resultado medido de 150 MHz. `/NM` solo controla la comprobación opcional posterior.

| Elemento | Valor |
| --- | --- |
| Inicio de la instrucción en W9XSETUP.BIN | `0x341F` |
| Byte del operando modificado | `0x3423` |
| Offset del byte en la ISO | `0x9882C23` |
| Cambio | `06` a `02` |
| Instrucciones modificadas | 1 TEST |
| Bytes diferentes de la ISO | 1 |
| SHA256 de la ISO parcheada | `d81be503ee4340e105498a68e8e3ab06e86c2f6ce3a7c13f87e57585b565de0e` |

```asm
; Original: F6 06 C6 5C 06 0F 85 C0 01
test byte ptr [5CC6h], 06h
jne rechazo

; Parche: F6 06 C6 5C 02 0F 85 C0 01
test byte ptr [5CC6h], 02h
jne rechazo
```

La máscara sigue rechazando CPU286, permite CPU386 y conserva el salto. Pasaron ocho pruebas con banderas originales/parcheadas. La comparación completa de ISO verificó un byte distinto y la conservación del original. Se analizaron la escritura de la bandera `/NM` en `0x3849` y su comprobación en `0x3435`, pero no se modificaron.

El comando de Setup registrado es:

```text
R:\WIN9X\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF
```

El archivo de respuestas inicialmente no tenía clave; el segundo intento desde cero incorporó localmente la clave proporcionada por el usuario. Se seleccionó instalación compacta. El disquete es un medio DOS auxiliar; los archivos de Windows instalado proceden del CD de Me.

## Primer fallo de copia y recuperación

La primera instalación desde cero, `install-386-v1`, llegó a Copying files al 10 %. Las muestras de CPU identificaron el cálculo CRC de SETUPX.DLL, con datos de `WIN_21.CAB` alrededor del offset `0x730000`. El helper de desplazamiento ejecutaba instrucciones con índices cambiantes. La lentitud y ausencia de escrituras no demostraban bloqueo; no se parcheó el algoritmo CRC.

Un reinicio espontáneo posterior dejó Invalid system disk: Setup había escrito el sector de arranque de la partición antes de instalar IO.SYS con datos. El MBR de recuperación inicialmente utilizaba el cambio de ese sector como indicador. Se revisó para arrancar desde el disquete DOS mientras no exista IO.SYS con contenido en la raíz, y desde el HDD cuando exista. El código de recuperación ocupa 171 bytes y conserva la tabla de particiones. Dos pruebas verificaron las rutas de disquete y HDD. No se identificó la causa exacta del reinicio espontáneo anterior.

Se conservó el disco v1. `install-386-v2` utilizó un disco FAT16 nuevo, el MBR revisado, la misma CPU y la misma ISO parcheada. Superó la clave y continuó copiando. Esto descarta un rechazo incondicional de esa clave en la segunda configuración; no explica el reinicio del primer disco.

## Etapas de parche del sistema y recuentos

RVA significa dirección relativa a la base de un módulo PE. Las ubicaciones de VMM y NTKERN son offsets de objetos LE, no RVA PE. La tabla cuenta regiones de entrada, instancias incompatibles y codificaciones originales que cambian efectivamente en las entradas. La columna de pruebas suma casos registrados de las versiones finales, no intentos de arranque del emulador.

{{STAGE_TABLE}}

### VMM y NTKERN dentro de VMM32.VXD

El primer arranque instalado volvía repetidamente a la BIOS. El estado de fallo conservado situó EIP en `C022D064`, donde VMM ejecutaba `CMPXCHG [ECX],EDX`. Se analizó el contenedor combinado VMM32 como W3/W4 con controladores LE internos; interpretar todo el archivo como código DOS lineal no sería evidencia válida.

Se desvió la función del objeto 18 de VMM, offset `1D70`, a un puente en `5E30`. Compara la memoria, escribe si hay igualdad y devuelve el valor anterior si no la hay. Utiliza PUSHFD/CLI y restaura IF y las banderas aritméticas. Su atomicidad presupone la única CPU emulada; no es una implementación multiprocesador.

El siguiente fallo fue `LOCK XADD [ECX],EAX` de NTKERN en `C002DBA5`. Se desviaron cinco helpers: exchange_spin en `EE1C`, decrement `EE25`, increment `EE30`, compare_exchange `EE40` y exchange_add `EE81`. Abarcan dos CMPXCHG y tres XADD. Los puentes utilizan cargas, escrituras, ADD/CMP y control de interrupciones admitidos en 386, preservando registros, pila, memoria y banderas comprobados.

Otro fallo de NTKERN en `C002A96E` identificó `LOCK CMPXCHG [EDX],ECX` inline. Se sustituyeron cinco instancias en `BB87`, `BBB8`, `BBFE`, `BC2E` y `BD7B`. Cada región de nueve bytes contiene CMPXCHG y MOV EAX,0; las decisiones JNE/INC posteriores permanecen en su sitio y reciben las banderas correctas.

Los contenedores W3 parcheados se empaquetaron como W4 y se descomprimieron de nuevo para comprobar igualdad exacta. VMM32 pasó de 1.044.352 a 1.121.141 bytes después del primer empaquetado; después a 1.121.266 y finalmente a 1.121.357. Buena parte del primer crecimiento corresponde al empaquetado, no a la misma cantidad de código nuevo. La primera escritura FAT necesitó nueve clústeres adicionales; las posteriores reutilizaron la asignación.

### KERNEL32 y SHLWAPI

Msgsrv32 informó de un error de KERNEL32 durante la configuración de hardware. La instrucción inválida capturada fue XADD en `BFF6431F`. Se desviaron cuatro rutas atómicas a los fallbacks NTKERN/VxD que ya existían en KERNEL32, sin ejecutar CLI desde modo usuario:

| Operación | RVA del punto | Bytes nuevos | RVA del fallback |
| --- | --- | --- | --- |
| Incremento | `431F` | `EB 05` | `4326` |
| Decremento | `4346` | `EB 05` | `434D` |
| Comparación e intercambio | `4383` | `EB 04` | `4389` |
| Intercambio y suma | `43B0` | `EB 04` | `43B6` |

Cambian exactamente ocho bytes. Se evitan tres XADD y una CMPXCHG. Esta etapa tiene verificación de bytes/destinos y evidencia de arranque real; no tiene un recuento independiente de pruebas semánticas.

Después ScanDisk falló en SHLWAPI, dirección `631972B1`, con LOCK CMPXCHG. Se desvió la entrada del helper RVA `172A5` a una zona de 168 bytes en `46358`, que incluye código, relleno y nombres de API. Resuelve KERNEL32.InterlockedCompareExchange usando imports existentes. El contrato de API preserva retorno, memoria, registros no volátiles y pila stdcall; no exige conservar registros volátiles ni banderas aritméticas. Después ScanDisk terminó.

### TCPIP.SYS

Un error de protección en `C29BED2F` correspondía a TCPIP RVA `13DAF`, BSWAP EAX. Se sustituyeron las quince instancias identificadas de BSWAP EAX de ese componente por:

```asm
pushfd
xchg al,ah
rol eax,16
xchg al,ah
popfd
; Ejecutar las instrucciones originales desplazadas y regresar.
```

Se restauran las banderas porque BSWAP no las modifica. Se desplazaron instrucciones vecinas completas a cada trampolín. El archivo original de 224.912 bytes pasó a 225.216. Se amplió la sección final .reloc, se hizo ejecutable y se conservó residente; su directorio original de reubicaciones permaneció intacto en esta etapa.

El siguiente error de protección, `C29D55E0`, fue LOCK XADD en RVA `2A660`. Se sustituyeron nueve instancias por código protegido de carga/suma/devolución del valor anterior, restaurando IF y banderas aritméticas y repitiendo las instrucciones desplazadas. El archivo final ocupa 225.632 bytes. La reubicación del operando PUSH absoluto del último punto se trasladó de `2A665` a `37146`; se añadió un bloque de reubicaciones de 12 bytes dentro del relleno disponible. Se preserva la pila activa; el espacio temporal debajo de ESP se excluye de la comparación semántica. Las pruebas de TCPIP suman 8.400 y 3.600, total 12.000.

### MSXML y componentes de acceso a datos

El C000001D original de MSXML en `77BED602` correspondía a CMPXCHG. Un filtro recursivo de excepciones de MSVCRT40 produjo síntomas secundarios de desbordamiento de pila y KERNEL32. Se desviaron dos helpers, RVA `D5F6` y `D608`, a KERNEL32.InterlockedCompareExchange e InterlockedExchangeAdd. Sus zonas añadidas ocupan 168 y 164 bytes, incluyendo cadenas y relleno. Para registros volátiles y banderas se promete el contrato de API.

MSDART32 falló en `79CD18A3`. Dos regiones de seis bytes en `18A3` y `1EF2` contienen LOCK CMPXCHG seguido de TEST/CMP. Los puentes preservan registros y repiten esas operaciones finales para que las ramas siguientes reciban las banderas correctas. El archivo conserva sus 24.848 bytes.

ODBC32 falló en `1F7D385D`. Catorce LOCK CMPXCHG llaman a un puente común y reconstruyen las banderas originales de CMPXCHG. El punto `2D325` necesitó tratamiento especial: el MOV siguiente también era destino de un salto corto. Se trasladó la entrada a `2D322`, desplazando el MOV EDX,[EBP-8] anterior. El destino del salto y la reubicación del MOV absoluto permanecen en su sitio. La zona añadida de .text ocupa 346 bytes de código y datos; no requiere imports nuevos ni cambiar el directorio de reubicaciones.

SQLOLEDB falló en `75371D2B`. Se desvió su helper RVA `1D1E` a un puente en `6459A` mediante InterlockedCompareExchange, como en SHLWAPI. La zona ocupada es de 168 bytes; imports, reubicaciones y tamaño permanecen intactos.

MTXDM falló en `69A25E1D`. Doce regiones de seis bytes, cada una LOCK CMPXCHG seguido de TEST/CMP, se desviaron mediante un helper en `6D16` y trampolines desde `A64C`. Se ampliaron las extensiones virtuales de .text y .reloc dentro del relleno cero existente; .reloc quedó ejecutable y residente. El archivo sigue ocupando 33.040 bytes y su directorio de reubicaciones no cambia.

### Cambio preventivo de MSJAVA

Una rutina de intercambio de 18 bytes en RVA `1860` utilizaba un bucle CMPXCHG. Se sustituyó por XCHG de memoria, atómico en el 386, reconstruyendo las banderas finales mediante CMP EAX,EAX:

```asm
; Original
mov ecx,[esp+4]
mov edx,[esp+8]
mov eax,[ecx]
reintento: cmpxchg [ecx],edx
jne reintento
ret 8

; Sustitución
mov ecx,[esp+4]
mov edx,[esp+8]
mov eax,edx
xchg [ecx],eax
cmp eax,eax
ret 8
nop
```

Pasaron los 8.256 casos registrados. Se conservan imports, exports, reubicaciones, tamaño y puntos CPUID. Este parche es **preventivo**: el despacho observado para 386 selecciona una ruta compatible existente, por lo que no se estableció que esta rutina causara la pantalla gris anterior.

### Reubicación de MSOERT2 y escritorio conseguido

Tras reparar COM/Java, Explorer y después Rundll32 mostraron independientemente C0000005 en MSOERT2, dirección `78A24FFC`, RVA `4FFC`, durante DLL_PROCESS_DETACH. El MOV de cinco bytes cruza un límite de página de instrucciones de 4 KiB. Los registros de excepción indican lectura de FFFFFFFF aunque el operando absoluto decodificado apunta a datos del módulo.

La corrección reubica el bloque de seis instrucciones y 26 bytes de `4FEF` a `E0A0`, conservando ambos MOV, ambos CMP y los destinos JNE; después vuelve a `5009`. En el origen se escribe JMP y relleno NOP. Las dos reubicaciones HIGHLOW de `4FF0` y `4FFD` pasan a `E0A1` y `E0AE`. Se actualizan un bloque de reubicación y tamaños virtuales de secciones; el archivo conserva sus 90.112 bytes, imports y exports.

Pasaron 8.624 comparaciones de registros, banderas y flujo, incluyendo otra base de carga. Una primera versión generada necesitó corregir el tamaño virtual de .reloc; el hash de la versión final instalada figura en el apéndice. La explicación por límite de página sigue siendo una hipótesis sobre la emulación/carga, no un defecto interno de 86Box demostrado. El parche evita ese límite conservando la operación; no omite la limpieza ni inventa el valor de lectura.

El primer arranque normal parcheado mostró el escritorio completo y Propiedades del sistema, con Me 4.90.3000 y 32 MB. Después se observó la transición escritorio → pantalla de Me → Explorer → escritorio, verificando un reinicio. No se observó el aviso MSOERT2 en ninguna de las dos sesiones parcheadas.

## Cambios de arranque y reparación de registros

Estos cambios auxiliares se cuentan aparte de las 72 instancias de opcodes incompatibles.

1. Configurar MSDOS.SYS en la copia de diagnóstico para arranque normal automático: BootMenu=1, BootMenuDefault=1, BootMenuDelay=3, BootWarn=0, BootSafe=0. Conservar atributos, tamaño y archivo previo. El modo seguro llegó a gráficos, pero Setup exigía modo normal para detectar dispositivos.
2. Observar que Setup completa hardware/ajustes e importación WMI. La importación registrada duró 332,740 segundos del invitado y creó un repositorio de 2.146.275 bytes. Los avisos WMI no demuestran fallo funcional sin una consulta; WMI no está validado exhaustivamente.
3. Investigar los rechazos de confianza del catálogo SFP. Cambiar el RTC de la copia a 2000-06-15 12:00 con sincronización desactivada, conservando disco, NVR y configuración. Las marcas de archivos confirman la fecha del invitado. Es una prueba de fecha; no se demostró que causara el fallo de confianza y no se parchearon certificados.
4. Identificar por PDB/comando la instalación interrumpida de `xmldso4.cab`. Restaurar su tarea JavaPkgMgr_Install como `386XMLRetry` en RunOnceEx\910, conservando la tarea DAJAVA. La edición estructurada CREG reutilizó los 654 bytes asignados; el registro restaurado ocupa 276. Se verificaron las demás claves y valores activos, tamaño y asignación FAT sin cambios.
5. Crear REGFIX.EXE para repetir registros DLL interrumpidos y registrar etapas/resultados en REGFIX.BIN. Las versiones iniciales se ejecutaban mediante WIN.INI run, demasiado tarde para reparar clases antes de RunOnceEx.
6. Cuando DAJAVA mostró Class not registered, utilizar temporalmente `SYSTEM.INI shell=C:\REGFIX.EXE`. Registrar seis DLL: MSXML, MSADO15, MSDASQL, SQLOLEDB, MSORCL32 y MSJAVA. Solo después de que todas devuelvan S_OK, instalar XMLDSO4 y DAJAVA secuencialmente.
7. El primer reparador como shell registró cinco DLL pero MSDASQL falló al cargar con error 1157. Su dependencia vecina MSDATL2.DLL existía. Cambiar el helper a `LoadLibraryExA(ruta_absoluta, NULL, LOAD_WITH_ALTERED_SEARCH_PATH)`, bandera 8, para buscar dependencias junto a la DLL cargada. No fue necesario reemplazar una DLL ausente.
8. Verificar resultados reales: las seis llamadas DllRegisterServer devolvieron S_OK, ambas validaciones de namespaces Java devolvieron cero y COMPLETE etapa 9 devolvió cero. La devolución de JavaPkgMgr_Install no se interpreta como HRESULT; se comprueban rutas del registro y paquetes reales.
9. Verificar cuatro namespaces XML y dos DirectAnimation. `PBVNHZBZ.ZIP` contiene 48 entradas XML y 155.995 bytes; `U331VRFJ.ZIP` contiene 169 entradas DirectAnimation y 558.142 bytes. Los CRC pasaron. Se comprobaron clases de dso, om, parser, util, dxmedia y rawcom.
10. Restaurar `SYSTEM.INI shell=Explorer.exe`, vaciar WIN.INI run y lanzar Explorer. El helper final permanece en disco pero no está configurado para ejecutarse al arrancar. El PE ocupa 13.312 bytes y su código 2.467. Quince pruebas finales de flujo abarcan éxito, DLL/export ausente, HRESULT/OLE fallido, namespace ausente y errores de registro de resultados.

Verificar registros y paquetes no demuestra el funcionamiento completo de todos los applets Java o proveedores de datos. Las pantallas grises se investigaron mediante muestras de CPU/PDB; grpconv.exe, dlimport.exe, Rundll32 wmp.inf y setupx ols.inf mostraron trabajo de primera sesión en curso. La entrada sintética al invitado fue poco fiable; se utilizaron controles nativos de 86Box y entrada física del usuario cuando estuvieron disponibles. No se modificó la implementación de instrucciones de CPU del emulador.

## Número de intentos y revisiones

| Medida | Recuento registrado |
| --- | --- |
| Instalaciones de Me desde cero | 2, v1 y v2 |
| Máquinas adicionales de prueba de arranque/Setup | 3, no instalaciones completas desde cero |
| Etapas de parche binario del instalador | 1 |
| Etapas de parche binario del sistema | 14 |
| Conjuntos de trazas de arranque conservados | 15 |
| Hashes distintos de REGFIX conservados | 5 |
| Reproducciones MSOERT2 anteriores a su parche | 2, Explorer y Rundll32 |
| Observaciones del escritorio parcheado | 2, incluyendo regreso tras reinicio |

No deben sumarse estas medidas para inventar un número de intentos. Un directorio de trazas puede contener muchas muestras; se reutilizaron archivos de trazas y algunos reinicios manuales no tienen registro separado. El **total exacto de todos los intentos de arranque/reinicio es desconocido**. Sí se verifican las dos instalaciones desde cero y que la copia de diagnóstico de 7.0 continúa v2.

Los manifests del sistema registran **74.280 casos de comparación semántica/API**, más ocho casos de la rama del instalador. Son tamaños de las suites finales registradas, no ejecuciones acumuladas ni una prueba formal de todo comportamiento concurrente o de excepciones. KERNEL32 tiene verificación directa y arranque real, sin suite independiente contada. MSJAVA se comprueba contra el contrato de intercambio previsto; los puentes de modo usuario contra contratos de API; los cambios inline/núcleo comprueban preservación más estricta de registros y banderas.

## Aplicación de las etapas registradas

Los generadores son los catorce scripts `patch_*.py` enumerados en el inventario. Utilizan comprobaciones de bytes exactos, mapeo PE/LE, Capstone, Keystone y Unicorn. Las rutas locales y archivos W3 intermedios los hacen scripts experimentales, no parches universales.

La secuencia es instalador → VMM → helpers NTKERN → NTKERN inline → KERNEL32 → SHLWAPI → TCPIP BSWAP → TCPIP XADD → MSXML → MSDART32 → ODBC32 → SQLOLEDB → MTXDM → MSJAVA → MSOERT2. Los registros se repararon entre etapas de componentes y antes de MSOERT2. Es el orden de dependencias registrado, no una garantía para cualquier medio Me.

Las escrituras en discos invitados se realizaron con la máquina objetivo detenida. Los escritores FAT16 verificaron bytes originales, asignación, hashes nuevos y lectura posterior, conservando copias completas en las etapas de reparación registradas y archivos originales. Las dos salidas TCPIP son versiones sucesivas; utilizar la combinada final. VMM32 incorpora las tres etapas del núcleo.

Algunos instaladores de parche dependen de un PID anterior o rechazan sobrescribir una copia/salida existente. No ejecutarlos ciegamente contra una máquina activa. Comprobar hashes e intermedios, adaptar rutas/guardias a una copia nueva detenida, generar, verificar y leer de nuevo. [audit_counts.py](audit_counts.py) solo lee evidencias archivadas y escribe el inventario documental; no aplica parches.

## Validación final y límites

La comprobación de integridad registrada verificó once archivos de Windows modificados y REGFIX conservado. Se observaron escritorio normal y retorno después del reinicio con Am386DX aún configurado. Una observación de RAM de 120 segundos tomó 128 muestras; otra de 180 segundos tomó 210. Ninguna encontró un candidato MSOERT2. Otros patrones candidatos de memoria no se trataron como prueba de fallo no controlado; un muestreo sin coincidencias tampoco garantiza ausencia de cualquier excepción interna.

Quedan aplicaciones, red, Java/WMI completos y periféricos por verificar. Se distinguen el parche preventivo MSJAVA y la hipótesis de límite de página MSOERT2 de las instrucciones incompatibles capturadas. Se investigó aparte la etiqueta vacía de CPU: las claves CentralProcessor\0 de ambos invitados solo tenían Update Status en la lectura, y ambos SYSDM contienen el texto 80386. No se parchearon SYSDM.CPL ni la etiqueta del procesador.

{{HASH_TABLE}}

## Evidencias y reversión

- [Inventario de instrucciones](instruction-inventory.json), [todos los puntos](instruction-sites.csv), [registro de intentos](attempt-ledger.json) y [hashes de fuentes](source-evidence-sha256.json).
- [Manifest del instalador](../winme-386-audit/reports/installer-patch.json).
- [Manifests del sistema](../winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch).
- [Resultados reales COM](../winme-386-audit/reports/install-386-v2/boot-failure/registration-repair70/registration-results.json).
- [Verificación real de paquetes Java](../winme-386-audit/reports/install-386-v2/boot-failure/java-verification70/verification.json).
- [Validación final de arranque](../winme-386-audit/reports/install-386-v2/boot-failure/last-boot-validation.json).
- [Referencia GetWinFlags](https://github.com/wine-mirror/wine/blob/master/dlls/krnl386.exe16/krnl386.exe16.spec), [contrato DllRegisterServer](https://learn.microsoft.com/en-us/windows/win32/api/olectl/nf-olectl-dllregisterserver) y [búsqueda LoadLibraryExA](https://learn.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibraryexa).

Se conserva `winme-386-audit/vm/install-386-v2/disk.img`, SHA256 registrado `8f2fd01beb21295f399e65ae48e38994f1c5affd7c24557f241caf378a8b8a27`. La copia de diagnóstico es `vm70/Me - 386 - boot diagnosis/disk.img`. Sus copias incluyen before-runtime, before-NTKERN, before-inline, before-TCPIP, before-TCPIP-atomics, before-MSDART, before-ODBC, before-SQLOLEDB, before-MTXDM, before-RTC, before-XML-task-restore, before-MSJAVA, before-registration-shell/search-path y before-MSOERT2, además de `disk-after-com-java-success.img`. Los manifests de cada etapa conservan los nombres exactos.

Para revertir, detener la máquina y restaurar la copia completa de la etapa y, en la prueba RTC, su pareja NVR/configuración. Restaurar todo el disco devuelve también el estado anterior de instalación. Restaurar solo una DLL puede dejar registros o ajustes posteriores y no equivale a volver al checkpoint completo.

## Ensamblador original de cada punto de entrada

Este apéndice se genera a partir de bytes originales archivados o conservados explícitamente en manifests. Un asterisco indica que la escritura solo cubre parte de la codificación de esa instrucción. El salto nuevo evita sus bytes anteriores restantes. Los puentes, datos y reubicaciones se describen arriba y en los generadores.

{{SITE_TABLE}}
'''

def table(lang):
    header=['Stage','Sites','CMPXCHG','XADD','BSWAP','Changed encodings','Cases'] if lang=='en' else ['Etapa','Puntos','CMPXCHG','XADD','BSWAP','Codificaciones cambiadas','Casos']
    lines=['| '+' | '.join(header)+' |','| '+' | '.join(['---']*len(header))+' |']
    for s in j['stages']:
        t=s['unsupported_instruction_instances']
        lines.append('| '+' | '.join(map(str,[s['stage'],s['entry_patch_sites'],t.get('CMPXCHG',0),t.get('XADD',0),t.get('BSWAP',0),s['original_instruction_encodings_changed_at_entry'],s['recorded_semantic_or_api_cases'] or '—']))+' |')
    lines.append('| **Total runtime** | **73** | **41** | **16** | **15** | **155** | **74280** |')
    return '\n'.join(lines)

def site_table(lang):
    lines=['| '+('Stage | Location | Entry bytes | Original assembly' if lang=='en' else 'Etapa | Ubicación | Bytes de entrada | Ensamblador original')+' |','| --- | --- | --- | --- |']
    for r in j['sites']:
        asm='; '.join(q['mnemonic']+' '+q['operands']+(' *' if q['partial_overwrite'] else '')+(' [unchanged]' if lang=='en' else ' [sin cambios]')*(not q['encoding_changed_in_entry_range']) for q in r['instructions'])
        lines.append(f"| {r['stage']} | `{r['entry_location']}` | {r['entry_overwrite_bytes']} | `{asm}` |")
    return '\n'.join(lines)

def hashes(lang):
    data=json.loads((evidence/'patch-integrity70/integrity.json').read_text())
    lines=['## '+('Final installed file hashes' if lang=='en' else 'Hashes finales de archivos instalados'),'','| '+('File | SHA256' if lang=='en' else 'Archivo | SHA256')+' |','| --- | --- |']
    for row in data:
        assert row['match']
        lines.append(f"| `{row['path']}` | `{row['sha256']}` |")
    return '\n'.join(lines)

for lang,text in [('EN',en_me),('ES',es_me)]:
    text=text.replace('{{STAGE_TABLE}}',table(lang.lower())).replace('{{SITE_TABLE}}',site_table(lang.lower())).replace('{{HASH_TABLE}}',hashes(lang.lower()))
    save('Windows-Me-386-'+lang+'.md',text)

save('README.md',r'''
# Windows 98 and Windows Me 386 patch documentation

Documentación del trabajo hasta el 5 de octubre de 2026, primero Windows 98 y después Windows Me. Los documentos incluyen modificaciones binarias, preparación, recuperación, reparación de registros, pruebas, límites e intentos documentados. Se conservan separados los resultados de Windows 98 FE, la prueba preliminar SE y Windows Me.

Documentation of work through 5 October 2026, ordered Windows 98 first and Windows Me second. The reports include binary changes, preparation, recovery, registration repair, validation, limitations and recorded attempts. Windows 98 FE results, the preliminary SE test and Windows Me are kept distinct.

| Sistema / System | Español | English |
| --- | --- | --- |
| Windows 98 FE y experimento SE | [Informe en español](Windows-98-386-ES.md) | [English report](Windows-98-386-EN.md) |
| Windows Me | [Informe en español](Windows-Me-386-ES.md) | [English report](Windows-Me-386-EN.md) |

## Recuentos comprobados Verified counts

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
''')
from add_detection_update import main as add_detection_update
add_detection_update(d)
from add_se_update import main as add_se_update
add_se_update(d)
print('Created six bilingual reports and index, including the SE detection/ISO update.')
