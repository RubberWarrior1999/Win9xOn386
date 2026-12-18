# Windows Me: Cirrus a 8 bits, doce fases y apagado

Validación finita completada en Am386 DX-40 emulado, 32 MiB y Cirrus GD5422 ISA, 640×480×8. Siete arranques privados en esta continuación: Me2, Me3, Me4, control Me5-Cx486DLC, configuración Me6, prueba Me7 y confirmación Me8. Todos se ejecutaron sin ventanas visibles. Las ISO no se montaron ni modificaron.

## Resultado

- Dispositivo iniciado: problema 0; CM_Get_DevNode_Status y CM_Get_First_Log_Conf(BOOT_LOG_CONF) retornan 0. El handle se libera correctamente.
- Identidad Cirrus comprobada con código vivo, por huellas de al menos 32 bytes no afectados por fixups. Se distinguen inicio y fases; los contadores por fase están habilitados y sin desbordamientos.
- Doce fases completas, cero errores de API. Los 49 casos coinciden con la referencia congelada FE-A3, ignorando únicamente el UID.
- 80 superficies, 655.360 píxeles BGR comparados exactamente, cero diferencias. Controles del comparador: 0,1,0,0; estado 1.
- Apagado mediante ExitWindowsEx(EWX_SHUTDOWN), después de las pruebas. La imagen nativa de apagado seguro coincide exactamente con una referencia inspeccionada; sólo después se cierra 86Box. Esto no se deduce del retorno de quit.

| Fase | Operaciones nominales | Errores de API | Sitios Cirrus | Sitios DIBENG |
|---:|---:|---:|---:|---:|
| 1 | 60 | 0 | 41 | 20 |
| 2 | 8 | 0 | 1 | 0 |
| 3 | 8 | 0 | 1 | 0 |
| 4 | 106 | 0 | 1 | 147 |
| 5 | 12 | 0 | 13 | 0 |
| 6 | 60 | 0 | 1 | 0 |
| 7 | 20 | 0 | 824 | 137 |
| 8 | 12 | 0 | 178 | 92 |
| 9 | 49 | 0 | 1 | 86 |
| 10 | 9 | 0 | 1 | 6 |
| 11 | 16 | 0 | 17 | 32 |
| 12 | 6 | 0 | 47 | 6 |

Los conteos son ejecuciones retiradas en los sitios instrumentados; no representan cobertura completa de cada módulo. No se mide una aceleración ni se aplica una nueva optimización Windows. Es una prueba finita con shell BENCH.EXE, incluyendo Notepad y Minesweeper; no certifica estabilidad prolongada ni todos los juegos o modos de vídeo.

## Diagnóstico y cambios

El INF ya persistía, pero la copia privada seguía en VGA a 4 bpp. Faltaban la selección PnP y la lista de VDD del INI. Se repusieron `[boot] display.drv=pnpdrvr.drv` y `[386Enh] display=*vdd,*vflatd`. Esto por sí solo no solucionó el problema 23. El Cx486DLC produjo el mismo estado 0x08000621/problema 23 que el Am386.

La comparación de jerarquías activas del registro mostró que Me carecía del BootConfig del adaptador ISA que sí existía en el FE validado. El programa propio Me6 usó RegOpenKeyExA/RegQueryValueExA/RegSetValueExA/RegFlushKey para reponer 100 bytes REG_BINARY de la misma tarjeta y tres nombres de fuentes del perfil: fonts.fon=vgasys.fon, fixedfon.fon=vgafix.fon, oemfonts.fon=vgaoem.fon. Conservó la serialización 4.10, sin relabelarla comoMe. Me la aceptó por su API de recursos en el siguiente arranque. No se editaron PTE, indicadores de problema, instrucciones, offsets ni binarios de Windows. El conjunto resolvió la inicialización; BootConfig y fuentes se repusieron juntos y no se aisló cuál bastaba por separado. Esta receta es específica de esta configuración, no una configuración universal para otras tarjetas.

El código23 indica que el cargador retrasó el inicio sin anunciar después que estuviera listo; su texto tiene casos especiales para adaptadores de pantalla. Fuente primaria conservada: [Microsoft KB125174](https://mskb.pkisolutions.com/kb/125174). La selección PnP y las entradas normales del INI se describen en [KB273738](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/273/738.HTM) y [KB140441](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/140/441.HTM).

## Instrumental y evidencia anterior

Me7 ya pasó las doce fases y los píxeles. Un intento tardío de reconectar el controlador, pensado para antes de las fases, produjo un error del instrumental después de completarlas. Se conserva el error y su reconciliación independiente. Sus frecuencias por fase se invalidan: reset desactiva el contador. Me8 corrige reset+on, comprueba enabled antes y después de cada fase y confirma de nuevo la prueba completa y el apagado. El guard de reconexión ahora rechaza el caso antes de tocar unaVM que ya haya empezado las fases.

## Reproducción y conservación

Desde `C:\Users\user\Downloads\386-direct-kernel-lab\r10e-admission`, con Python y los ejecutables/ROM ya conservados, elegir un nombre de caso que todavía no exista. La siguiente receta reutiliza la única imagenMe cerrada, preservando primero un delta de 64 KiB con reconstrucción y hashes verificados; no crea otra imagen completa. La configuración deMe8 ya está reparada y la ejecución gráfica sólo usa consultas y cargas de prueba.

```powershell
python -B -X utf8 source/build_pixels_guest.py --mode8 --cm-probe
python -B -X utf8 source/reuse_private.py me-graphics-8 me-graphics-9 guest-expanded-pixels
python -B -X utf8 source/run_me_graphics.py me-graphics-9
python -B -X utf8 source/analyze_me_graphics.py me-graphics-9
```

La aceptación se reproduce mediante las condiciones de `source/finalize_me_validation.py`, ajustando explícitamente su caso. Los estados anteriores se inspeccionan con `source/checkpoint_view.py` sin regenerar imágenes. Para una regresión se conserva el estado anterior a cada cambio en sus packs y manifiestos de delta; cualquier restauración debe comprobar base, pack, bloques y SHA final y utilizar una copia privada cerrada. No se restauró ninguna imagen histórica ni se regeneró una ISO durante esta continuación. Las recetas de las ISO R6e permanecen en la documentación previa; esta reparación de la configuración de pruebas no modifica sus constructores.

## Almacenamiento

Espacio libre del SSD: 83.554 GB al inicio de R10e, 155.316 GB en la muestra final. Máximo muestreado del proyecto: 1.106 GB; crecimiento neto máximo: 1.106 GB. Esta continuación añadió 8.86 MB. Los otros proyectos también afectan el espacio libre global.

Se mantiene una sola imagen privada actual deMe y la deFE previamente existente. Los mayores archivos son esas dos imágenes reutilizadas y el observador ya conservado; el detalle de bytes asignados está en el informe de almacenamiento. No se descargaron medios ni se crearon capturas extensas deRAM.

## Evidencia

[Final acceptance / aceptación final](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-graphics-8/validation-final.json)

[Exact pixel and49-case analysis / análisis gráfico](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-graphics-8/graphics-analysis.json)

[Native resource restoration / reparación nativa](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/Me-native-resource-restore.json)

[FE/Me configuration comparison / comparación](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/Me-FE-display-profile-comparison.json)

[Case7 reconciliation / reconciliación](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-graphics-7/validation-reconciled.json)

[Storage / almacenamiento](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/Me-Cirrus-validation-storage.json)

[Protected references / referencias protegidas](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/reference-preservation.json)
