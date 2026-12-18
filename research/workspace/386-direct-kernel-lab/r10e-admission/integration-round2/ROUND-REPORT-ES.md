# Windows 9x R10e — ronda2, informe en curso

UTC: 2026-12-09T03:05:41.213547+00:00

La ronda continúa. Las respuestas nativas pendientes no son resultados negativos ni aprobaciones. Las ISO permanecen intactas.

## 1. Contratos de DIBENG

Ninguno de los tres contratos completos quedó cerrado. Se acotaron los lectores CS:DA7/DCB bajo el origen MOVZX del byte de profundidad; se conservaron la exclusión CS:D36 y las105 ventanas. Para todos los4096 residuos de base CS, ambas variantes requieren el mismo conjunto de páginas de código, sin asumir alineación. Se resolvieron los imports reales GlobalAlloc/Free/Wire/Unwire/Fix. Faltan la exclusión de alias externos del puntero FS, todos los escritores/callbacks legales de57h/59h/5Dh y la recuperación real de FE con los PC trasladados. No se impuso un contrato universal de VFLATD.

## 2. Variante de25bytes

No admitida ni instalada. NEG/IMUL6/ADD se reduce de7a5bytes mediante IMUL−6/ADD; los2bytes se reutilizan al ampliar JL. EB07→EB05 en09C1; lecturas09CD/09D1→09CB/09CF; JL09DA→09D8; salidas09DC/09ED intactas. No hay crecimiento, NOP ni bytes persistentes libres. Las variantes compacta y rápida se conservan en Pareto.

## 3. Beneficio neto de DIBENG

Las frecuencias FE originales son48 entradas con multiplicación y57 sin ella:33 saltos finales no tomados y24 tomados. Usando el ahorro ROM supuesto de2ciclos en las48 y la regresión observada de la otra entrada, la proyección condicional es96ciclos(u1),79.7946(u4),91.8136(u16) en toda la carga. No es un A/B medido dentro de Windows. La regresión equivale aproximadamente a2ciclos por bucle exterior en u4/u16; se conserva y su causa no está demostrada.

## 4. P5, P3 y P1

Ninguna transformación completa está certificada. P5:52copias conservadas vinculadas a3emisores/tablas; en52/52 CFG acotados mueren las flags eliminadas, pero21 usos requieren composición ante fallos. P3: nueva prueba Z3 de registros completos, memoria y flags definidos antes de la segunda lectura DS bajo DF=0 y RAM ordinaria; AF/OF indefinidos excluidos, contraejemplo DF=1 conservado. P1: vínculo parcial con DIB5:B58D, plantilla B54C/74bytes, emisor4B07 con override CS y longitud enB596;64bytes capturados y74bytes estáticos coinciden con la instantánea final. Faltan10bytes de origen observados al copiar. En P5 se resolvieron19destinos condicionales de la tabla de formatos y12escrituras de los tres campos pendientes. Los cuatro descriptores3376/7 quedan vinculados a ramas ordinarias o de formato especial; estas últimas no se demostraron exclusivas del486. Continúan abiertos publicación, vida útil, precondiciones globales, observadores y recuperación bancaria.

## 5. Generación y amortización

Cinco perfiles PIT completados en USE32 real. P5 ahorra≈8ciclos/ejecución en Am38640 y pierde≈1 en DX2,DX4 y ambos Am5x86. La microcopia REP MOVSB USE32/address16 de7→2bytes ahorra≈20/15ciclos respectivamente. No es el coste del generador completo ni una equivalencia independiente de sus salidas. Presupuesto local condicional: N·ahorro_ejecución+ahorro_copia−sobrecoste_generador. Para236 inicios da≈1909ciclos en386 antes del sobrecoste desconocido; no se declara un punto de amortización real de Windows. Se conserva la ruta nativa486.

## 6. Pintura blanca de Explorer

Resuelta en la prueba finita Me4/Am386: tras30.529segundos adicionales de procesamiento ordinario aparecieron los tres iconos ONE/THREE/TWO, nombres, barra y panel. El redibujado explícito ocurrió después, como control separado. Los64 CLR_INVALID iniciales eran muestras no válidas, no píxeles negros. No se cambió una DLL para lograrlo ni se afirma estabilidad universal.

## 7. Audio con dispositivo activo

Me10/Am386 confirmó PCM nativo de ficha y música de combate, sin síntesis ni salida física del anfitrión; Play S_OK con proveedor/llamador calificados. RMS −41,62/−29,75 dBFS.

## 8. IDirectDraw4 del juego real

El helper y Chaves original obtuvieron el IID real IDirectDraw4 con S_OK y puntero no nulo; se conservan las huellas y el payload original.

## 9. Partida real

La ventana blanca/negra inicial fue transitoria en esta ejecución. El juego original terminó su inicialización y conversión de imágenes, presentó el menú y respondió a los controles sin modificar Chaves.exe. FormCreate retornó a 699896 ms emulados; la primera entrada observada al temporizador fue a 1130771 ms y el menú se capturó a 1133701 ms. Estos tiempos pertenecen a esta ejecución instrumentada, no son un benchmark de arranque ni una prueba de que toda espera tenga la misma causa. Se confirmaron menú de vídeo, introducción, selector completo de Chaves y combate real contra Quico con escenario, HUD, colisiones y temporizador 90→87. Up después de VEM produjo un salto visible. Se enviaron V y C, pero no se certifica una animación inequívoca de ataque del jugador. No se terminó una ronda ni una partida completa. Esc devolvió el escritorio a 1722895 ms emulados. GetExitCodeProcess informó 0 y el helper nativo registró cero errores. No hubo MessageBox observado en el cierre y el registro API no descartó entradas. El observador instalado antes de Esc no registró FormClose, mientras registró 99 entradas al getter de la lista de sonidos. El error original «List index out of bounds (1)» observado con Alt+F4 en Me9/Cx486DLC se conserva; Esc es una ruta original diferente, coherente con el análisis estático, y no constituye una corrección universal del juego. Windows completó el apagado nativo y el controlador y la VM quedaron cerrados normalmente, sin End Task, reinicios ni terminación forzada.

## 10. Nuevas rutas gráficas

Me4 aportó596objetos con contabilidad reconciliada:1,209,185instrucciones retiradas,149abortadas,0REPparciales y1,209,334prefetches;0discrepancias de bytes/huellas. Los543objetos iniciales sin retirement se aislaron;26retornos PF sin observación de reintento no se clasifican como fallos de Windows. Los149posteriores regresaron y se reintentaron sin diferencias de GPR/ARDF. Se observaron192inicios válidos del patrón P5 existente, en Explorer/UI, no en el juego. Me7/Cx486DLC aportó2048objetos retenidos íntegramente reconciliados,151hashes,4,611,837retiradas y47abortadas; los47fallos retornaron con reintento observado. Hay885objetos descartados por saturación y cero inicios del patrón P5 en ese subconjunto: no es ausencia global ni resultado del juego. No es cobertura universal.

## 11. Oportunidades generales desde el juego

Menú, combate, salto, PCM, salida Esc código0 y apagado nativo confirmados en Am386. No se completó una ronda ni se midieron FPS. 2048 objetos retenidos/503 descartados; frecuencias y límites en Me10-instrument-scope-reconciliation.json. No hay optimización nueva admitida.

## 12. Modificaciones integradas

Cero optimizaciones nuevas de Windows, reintegraciones o cambios de ISO. Ejecutable original preservado; auditoría final de15 archivos protegidos,2 streams Strict y2 discos congelados aprobada.

## 13. Almacenamiento

Almacenamiento acumulado R10e: SSD inicial 83553894400 bytes, final muestreado 373451468800, mínimo muestreado 60989517824. Crecimiento actual 1863667712 bytes; máximo crecimiento muestreado 1898905600. Los archivos mayores son el par RAW reutilizado, seguido de los ejecutables del observador; sus tamaños y rutas constan en STORAGE-CURRENT.json. Los cambios del espacio compartido de otros proyectos no se atribuyen a esta investigación.

## PIT / 86Box

| CPU | P5 cycles saved/op u16 | REP cycles saved/copy u16 |
|---|---:|---:|
| 386 | 8.004463 | 19.998881 |
| dx2 | -0.995784 | 15.004958 |
| dx4 | -1.002604 | 14.998138 |
| am5x86 | -1.009424 | 15.004958 |
| am5x86_160 | -1.014881 | 14.994045 |

Mediciones del modelo, sin inferir ciclos Intel ni rendimiento dentro de Windows.

## Integridad del ensayo

Se detectó una escritura del resultado de Me5 en los metadatos del volumen anterior FEdata1. Se conservó el registro mal asociado y se reconstruyó explícitamente la asociación histórica desde Me4; los bytes originales de aquel pequeño registro no pudieron recuperarse. Los discos y checkpoints no cambiaron. El nuevo controlador deriva el destino desde preparation.json y rechaza sobrescribir resultados existentes.

La revisión automática rechazó el uso previsto de un enlace físico porque podía compartir evidencia escribible. Se sustituyó por una copia pequeña independiente verificada; no queda una aprobación pendiente.

