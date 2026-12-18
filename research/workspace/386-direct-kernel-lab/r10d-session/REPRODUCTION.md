# Reproducción de R10d con almacenamiento limitado

Raíz: C:\Users\user\Downloads\386-direct-kernel-lab\r10d-session. Todos los scripts usan herramientas/dependencias locales ya conservadas. No hay paso de descarga. Use Python con `-B -X utf8` para no crear cachés en referencias históricas. No ejecute un generador sobre rutas de releases, referencias o una ejecución finalizada.

## Verificación sin VM ni imágenes nuevas

En PowerShell:

```powershell
python -B -X utf8 'C:\Users\user\Downloads\386-direct-kernel-lab\r10d-session\source\replay_smt.py'
python -B -X utf8 'C:\Users\user\Downloads\386-direct-kernel-lab\r10d-session\source\qualify_code_cached.py' fe-A3
python -B -X utf8 'C:\Users\user\Downloads\386-direct-kernel-lab\r10d-session\source\verify_preservation.py'
python -B -X utf8 'C:\Users\user\Downloads\386-direct-kernel-lab\r10d-session\source\check_resource_policy.py'
```

El primer comando lee proof-inventory.json, comprueba los SHA y reproduce los resultados, conservando SAT negativos. Los otros controles escriben sólo pequeños informes propios; para una reproducción publicada independiente, copie los scripts/JSON necesarios a una carpeta nueva y cambie la raíz de salida, conservando las referencias de entrada por hash. No vuelva a ejecutar `replay_smt.py --record` sobre el inventario publicado.

Los modelos locales se implementan en source/model_review.py y las familias de cadenas en source/string_contracts.py. Su ejecución principal regenera informes de investigación: use salida independiente si quiere repetirla después de congelar este checkpoint. Z3 y las dependencias se leen de los directorios conservados del laboratorio. Los 377 archivos locales y las consultas externas compartidas tienen sus alcances en los manifiestos; la igualdad de una consulta no sustituye alcance, entradas o concurrencia.

## Contenido comprimido y checkpoints actuales

source/object_store.py ofrece `read_object(case,index,kind)` y source/cached_evidence.py un lector de una pasada. objects-content.json relaciona cada objeto/bitmap con el SHA-256 de un flujo en content/objects.zlibpack. Cada lectura descomprime y verifica longitud/hash; no es necesario volver a crear todos los .bin.

Los discos privados actuales son windows/fe-A3/disk.img y windows/me-A5/disk.img. No son maestros. Todos los estados R10d finalizados poseen disk-checkpoint.json y disk-checkpoint.zlibdelta. El delta usa bloques64 KiB, offset de imagen, offset/longitud del flujo y SHA por bloque. Para reconstruir **sólo un checkpoint actual de R10d** cuando sea necesario:

1. Verifique el hash y tamaño del base_path de su JSON; abra esa base sólo para lectura.
2. Compruebe espacio previsto y presupuesto; prefiera reutilizar un disco privado cerrado cuyo estado anterior esté verificado. No copie múltiples discos completos.
3. Para cada bloque, lea la base y sustituya sólo los bloques indicados por el flujo zlib validado. Escriba en un destino privado distinto de la base.
4. Compruebe SHA completo contra target_sha256 y cada bloque antes de arrancar.
5. El NVRAM y 86box.cfg de cada caso están conservados. Los estados Me anteriores son importantes: Me-A5 contiene el último intento fallido, no es una demostración Cirrus funcional.

No se ejecutó una restauración durante esta sesión. No aplique este procedimiento para recrear discos históricos eliminados: la restricción del usuario continúa vigente. Las referencias Strict comprimidas se verifican en streaming, sin escribir sus imágenes descomprimidas.

## Repetición temporal y funcional

Las ROM yprotocol.json aceptados están en timing-common-caller-r2/<CPU>; sus resultados incluyen todos los ticks, UID, native-state controls y rangos. CPU:386, dx2, dx4, am5x86, am5x86_160. source/common_caller_timing.py exige carpeta nueva; no sobrescriba los resultados existentes. Para repetir, designe una salida privada nueva, conserve versiones de herramientas y deje misma frecuencia, RAM, intérprete, alineación, semillas, llamador y orden. El guard de recursos debe aprobar antes de construir la pequeña ROM. No abra ventana; use lanzamiento offscreen y prioridad baja como en el script. La ROM se carga desde su micro.img retenida; no necesita un disco Windows.

La ROM de fallos aceptada está en fault-boundary-r3/386 y/dx2; las r1/r2 permanecen como resultados negativos del instrumental. No sustituya r3 por ellas ni compare muestras de protocolos distintos como si fueran idénticas.

Los invitados gráficos se construyen desde source/build_expanded_guest.py y source/build_pixel_guest.py; la variante de comparación exacta es guest-expanded-pixels. La preparación y ejecución están en prepare_trial.py, reuse_trial.py y controls-lifetime.py. Los tags se usan una sola vez, con freshUID y snapshot previo; no basta editar run-started.json para repetir una ejecución. Configure una carpeta nueva y un tag nuevo autorizado, reutilizando sólo una copia privada exclusiva y conservando antes su delta. Máximo1 Windows VM. El guard exige profundidad real8 bpp para Cirrus; no desactívelo para forzar Me.

El observador v3 está en emulator-v3; su build.json fija el SHA. Los DLL Qt compartidos están en emulator/app, con PATH/QT_PLUGIN_PATH definidos por el lanzador. source/build_observer.py construye revisiones privadas v1/v2/v3 y no debe escribir sobre el 86Box maestro. Los fallos iniciales por plugins, la corrección lazyflags y los límites de observación están documentados en REPORT-ES.md. No se cambió el CPU core para obtener resultados favorables.

## ISO, CAB y regresiones

R10d no añade un constructor de ISO ni una nueva release; las ISO activas R6e no recibieron estas superoptimizaciones. source/verify_preservation.py comprueba sus SHA. La documentación y recuperación anteriores del laboratorio permanecen en recovery-20261203 y r6; no se ejecutan aquí para regenerar medios históricos. Las tres elecciones stock DIBENG se auditan en stock-NE-constructor-audit.json, con los offsets en arithmetic-sites-three-systems.json.

Una futura integración debe tener carpeta/perfil propio, contratos cerrados, una sola transformación, A/A yA/B, validación de cadenas CAB y extracción completa, instalación/arranque/estabilidad y mejora reproducible antes de promover otra ISO. No mezcle los 1.580 bytes de cola, 58.784 de fastload, 251.072 de archivo, 609 protegidos y 1.214 potenciales dinámicos como si fueran un único espacio libre. No descargue medios ni reconstruya ISO por el solo hecho de repetir demostraciones SMT.

## Fallos conocidos y conservación

Me-A2/A5: class installer error 2. Me-A3: OpenDevRegKey error 13. Me-A4: creación de clave y sección INF correctas, modo efectivo todavía4 bpp. Se preservan deltas y logs. SE carece de disco instalado; no se sustituyen sus pruebas por FE. Los timeouts del instrumental no son fallos de Windows por sí solos.

Los límites10/25/35 GB y el presupuesto5 GB están en source/resources.py y sus diez controles. Consulte storage-summary.json antes de una imagen o captura. No hay ZIP con discos/capturas duplicadas. Los archivos mayores y el pico muestreado están registrados; el espacio libre global también cambia por otros proyectos.
