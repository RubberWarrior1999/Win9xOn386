# FPS de Street Chaves en Am386 DX-40

UTC: 2026-12-10T01:17:34.832231+00:00

El campo entero original que alimenta «FPS=» registró [1]. La tasa sin redondear del mismo contador fue **0.710003 por segundo**, con un intervalo observado de 0.630120 a 0.740192. Se aceptaron 9 ventanas de combate posteriores a la transición: 9 llamadas y 12676 ms del reloj nativo. El promedio pondera por la duración de cada ventana.

Configuración: 86Box7.0, Am386 DX-40, coprocesador387,32MB, Cirrus GD5422 ISA, escritorio640×480×8 y juego en ventana400×300. Chaves.exe conserva su hash original. El contador mide despachos de TDXTimer por winmm.timeGetTime; no es una medición independiente de fotogramas presentados. Los tiempos de espera del controlador y la velocidad real del anfitrión no se convierten en FPS del invitado. Quake no se probó.

Se leyó el campo TDXTimer+28h después de demostrar que +40h coincidía con el tick del productor. El código original en446B06 conserva EAX=recuento×1000, EBP=intervalo, EBX=tick y ESI=temporizador;446B1B publica el resultado de x87 FISTP. Se verificaron bytes originales, contexto Ring3/USE32, identidad FS/CR3, Sender, VMT, base DS y accesos originales completados, permisos PDE/PTE, actualización terminada y ausencia de registros descartados. Las lecturas con PDE no presente quedaron pendientes, sin reparar páginas ni convertirlas en fallos de Windows; se conserva FPS-read-pending.json. Las lecturas fueron físicas y de sólo lectura bajo el CR3 capturado, sin llamadas al invitado, trampas de depuración, reparaciones de páginas ni modificaciones del juego. Se descartó la primera publicación después de entrar en combate y se exigieron ventanas consecutivas.

| # | Counter | Count | Window (ms) | Count/s |
|---|---:|---:|---:|---:|
| 1 | 1 | 1 | 1364 | 0.733138 |
| 2 | 1 | 1 | 1386 | 0.721501 |
| 3 | 1 | 1 | 1351 | 0.740192 |
| 4 | 1 | 1 | 1363 | 0.733676 |
| 5 | 1 | 1 | 1435 | 0.696864 |
| 6 | 1 | 1 | 1361 | 0.734754 |
| 7 | 1 | 1 | 1587 | 0.630120 |
| 8 | 1 | 1 | 1415 | 0.706714 |
| 9 | 1 | 1 | 1414 | 0.707214 |

Como suplemento separado, los registros cerrados de Me10 permitieron reconstruir 94 ventanas antiguas: 0.713684/s. El campo entero no había sido capturado en ese caso. No se mezclan esas muestras con las nuevas ni se presenta la comparación como un A/B de imágenes iniciales idénticas.

El controlador inicial emitió la orden no admitida ml off a0ms; la siguiente versión omitía la puerta w9f_enabled. Se preservan ambos defectos y sus períodos sin observación, que no son fallos de Windows ni pruebas de ausencia de ejecución. Se conservó la misma VM21536; sólo se sustituyó el controlador y se verificó el auxiliar con UID nuevo y las fases nativas ya completadas. No se reinició Windows ni se volvió a lanzar el juego para esas recuperaciones.

Esc cerró el juego con código0; el auxiliar registró cero errores y Windows completó el apagado nativo. La única VM y su controlador quedaron cerrados. Los dos discos privados tienen certificados de delta y reconstrucción completa byte a byte, sin nuevas copias RAW. Las ISO, las referencias Strict y los discos maestros pasaron la auditoría final. Cero optimizaciones nuevas de Windows se integraron.

SSD libre inicial 350187106304 bytes; final 344067244032; mínimo muestreado 344067244032. Crecimiento neto de Me11 42512384 bytes; máximo total del proyecto muestreado 1906311168. Los archivos mayores y sus rutas están en Me11-storage-final.json; el par RAW es reutilizado. Los cambios del almacenamiento compartido de otros proyectos no se atribuyen a esta prueba.

Evidencia: Me11-FPS-analysis-final.json, Me11-FPS-windows.csv, Me11-counter-static-contract.json, Me11-final-native-journal.json y Me11-checkpoint-05-final.json. Los datos sin redondear y las capturas originales quedan separados de las estimaciones teóricas de ciclos del proyecto. Las ISO no se reconstruyeron y las pruebas fueron sin ventanas visibles.
