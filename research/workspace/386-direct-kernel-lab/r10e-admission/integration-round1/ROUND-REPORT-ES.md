# Windows 9x R10e — informe de progreso, ronda 1

UTC: 2026-12-07T00:05:12.858237+00:00

**R10e sigue abierto. Primera optimización aún no admitida: 0 integradas. Las tres ISO R6e, Strict y discos congelados permanecen intactos.**

En este informe, «original» significa la referencia previa de esta investigación, que ya conserva los parches de compatibilidad anteriores. No significa una instalación Microsoft sin modificar. Sólo se cuentan modificaciones nuevas de esta ronda.

## 1. ¿Se cerraron las obligaciones de DIBENG 09C3?

No. Se reutilizaron las pruebas Z3 y los análisis de fixups/entradas. Se excluyó la lectura CS:D36 por su rango D09..D89 y se verificaron los descriptores en 105 ventanas reales. Permanecen tres contratos: lectores/copias mediante alias de código; invariante de escritores indirectos/callbacks de los slots 57h/59h/5Dh; aplicabilidad real de la recuperación de FE con los PC de memoria trasladados. La ausencia de fallos observados no cierra esos contratos.

## 2. ¿Se instaló la variante de 25 bytes?

No. Los candidatos FE/SE y Me permanecen en staging. Los módulos cargados en las pruebas fueron los originales. No hubo integración experimental ni promoción de ISO.

## 3. ¿Qué rendimiento produjo dentro de Windows?

No existe una mejora A/B medida. Dos ejecuciones A/A de FE completaron las doce fases, 216 movimientos de cursor y tres ventanas válidas. Las 105 ventanas locales coinciden exactamente: 48 entradas con multiplicación y 57 que la omiten. Los costes locales originales son 48/52 ciclos en la ruta negativa y 58/62 en la ruta que omite IMUL, según la salida. En las funciones contenedoras coinciden 88/105 mediciones; 17 varían, con diferencias de −14.001 a 24.345 ciclos. Son contadores del modelo de 86Box dentro de Windows, no tiempo real ni ciclos medidos de hardware.

## 4. ¿Se vinculó el observador a Me?

Sí, para la campaña finita registrada. Las huellas del KRNL386 instalado vincularon los selectores reales 014F/0157, en lugar de asumir 013F/0147 de FE. Se capturaron 576 objetos, 307 hashes de contenido distintos, 2.393.673 instrucciones retiradas, 25.902 abortadas y 2.419.575 prefetched: la contabilidad reconcilia exactamente. Hubo 3.547 copias y 1.196 copias de recetas; cero discrepancias de bytes de fetch y cero fallos de huella del puente DIB5:00E5. Los 25.902 #PF regresaron al reintento sin diferencias GPR ni flags aritméticos definidos/DF. Los cambios legítimos de bases DS/ES de VFLATD se distinguen de corrupción. Los 307 hashes no son una métrica de CFG normalizados comparable directamente con los 177 históricos de FE.

## 5. ¿Qué contratos de VFLATD quedaron completamente cerrados?

Sólo el alcance acotado existente: identidad de los dos objetos extraídos del VMM32 instalado de FE y reproducción de tres rutas conservadas de la especialización original de 64 KiB. No se certificaron todos los llamadores, aliases, reentradas, fallos del VMM, dispositivos ni tamaños. Los 13 bytes quitados y 15 insertados descritos por el constructor son comportamiento original de Windows; no son ahorro de nuestro parche. El #PF de Me sobre RAM ordinaria (CR2=80266840h) no queda automáticamente cubierto por la prueba bancaria de FE.

## 6. ¿Se admitió una transformación DF=0?

No. Se priorizaron como máximo tres sitios ya existentes: P5 objeto 298:0979 (236 inicios, emisor DIB5:3376), P3 objeto 184:0972 (128; recetas 90D0/948E) y P1 objeto 85:097A (128; emisor todavía sin vincular). Cada uno recuperaría cinco bytes si se admite. Las pruebas locales y los 110 sitios con DF=0/entradas directas en CFG registrados se conservaron sin repetirlos. Faltan publicación, aliasación posterior, entradas indirectas, observadores, recuperación bancaria y coste/amortización.

## 7. ¿Se integró una optimización del generador?

No. La nueva vinculación de Me es instrumental y de observación. No se alteraron plantillas, recetas ni bloques generados. Las garantías globales de vida/aliasación de Object 19 siguen abiertas.

## 8. ¿Funcionó Me con Explorer y Cirrus?

Parcialmente validado. Con Explorer como shell se observaron escritorio, iconos y barra de tareas a 640×480×8; se ejercitaron Notepad con texto, Minesweeper, movimiento/desplazamiento/redibujado de ventanas, cursor y almacenamiento. El menú Inicio se confirmó visualmente en Explorer2/arranque1 y en Explorer3. Explorer3 vinculó exactamente R10EU4, sus tres elementos y los tres archivos persistidos, con cero errores nativos. Sin embargo, la captura muestra la zona de contenido blanca: no se validaron iconos/nombres dibujados ni estabilidad prolongada.

## 9. ¿Se verificaron apagado, reinicio y persistencia?

Sí, dentro de las pruebas finitas. Explorer1 y Explorer2 realizaron cada uno dos arranques mediante ExitWindowsEx(EWX_REBOOT), sin reset del host; verificaron íntegramente 16.384 bytes con firma única después del reinicio y terminaron con apagado nativo. Explorer3 y FE-DX1 también se apagaron de forma nativa. La captura segura de apagado debe coincidir con una referencia previamente inspeccionada antes de cerrar 86Box. No queda ninguna VM de esta ronda activa.

## 10. ¿Qué DirectX está disponible en FE y Me?

FE tiene DDRAW/DSOUND/DINPUT 4.5.1.1998. Me tiene DDRAW 4.7.0.700 y DSOUND/DINPUT 4.7.1.3000. No se infiere una capacidad por el número de versión: DirectDrawCreate devolvió S_OK en selección predeterminada/hardware/emulación; QueryInterface del IID real de IDirectDraw4 devolvió E_NOINTERFACE (80004002h) en FE y S_OK en Me. Cada sistema completó 24 blits en memoria de sistema, verificó 6.456 píxeles con cero bytes diferentes y 256 entradas de paleta. No todas las combinaciones solicitadas de superficie fueron soportadas. DirectInput 0500h y dispositivo/capacidades de teclado funcionaron. DirectSoundCreate devolvió E_FAIL (80004005h) con sonido deshabilitado; audio no validado y causalidad exclusiva no demostrada. Me Explorer2 confirmó dos rellenos contrastantes de superficie primaria en un píxel muestreado; no equivale a FPS ni a validar toda la presentación.

## 11. ¿Se ejecutó Street Chaves?

No en estas pruebas Win9x. Se verificaron los 355 archivos locales (50.116.403 bytes) y se aisló la comprobación de IDirectDraw4 asociada al mensaje “Necessary since DirectX 6” a partir del análisis separado de NT4. La sonda nativa del mismo IID falla en FE y funciona en Me. Esto favorece investigar Me, pero no demuestra lanzamiento, partida, audio, FPS ni compatibilidad del juego. No se falsearon capacidades ni se modificó el juego.

## 12. ¿Qué optimizaciones independientes se identificaron?

En Windows no se admitió ninguna nueva. Se redujo el coste del escáner de almacenamiento del host almacenando en caché la geometría de clúster por volumen; se comprobó igualdad de asignación en seis archivos reales y se mantienen consultas vivas de espacio libre y los límites. No se atribuye ahorro a Windows. Se corrigió además la exportación futura de trazas del manejador, sin modificar el controlador usado en Me9 ni repetir la VM. No se importó el despachador #UD de XP ni sus contratos.

## 13. ¿Cuántas modificaciones se integraron realmente?

Cero optimizaciones nuevas en binarios de Windows; cero cambios de ISO; cero trampolines eliminados, auxiliares reintegrados o bytes persistentes certificados reutilizados. Se prepararon EXE de diagnóstico, observadores nativos y configuración privada de shell/autoarranque. Se mantienen las rutas originales de CPU porque no se instaló el candidato. No se cuenta como parche la reparación Cirrus anterior ni la instrumentación.

## 14. ¿Cuánto almacenamiento adicional se consumió?

Los valores exactos de espacio inicial/final, crecimiento, máximo observado y archivos grandes figuran al final de este informe y en FINAL-STORAGE.json. Se conserva una sola imagen raw privada actual por sistema, checkpoints de 64 KiB comprimidos y CAS. No se crearon ISO, discos históricos, medios nuevos ni máquinas QEMU. El gran aumento del espacio libre global procede de otros proyectos; no se atribuye a una limpieza de esta ronda.

## Bytes y obligaciones del candidato

| Site | Original | Staged alternative |
|---|---|---|
| DIBENG1:09C1 | `EB 07` → 09CA | `EB 05` → 09C8 |
| DIBENG1:09C3..09DB | `F7D86BC00603F080C2228B876E003E8B8E68002BC1B5307C11` | `6BC0FA03F080C2228B876E003E8B8E68002BC1B5300F8C1100` |
| MOV AX,DS:[BX+6E] | 09CD | 09CB |
| MOV CX,DS:[BP+68] | 09D1 | 09CF |
| JL | 09DA: `7C11` | 09D8: `0F8C1100` |
| exits | 09DC / 09ED | 09DC / 09ED |


La fusión NEG AX + IMUL AX,AX,6 → IMUL AX,AX,−6 conserva la relación módulo 2^16. Las pruebas offline existentes comprueban registros/flags finales y ambos contextos modelados de fallo de operandos. Se recuperan dos bytes aritméticos y se usan en el Jcc: no quedan bytes libres, NOP nuevos, auxiliares ni crecimiento. No se reprodujeron las fronteras TF/#DB originales; el perfil Performance admite esa diferencia, pero no diferencias funcionales de recuperación. La prueba histórica de misma página CS se limita ahora explícitamente a los 105 contextos observados, no a todos los cargadores posibles.

## Costes: manual, ROM e invitado

El manual 80386 da 13→11 ciclos para la aritmética NEG/IMUL/ADD; es una estimación teórica, no una medida de Am386 físico. El intérprete local declara 14 ciclos para esa forma IMUL registro. ROM USE16 con PIT, mismo llamador/dirección y controles A/A+ABBA: ruta negativa aproximadamente +2 ciclos ahorrados en Am386 y +1 en DX2, en ambas salidas. Entrada que evita IMUL: DX2 sin diferencia en ambas salidas; Am386 con salto tomado aproximadamente cero. Am386 con salto no tomado: A/A cero, u1 cero, u4 −0,491071 y u16 −0,126860 ciclos/operación; escala como aproximadamente dos ciclos por bucle exterior. Se conserva como regresión acotada observada, no se descarta como ruido ni se extrapola a Windows. No se hicieron medidas nuevas de DX4/Am5x86 en esta ronda. Las variantes compacta ×−6 y rápida ADD+LEA anteriores siguen en el frente de Pareto.

## Frecuencias, fallos y resultados negativos

Las fases 7/8 de Me8 explican 1.002/1.126 ejecuciones de sitios Cirrus (~89 %): Notepad/scroll y Minesweeper concentran BITBLT, REALIZEOBJECT y OUTPUT. Es cobertura de sitios instrumentados, no del controlador completo; 09C3=0 en esa carga no demuestra inalcanzabilidad. Me9 distingue #PF con errores 4:12.842, 5:12.843, 6:145 y 7:72. Se conservaron eventos de origen/regreso, pero faltó exportar los payloads de 29/29/723/29 instrucciones del manejador; no se afirma disponer de ellos. run_me_binding_v2.py prepara la exportación acotada de futuras pruebas. Sus regresiones verifican lotes 0/1/65/129, gzip, forma de 64 DWORD y rechazo de registros ausentes; son pruebas de transporte sintéticas, no pruebas de Windows.

Explorer1 tuvo una secuencia Win+R no planificada durante la fase 3: se conserva como factor de confusión, sin atribuirle rendimiento. Explorer2 contó por error la ventana WINDOWS (219 elementos) como la carpeta de prueba en el primer arranque; el segundo contó tres pero no vinculó el título. Esas pruebas de identidad quedan invalidadas. Su detector de menú generó un error nativo por arranque y se conserva: la captura del primero muestra el menú, la del segundo no. Un certificado prematuro del segundo se marcó `.invalid-assumption.json` y se sustituyó por la observación correcta. Explorer3 corrige la identidad y confirma Inicio, pero conserva el problema de pintura blanca como pendiente.

## Conservación, reproducción y próximo paso

La auditoría de conservación verificó 15 archivos protegidos, dos streams Strict y dos discos congelados. Los binarios originales, negativos y checkpoints permanecen. Una sola VM y un solo controlador TCP por prueba; todas las ventanas fueron invisibles. No se reabrieron ni alteraron proyectos WinPOPBit/QEMU archivados. La configuración Cirrus sigue siendo específica de GD5422 ISA/640×480×8, no un arreglo universal.

Disco FE actual: `windows/fe-r10e-dx1/disk.img`, cerrado, con shell diagnóstico. Me actual: `windows/me-explorer-3/disk.img`, cerrado, Explorer y diagnóstico autoarrancable. No arrancar otra vez con la firma ya completada: preparar un UID nuevo. Los INI anteriores están guardados como `.before.zlib` en cada caso. Me8 y todos los estados previos son checkpoints lógicos de 64 KiB; leer con `source/checkpoint_view.py`, sin reconstruir discos completos. `checkpoint_final.py` verificó reconstrucción byte a byte y mantuvo ambos raw actuales. No ejecutar constructores de ISO: el candidato no está admitido. La receta offline conserva originals+hashes, `prove_compact_block.py`, `audit_compact_block_entries.py` y `build_compact_staging.py`; regenerar staging no es autorización para integrarlo.

La siguiente decisión de 09C3 depende de tres contratos específicos, no del contrato global de VFLATD. Los contextos de los tres consumidores locales (06E6 ES:SI, 0932 FS:ESI, 0D4B FS:SI) se conservaron; que no lleven CS no excluye aliases. Si no se cierran, debe quedar bloqueado y continuar uno de los tres DF=0 ya priorizados, sin ampliar el catálogo. La exploración de archivos necesita una prueba de pintura diferida/visibilidad de controles. Street Chaves sigue pendiente de prueba real y entorno de audio. SE conserva staging y su ISO, sin instalación ni validación funcional nueva.

## Evidencia principal

- [DIBENG admission](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/DIBENG-admission-obligations.json)
- [Local consumers](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/DIBENG-local-consumer-contexts.json)
- [FE A/A](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/FE-AA-measurement.json)
- [Me generated observer](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/Me-generated-code-validation.json)
- [Me hot routes](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/Me8-hot-routes.json)
- [DF=0 priorities](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/three-DF0-priorities.json)
- [Exact folder](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/Me-exact-folder-validation.json)
- [FE DirectX](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/FE-native-DirectX-validation.json)
- [Installed DirectX files](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/installed-DirectX-components.json)
- [Street files](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/StreetChaves-local-verification.json)
- [Future handler export](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/handler-export-revision.json)
- [Handler export regression](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/handler-export-regression.json)
- [Me Explorer1](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-explorer-1/native-analysis.json)
- [Me Explorer2](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-explorer-2/native-analysis.json)
- [Protected references](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/reference-preservation.json)

## Almacenamiento medido

| Metric | Bytes |
|---|---:|
| SSD free, round initial | 149,882,834,944 |
| SSD free, final sample | 377,310,007,296 |
| R10e initial allocation | 32,768 |
| R10e round initial allocation | 1,106,280,448 |
| R10e final allocation | 1,250,754,560 |
| Round net growth | 144,474,112 |
| R10e net growth | 1,250,721,792 |
| Maximum observed R10e allocation | 1,250,754,560 |

Los dos raw privados actuales son reutilizados (~511 y ~510 MB asignados). Los mayores archivos nuevos de esta ronda son los dos observadores de ~56,16 MB cada uno; después, metadatos de objetos de ~2,10 MB, contratos de búfer de ~1,61 MB, #PF comprimidos de ~1,56 MB y deltas de ~0,45–1,53 MB. No se duplican en un ZIP. La muestra final precede sólo a estos apéndices pequeños; el máximo es observado, no una vigilancia continua.

[Exact storage record](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/FINAL-STORAGE.json)
