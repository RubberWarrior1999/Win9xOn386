# Medios conservados y recuperación

Esta limpieza corresponde al 14 de diciembre de 2026 en Caracas. El nombre 20261215 utiliza UTC. El alcance comprende sólo los proyectos de Windows 98 FE, SE y Me de esta conversación.

Se conservan las tres ISO R6e existentes, el disco instalado FE `r10d-session/windows/fe-A3/disk.img`, el disco Me `r10e-admission/windows/me-system-12b/disk.img`, y el disco de datos compartido `r10e-admission/windows/fe-system-data-9b/disk.img` que acompaña las pruebas de Me. Este último no es otra instalación de FE. No se encontró un disco instalado de SE. Se conserva también el disquete PIT más reciente, `r10e-admission/session-9x-30min-20261212-225140/timing-decoder-cost-r1/dx4/micro.img`. Es una prueba DX4, no un disco arrancable de Windows.

Se retiran cuatro discos instalados antiguos y 78 disquetes de benchmark. `plan.json` fija rutas, tamaños y fechas. `BACKUP-VERIFIED.json` añade SHA-256 y la correspondencia con los objetos de `recovery.zip`. El contenido descomprimido de cada objeto se verifica contra su hash antes de eliminar. `DELETED.jsonl` es la autoridad sobre las eliminaciones completadas. `completed.json` registra el cierre. No se borran configuraciones, NVR, fuentes, pruebas, resultados, contraejemplos, certificados, deltas, ROM de distribución, disquetes DOS originales ni datos de otros sistemas.

## Recuperar un archivo retirado

Una segunda etapa retira también dos antiguas plantillas `diagnostic-data.img`. Su respaldo completo está en `diagnostic-recovery.zip`, con certificado `DIAGNOSTIC-BACKUP-VERIFIED.json`. El mismo restaurador selecciona el ZIP correspondiente. `completed-stage2.json` registra esos dos archivos. El total final es de 84 imágenes retiradas, incluidas cuatro grandes, 78 disquetes PIT y dos plantillas. Los cinco disquetes originales de arranque e instalación permanecen disponibles.

Desde PowerShell en `C:\Users\user\Downloads`, consultar primero la vista previa.

```powershell
python -B 386-direct-kernel-lab/cleanup-20261215-latest/cleanup.py restore --path '386-direct-kernel-lab\r10d-session\windows\me-A5\disk.img'
```

Para recuperar ese archivo, añadir `--apply`. Usar la ruta exacta que aparece en `BACKUP-VERIFIED.json` para cualquier otro disco o disquete. El restaurador valida el SHA-256 completo del ZIP y del contenido extraído, restaura la fecha y rechaza sobrescribir contenido divergente. Verificar que la VM correspondiente esté cerrada antes de restaurar. Si una restauración se interrumpe y deja un archivo incompleto, conservarlo como evidencia con otro nombre antes de repetir. No reanudar una VM con una imagen parcial. Los actos de restauración se anotan en `RESTORES.jsonl`. No ejecutar la acción `prepare` sobre el archivo ya existente ni utilizar `delete` para una nueva selección de archivos.

## Dependencias de checkpoints

Los discos retirados pueden ser bases de deltas anteriores. Se conserva exactamente su contenido en el ZIP, pero el lector histórico `DeltaView` exige la base RAW en su ruta original. Antes de leer o reconstruir un checkpoint, consultar `disk-checkpoint.json` y restaurar su `base_path` desde este archivo. Las 26 dependencias de Me-A5, las tres de `r10c-generated-code-contracts/windows/original-am386` y las cinco de `r10b-sign-hybrid-audit/windows-profiles/me-386-cirrus` se enumeran en `inventory.json`. El disco FE-A3 conservado satisface las otras 14 dependencias identificadas. Los deltas, sus certificados y las referencias Strict comprimidas permanecen en sus ubicaciones.

Un medio ausente tras esta limpieza no demuestra una regresión de Windows. Para reproducir una revisión completa también hacen falta el código, los CFG/NVR, el emulador por hash, las fuentes y las condiciones documentadas en el checkpoint correspondiente. Restaurar un disco no revierte cambios posteriores de programas de prueba. Usar una nueva identidad al iniciar otro experimento.

## Regenerar las ISO FE, SE y Me

El almacén byte a byte y el programa anterior permanecen en `386-direct-kernel-lab/recovery-20261203`. Los identificadores son `windows-98-fe-386-isa-r6e-experimental`, `windows-98-se-386-isa-r6e-experimental` y `windows-me-386-isa-r6e-experimental`.

```powershell
python -B 386-direct-kernel-lab/recovery-20261203/recover_iso.py list
python -B 386-direct-kernel-lab/recovery-20261203/recover_iso.py verify --release windows-98-fe-386-isa-r6e-experimental
python -B 386-direct-kernel-lab/recovery-20261203/recover_iso.py restore --release windows-98-fe-386-isa-r6e-experimental --output 'C:\Users\user\Downloads\386-direct-kernel-lab\FE-R6e-restored.iso'
```

Para SE y Me, cambiar el identificador y el nombre del archivo de salida. No sobrescribir la ISO conservada. Comparar el hash obtenido con su manifiesto y con `plan.json`. La reconstrucción reproduce R6e con sus limitaciones históricas. Los prototipos de la auditoría de diciembre, incluida la propuesta de reintento de NTKERN de Me, no se integran automáticamente. Esta limpieza no modifica ni promueve los contratos Performance o Strict.

## Limpiezas previas

Los objetos retirados en otras rondas continúan bajo sus propios manifiestos, entre ellos `cleanup-20261204`, `LIMPIEZA-DISCOS-20261215` y `LIMPIEZA-DISCOS-GRANDES-20261215`. No se reescriben esos informes. Los respaldos de esta ronda y los anteriores se complementan. Algunas imágenes antiguas eliminadas el 4 de diciembre sólo permiten repetir el experimento y no recuperar cada byte final. Consultar las limitaciones originales de ese informe. Los archivos incluidos en este nuevo ZIP sí tienen respaldo completo verificado.


## Balance verificado

Se retiraron 84 imágenes, 2231894016 bytes lógicos. Los respaldos ocupan 687829435 bytes. La recuperación neta estimada del espacio asignado, descontando el nuevo directorio, es 1525002240 bytes. El cambio global de espacio libre puede incluir otros proyectos. Se probó la extracción completa de un disquete a un archivo temporal, se verificó su hash y se retiró ese temporal. FINAL-REPORT.json y RESTORE-TEST.json conservan el detalle.
