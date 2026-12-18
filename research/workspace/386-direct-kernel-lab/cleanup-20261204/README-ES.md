# Limpieza de imágenes: 4 de diciembre de 2026

Se eliminaron **114 imágenes antiguas**, que ocupaban 34,950,610,944 bytes (32.55 GiB lógicos). Se conservaron las tres ISO R6e, un disco instalado por cada sistema disponible (FE y Me) y el disquete de pruebas ROM más reciente. No había un disco instalado de SE. Las dos referencias estrictas se preservaron comprimidas: 328.06 MiB, con SHA-256 de su contenido descomprimido comprobado antes y después de la limpieza.

El espacio libre observado aumentó 39.19 GiB durante la eliminación; esa cifra puede incluir actividad ajena y no resta los archivos de recuperación creados antes. Los GiB lógicos eliminados y el tamaño de recuperación se detallan por separado para evitar confundirlos.

## Medios conservados

| Image | Bytes | SHA-256 |
|---|---:|---|
| [disk.img](C:/Users/user/Downloads/386-direct-kernel-lab/r10b-sign-hybrid-audit/generated-block-retired/original-am386/disk.img) | 528482304 | `61d3b5fb68b41c96e3ccfa76deaf8481e40007b591bf92ff9a4825e46d070752` |
| [micro.img](C:/Users/user/Downloads/386-direct-kernel-lab/r10b-sign-hybrid-audit/recipe-superopt/whole-kernel-fault-r3/386/micro.img) | 1474560 | `40752924ba3465f79ba1d65e2d922d94804e289a8383bed9831ee3155dc711e1` |
| [disk.img](C:/Users/user/Downloads/386-direct-kernel-lab/r10b-sign-hybrid-audit/windows-profiles/me-386-cirrus/disk.img) | 528482304 | `ec705f9b7c53ed01ee07a550c024304f69fd128cdf26c7dea3fb3d71760f794b` |
| [Windows Me - 386 ISA R6e experimental.iso](C:/Users/user/Downloads/Windows Me - 386 ISA R6e experimental.iso) | 454100992 | `d92eb9a60aa11140f16fd867077fddc70ad9d44d5a3fad2028710eba3aa33b3a` |
| [Windows 98 SE - 386 ISA R6e experimental.iso](C:/Users/user/Downloads/Windows 98 SE - 386 ISA R6e experimental.iso) | 661391360 | `8aa173fea20f572198c4a3fbec4f28cfe8abd12f8aee724b7653821349c1a52d` |
| [Windows 98 FE - 386 ISA R6e experimental.iso](C:/Users/user/Downloads/Windows 98 FE - 386 ISA R6e experimental.iso) | 658147328 | `6f0df62cde3bde0ad134bb4248d5696dae7861a466736fbbc11eaf2c23eeded1` |

Las ISO ya eran las versiones más recientes: no había otra ISO del proyecto que eliminar. FE conserva la última prueba `generated-block-retired/original-am386`, que completó ocho fases. Me conserva `windows-profiles/me-386-cirrus`, la copia diagnóstica de modificación más reciente; no se declara validada su carga gráfica ni se convierte por ello en una versión estable. El disquete conservado es `recipe-superopt/whole-kernel-fault-r3/386/micro.img`.

## Recuperar las referencias estrictas

Desde PowerShell, usando la carpeta del proyecto:

```powershell
python "C:\Users\user\Downloads\386-direct-kernel-lab\cleanup-20261204\recover_media.py" verify
python "C:\Users\user\Downloads\386-direct-kernel-lab\cleanup-20261204\recover_media.py" restore-strict --system 98fe
python "C:\Users\user\Downloads\386-direct-kernel-lab\cleanup-20261204\recover_media.py" restore-strict --system me
```

Cada comando de restauración recrea el `disk.img` en su ruta original, comprueba tamaño y SHA-256 y rechaza sobrescribir un archivo existente. `--output` permite elegir una ruta nueva dentro del proyecto. Sólo se necesitan Python estándar y las dos imágenes `.img.gz` del directorio `strict-reference-recovery`; no se necesita Google Drive.

Las rutas originales restaurables son:

- `C:\Users\user\Downloads\386-direct-kernel-lab\r6\bench\98fe-glustrict-1\disk.img` — SHA-256 `4ea6f3c13a1471c41c23e7251fab136c7f818286130d52ceafb0821def486eaa`.
- `C:\Users\user\Downloads\386-direct-kernel-lab\r6\bench\me-glustrict-1\disk.img` — SHA-256 `197984f9e1670e8771fc61397828e0a669f14b91a25509995f48292a484e7ad4`.

## Regenerar las ISO

El almacén byte a byte, los manifiestos, los payloads y los scripts de `recovery-20261203` se conservaron. Ejemplos:

```powershell
python "C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\recover_iso.py" list
python "C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\recover_iso.py" verify --release windows-98-fe-386-isa-r6e-experimental
python "C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\recover_iso.py" restore --release windows-98-fe-386-isa-r6e-experimental --output "C:\Users\user\Downloads\386-direct-kernel-lab\FE-R6e-restored.iso"
```

Los otros identificadores son `windows-98-se-386-isa-r6e-experimental` y `windows-me-386-isa-r6e-experimental`. La salida debe ser un archivo nuevo; se rechaza sobrescribir la ISO activa. Se reconstruye R6e exactamente, incluidas sus limitaciones históricas: no se incorporan automáticamente los prototipos nuevos de DIBENG ni las reparaciones privadas posteriores. Para SE habrá que instalar desde su ISO si se necesita volver a perfilar Windows; no existe un disco instalado recuperable.

## Repetir las pruebas

```powershell
python "C:\Users\user\Downloads\386-direct-kernel-lab\cleanup-20261204\recover_media.py" clone-latest --system 98fe --output "C:\Users\user\Downloads\386-direct-kernel-lab\new-fe-trial"
```

Puede usarse `--system me` con otra carpeta nueva. El clon incluye disco, configuración y NVR. Es una instantánea diagnóstica, no una ejecución firmada nueva. Antes de medir, se debe preparar otro identificador, sello de ejecución, buzón, contadores y un emulador privado compatible. Los scripts originales de preparación/controlador y sus `.py`, ensamblador, ROM, binarios de benchmark, CFG y NVR se conservaron; no se ejecutaron de nuevo durante la limpieza.

Los discos borrados que contenían cambios realizados durante una ejecución no pueden reconstruirse byte a byte sólo a partir de sus registros. Los manifiestos y fuentes permiten repetir el experimento con un caso nuevo; únicamente las referencias estrictas y las ISO tienen recuperación byte a byte garantizada. Los generadores antiguos pueden rechazar carpetas existentes o depender de un disco semilla ya borrado: primero restaure la referencia estricta o cree un clon nuevo y adapte la copia privada del preparador a esa semilla. No sobrescriba los ensayos históricos.

Los resultados, capturas, trazas, hashes, SMT, catálogos y archivos fuente se conservaron. Los análisis de gabinete siguen funcionando con esas evidencias. Los scripts que releen el FAT de todos los discos históricos, como `merge_recipe_profiles.py`, requieren regenerar ensayos o trabajar con `matrix-report.bin` y los JSON ya extraídos; no se deben interpretar sus errores de archivo ausente como una regresión de Windows.

## Registro y comprobaciones

[Deleted files](deleted-images.csv), [exact deletion results](deletion-results.json), [cleanup plan](cleanup-plan.json), [post-cleanup verification](cleanup-report.json), [strict recovery manifest](strict-reference-recovery/manifest.json).

Los informes de preservación anteriores describen el estado anterior a esta limpieza. Sus hashes siguen siendo válidos para el contenido archivado, pero sus dos rutas estrictas ya no existen hasta restaurarlas. El estado actual y las ubicaciones de recuperación están en este registro. No se tocaron los proyectos NT4, Windows 2000, XP, Server 2003, Vista ni otros archivos de Descargas.
