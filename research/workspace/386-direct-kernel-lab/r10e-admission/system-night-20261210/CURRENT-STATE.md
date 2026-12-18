> Sesión ampliada cerrada: 2026-12-10T18:38:09.148353+00:00. Experimentos propios terminados; checkpoint028 y cadena completa verificados. Informes ES/EN listos. ISO, Strict, maestros y Me10/Me11 preservados. No relanzar sin una nueva petición. El muestreo definitivo se conserva en final-resource-measurement.json y CLOSEOUT-COMPLETED.json. Entradas futuras: NEXT-SESSION-ENTRYPOINTS.md; alcances: EVIDENCE-LEVELS-AND-DEFERRED.md.

> Cierre documental 2026-12-10T18:17:56.205351+00:00: informes FINAL-REPORT-ES.md/EN.md publicados;69comprobaciones de cifras/hashes pasaron. Experimentos cerrados;0admisiones nuevas,ISO/Strict/maestros/Me10-Me11 preservados. Checkpointdefinitivo028 yverificación de cadena acontinuación.

> Estado actual 2026-12-10T18:07:36.642705+00:00: cola nativa cerrada por presupuesto (salida0). Ninguna VM propia pendiente. Verificación final63referencias+2Strict pasó;Me10pack/baseverificadossinrecrearRAW. Entrando en documentación y cierre;no relanzar experimentos.

# Sesión integral Windows9x, 10 de diciembre

Inicio05:38:56UTC; plazo efectivo18:38:56UTC y cierre18:08:56UTC(13horas autorizadas con extensión). SESSION.json original se conserva;SESSION-EXTENSION-01.json ysource/effective_session.py rigen el plazo actual.

## Verificado
- Me11 y referencias protegidas correctos; dos reconstrucciones comparadas byte a byte sin crear imágenes.
- Inventario consolidado:260 variantes,124 pruebas locales UNSAT,135 contraejemplos SAT,1 unknown.22 alternativas prioritarias y11 registros de familias/contratos. Ninguna integración nueva.
- Auditoría on-disk de las cinco funciones Interlocked en FE/SE/Me y en el disco Me11. Exchange ya utiliza XCHG. El disco Me11 conserva redirecciones cortas hacia fallback en las otras cuatro; investigar los punteros de despacho y su inicialización antes de atribuir ruta activa.
- Coordinador compartido: comprobación real autorizada detectó86Box.exe PID31804; no se inició ni interrumpió VM. Continuar análisis independiente.

## Próximo
1. Resolver punteros de despacho Interlocked y workers VMM/VxD, comparar versiones.
2. Auditar PUSHFD/POPFD y contratos LAHF/SAHF en auxiliares actuales, con negativos de OF/AH/memoria.
3. Cerrar subobligaciones existentes antes de ampliar candidatos; preparar PIT y cargas de sistema sin juegos para cuando esté libre el coordinador.

ISO, Strict, Me10/Me11 y maestros intactos. No juegos/FPS, no descargas ni imágenes completas nuevas.

## Avance06:13UTC
- Selector Interlocked de inicialización: alternativa exacta de51bytes por versión, conserva la llamada original de thunk y usa detección AC una vez.12 demostraciones modulares y12 de idempotencia cerradas; se conservan negativos sin alineación. No DLL nueva ni integración.
- Me11 KERNEL32 difiere exactamente8bytes del stock y mantiene idéntico el inicializador; sólo se contrastaron bytes on-disk.
- DIBENG2194: coincidencia numérica del segmento10 resuelta como tabla local USE32 en2230, slot14, consumidor CS:2080 y destino CS10:219E. No se infiere cierre global de entradas.
- Manual80386 consultado para LAHF/SAHF/PUSHF/POPF; línea de contratos FLAGS en preparación. El análisis del ejecutable fijado de86Box confirma una condición is486/isibm486 en POPFD; falta prueba experimental por perfil.

## Avance06:37UTC
- FLAGS:7 consultas SMT con positivos condicionados y contraejemplos;16.384 pares normales Unicorn. Negativo de frontera de pila preservado. Ninguna sustitución universal ni integración.
- PIT:fuente USE32 preparada para5 perfiles; banco funcional completo pasó5 controles y240 muestras sintéticas en memoria, sin VM ni imagen. No se atribuye tiempo a esa prueba. Coordinador privado PID19808, sesión de herramienta1634, espera bajo el bloqueo compartido original; no duplicarlo. Consulta FLAGS-PIT-queue-state.json.
- Primer preflight de cola detectó hash normalizado frente a CRLF; corregido para fijar bytes escritos. Fallo anterior al arranque documentado; no fue fallo de Windows.
- Vetado eliminar los16 ADD[ECX],0 identificados en los cuatro slow paths de FE/SE/Me/Me11:las8 pruebas de acceso distinguen escritura de lectura; CMPXCHG fallido también exige permiso de escritura.
- Nuevo lector LE privado, sin escrituras a binarios:soporta fixups que cruzan página duplicados sólo si son semánticamente idénticos. Rechaza conflictos. Trabajo siguiente:registro de servicios Win32 y CFG central. No confundir tabla DDB ring0 de54 servicios con índices Win32 59/5A/5B.
- Se comprobó que VxDJmp usa bit15 del ordinal de servicio, no bit31 del DWORD. El auditor nuevo debe detener el fallthrough después de esos saltos. Fuentes históricas se conservan.

Checkpointing: usar source/checkpoint_v2.py para futuros checkpoints. El estado vivo de la cola se embebe como snapshot y no se fija por alias mutable. Checkpoint003 conserva su hash; pin-resolution-003.json aporta copia byte-idéntica del estado que fijó.

## Avance07:06UTC
- Auditor LE inicial:45 intentos,36 completos,9 rechazos por interpretación de página. No eran fallos de Windows. Comparación de modelos:el físico resuelve45/45; dos VCACHE también tenían campos distintos aunque el modelo lógico no fallara.
- Confirmación independiente en código ORIGINAL VXDLDR de FE/SE/Me:lector BE24, índice físico-1 en FPT, compensación relativa/absoluta en el trabajador. Z3UNSAT para todos los BE24;792 casos de máquina,24 fixtures de FPT y ceros sin lecturas de FPT. Lector corregido source/le_readonly_v2.py. No generalizar a LX.
- Sólo se repitieron11 módulos afectados;34 se reutilizaron con igualdad del mapa. Índice calificado:45 módulos,245.483 instrucciones de flujo documentado,856 sitios especiales,29 pares locales FLAGS. No equivalen a frecuencias ni a cierre global de entradas.
- Prueba nativa aislada:la primera expectativa confundía offsets relativos antes del trabajador con direcciones absolutas; se documentaron ambas fases. También quedó reproducido un negativo de Unicorn al alternar puntos de parada complejos sin vaciar caché traducida; la prueba calificada hace vaciado explícito. El canario INC sencillo no reproduce el problema. No se invalidan otras campañas sin relación técnica.
- VWIN32:registro Win32 real encontrado en VMMCall0129, objeto7:025D de Me. Tabla no alineada objeto6:021B,101 servicios. Los índices59/5A/5B corresponden a trabajadores de objeto1:1B08/1B20/1B40 con2/3/2 parámetros. Son rutas 386 nativas separadas de la tabla DDB normal de54 servicios. Falta cerrar el contexto de interrupciones del despachador antes de asumir atomicidad completa.
- IOS:se encontró PUSHFD;MOV EAX,1;POPFD en servicio DDB14 de los tres sistemas. Es una oportunidad local de conservación de FLAGS, no admisión:hay que cerrar observadores/entradas/pila/async y medir. No eliminar diagnóstico ni deducir calor sólo por presencia.
- PIT:único coordinadorPID19808/sesión1634 sigue esperando máquinas ajenas bajo el bloqueo original. No duplicarlo; no hay VM de esta sesión.

## Avance07:37UTC
- Nueve workers Interlocked:1.728 casos normales y12 caminos SSA/Z3 UNSAT, incluyendo GPR privados, seis FLAGS, memoria completa, retorno y limpieza. Contraejemplo de alias entre target y Client_EAX preservado. No se cierra atomicidad ni recuperación.
- Despachador Win32 VMM localizado en Me objeto7:1280, tabla de proveedores objeto1:2B00. Copia argumentos y salta al worker; el tramo local no contiene CLI. Investigar el gateway real antes de afirmar exclusión.
- Coordinador PIT19808 continúa pendiente bajo bloqueo compartido; no se arrancó otra VM.

## Avance08:00UTC
- Win32 gateway:la cadena de registro/callback/tabla quedó identificada en FE,SE yMe. Los tres gateways tienen STI tras cambiar a la pila privada; no se puede suponer IF=0 en sus trabajadores. Dos operandos ejecutables por sistema reciben escrituras nativas de inicialización:seis ventanas protegidas nuevas.
- Los7 objetos del VWIN32 instalado en Me11 son byte-idénticos al original. La comparación fue read-only y W4 se reconstruyó sólo en RAM; no se guardó W3 completo. Esto no demuestra bases ni código residente.
- Diagnóstico nativo de sistema guest-system-r1/R10EUX.EXE compilado:i386 sin CRT,28.820bytes,UID0470d211c29ea4099d8bc39ec68bf92c,50 importaciones verificadas en proveedores FE yMe. No se ha instalado ni ejecutado. Incluye16 fases sin juegos, recursos,memoria,archivos,Interlocked,aplicaciones,GDI,AV esperado de hijo,reinicio/persistencia y apagado.
- Enlace de perfilado:13 controles nuevos pasaron con RAM sintética sin guardarla; se rechazaron copias residuales,CR3 equivocado,código alterado y reubicación no certificada. Se prepararon16 destinos EAPI. No son resultados de Windows. KERNEL32 tiene relocaciones PE eliminadas:se exige su base preferida en vez de inferir reubicación.
- Fallos ordinarios de compilación/cast y namespace del extractor preservados como negativos del instrumental, anteriores a VM. ISO y discos no escritos.

## Avance08:15UTC
- Integridad FAT nueva sobre referencias privadas cerradas:Me11(3.311 archivos) y datos8(2.569 archivos) pasaron copias FAT,cadenas,propiedad de clusters,árboles de directorios y enlaces VFAT LFN;0 huérfanos,0 problemas. No se certifica el contenido de bases de datos/aplicaciones. Auditor read-only pasó14 controles sintéticos con corrupciones deliberadas; ninguna imagen se guardó ni reparó.
-35 archivos SMT auditados:23 usan CRLF.33 referencias de informes corresponden a hash físico o LF canónico según la fuente original. AST idéntico; certificados preservados y ninguna demostración aceptada repetida.
- ProbeR2 preservaR1 y usa sólo blanco/negro para evitar falsos fallos por paletas8bit; añade modo /shutdown nativo sin force. UID61fb4e3bc9f7f2ce7c883a20487389e1,28.866bytes.13 controles de enlace repetidos sólo por la nueva identidad/direcciones PE:todos pasan.
- Preparación de Me12 y controlador nativo escritos, todavía NO ejecutados. Sólo podrán reutilizar el par cerrado tras salir la cola PIT y adquirir el guard original; ningún RAW nuevo,maestro ni ISO. La inspección --inspect es read-only.

## Avance08:35UTC
- IOS14:alternativa exacta7B LEA EAX,[1] frente PUSHFD;MOV EAX,1;POPFD, y compacta5B MOV.16.384 entradas/32.768 pares normales conservaronGPR,FLAGS y pila viva. Se deriva ahora PUSHFD/store/MOV/load/POPFD directamente de instrucciones para el SMT; la consulta anterior que estipulaba endpoints se conserva como modelo local débil, no como certificado semántico. DosUNSAT y unSAT de residuo privado; no admisión. El CALL precedente tiene RET simples con profundidad0 en todo el CFG, pero eso no cierra vida/residencia/async de la pila.
- Triage de29 pares existentes:22 requieren restaurarIF;2 son diagnóstico ID deCPU(bit21);2 restauran contexto/pilaVMM;3IOS tienen contrato local condicionado. No se eliminó diagnóstico ni sección crítica.
- Banco IOS siguiente preparado:3controles y144slots completaron preflight funcional Unicorn conIOsintética,sin mediciones,imágenes ni segundo coordinador. El banco activoFLAGS sigue intacto.
- Dependencias del anfitrión preparadas aditivamente bajo el guard original:33DLLs(76.642.469bytes lógicos) enlazadas por NTFS desde el runtime local existente;0bytes de payload copiados. qt.conf dirige al plugin offscreen existente. EXE SHA intacto. Se comprobó que ningún perfil PIT había comenzado; no se reinició/interrumpió el coordinador ni las VM ajenas. host-runtime-dependencies.json fija identidades.
- Controlador Me12 sólo tiene inspección read-only; la preparación/renombrado/edición privada aún no se ejecutó. Exige colaPIT terminada y2h30min antes del cierre(último inicio10:38:56UTC).

## Avance08:55UTC
- NMI:732 VxD de medios examinados por objetos/páginas lógicas;6 coincidencias:PARITY instala handler inmediato yREBOOT registra evento diferido, una de cada por sistema. Sólo PARITY tenía raíz previa calificada; REBOOT requiere confirmar su registro/entrada.8 exclusiones de formato se mantienen explícitas; esto no es inventario de módulos cargados ni cierre global.
- PARITY:18 controles aislados deIO. Sus caminos no fatales sólo escriben en su pila y encadenan al predecesor; los fatales se detienen antes de servicios y no se convierten en éxitos. VMM16/17/get/set y18/evento separados; default original esRET. Faltan cadena viva,privatehooks,retornoNMI Ring0,preempción y asignación/alias de objetivosKS/NIC. Ninguna de las6 candidatas admitida.
- El primer preflight asumía el layout Me para FE/SE y falló. Corregido en audit_native_nmi_chain_r2.py por fixups propios:FE/SE handler000B, celdas0110/0114;Me handler0063,celdas0050/0054. Fuentes y negativo preservados.
- Las5 exclusiones DEClicl/MRCI2 revelaron una limitación del lector:la última página física declarada es menor que el tramo virtual y existen trailers que NO pertenecen a la imagen. Cabecera2Ch=708/1144bytes. Se investiga en VXDLDR original antes de ajustar lector; no rellenar EOF arbitrariamente ni copiar trailers a BSS. Las otras3 exclusiones son contenedoresW3.
- Colas:únicoPIT19808 aún espera máquinas ajenas. ISO,maestros,Me11 y datos8 permanecen sin escrituras; ningún arranque nuevo de esta sesión.

## Extensión autorizada y recuperación
Plazo efectivo18:38:56UTC(14:38:56Caracas),cierre18:08:56UTC;13horas totales. SESSION.json original queda intacto;SESSION-EXTENSION-01.json autoriza5horas adicionales. Usar source/effective_session.py y source/checkpoint_v3.py. Los límites de almacenamiento no aumentan.

Interrupción detectada11:32UTC:último heartbeat dePIT09:08:22UTC, sesión1634 desapareció yPID19808 ya no aparece. No hay perfilesPIT creados. Causa desconocida; no se atribuye aWindows. Verificación de9checkpoints/1.088pins:0fallos. Se releeyóAGENTS actualizado. La herramienta update_running_summary ya no está disponible tras el cambio de herramientas; no se intentó eludirlo.

LEv3:351 controles nativos y2UNSAT prueban selección2Ch,cap yzero-tail.11fixtures pasaron, incluido tráiler que contaminaba el DWORD inline deIFSMGR. Impacto45módulos:32modelos byte-idénticos;10con cambios fuera de testigos;3IFSMGR corrigen device2433h a0033h(CONFIGMG) en servicio58h. Índice activo:core-LE-v3-qualified-index-r2.json. El primer comparador confundía tuplasPython/listasJSON;reconciliación conservada.10informes derivados redundantes(2.090.811bytes) se archivaron byte a byte en98.912bytes, con resolución de alias.

Pendiente inmediato:recuperar sólo la colaPIT interrumpida tras comprobarPID muerto/guard original; después carga nativa Me12 bajo plazo extendido. No se ha preparado ni arrancado Me12. Completar addendumNMI para5formatos parciales y3contenedoresW3 y alcanceUSE16, usandoLEv3.

2026-12-10T11:38:47.790232+00:00 Recuperación autorizada:viejoPID19808 ausente confirmado por OpenProcess(ERROR_INVALID_PARAMETER87),0perfiles previos. Cola original recuperada bajo extensión:PID22392,sesión34978. El guard OS original está ocupado por otro coordinador; no se inició ni duplicó VM. No reiniciar esta cola. Último checkpoint010,242pins,plazo18:38:56UTC. Próxima campaña Windows usar run_system_workload_ext1.py cuando esta cola termine y suPID ya no esté activo.

## Avance 2026-12-10T11:57:05.820219+00:00
- PIT FLAGS:cuatro perfiles completos(Am386,DX2,DX4,Am5x86/133),960muestras crudas y20controles funcionales. Am5x86/160 pendiente deVM ajena;coordinador único22392/sesión34978. FLAGS-PIT-analysis-snapshot-01.json conserva medianas,MAD,IQR,percentiles y paresABBA/BAAB;no admisión ni aceleración global.
- Unroll16:LAHF conAH/OF muertos ahorra≈3ciclos del modelo;guardarEAX cuesta≈3ciclos adicionales enAm386. No guardarCF/OF muertos ahorra≈9. SecuenciaSETO completa resulta más lenta.
- FLAGS-model-cost-explanation-r2.json inspecciona el EXE fijado:cuatro clones de intérprete cobran3 porLAHF y3 porSAHF;otros dos clones cortos carecen de cargo y no sustentan inferencias. Primer inspector que suponía seis intérpretes falló;fuente y negativo conservados. ObjetosCPU fijados intactos. Manual80386:2+3,modelo6;no se cambió el emulador para obtener resultados esperados.
- NMI-coverage-LEv3-addendum.json completa729LE y3miembrosW3 de732archivos,USE16incluido:0exclusiones restantes,0coincidencias adicionales. No acredita cadena cargada ni exclusión de escritoresNMI enobjetivosKS/NIC.
- Releídas instrucciones globales y de proyecto actualizadas;extensión vigente y límites originales conservados. Me12 aún no preparado/arrancado;ISO y referencias intactas.

## Avance 2026-12-10T12:12:18.092394+00:00
- CompareExchange Win32:51 consultas Z3 UNSAT sobre instrucciones reales deFE/SE/Me:el MOV EAX,ECX de la rama igual es redundante. Variante30B frente32B. Memoria simbólica arbitraria permite alias target/frame/stack; estados previos de cada acceso de datos,FLAGS completas y retorno coinciden bajo mapa dePC. No demuestra recuperaciónWindows conEIP movido ni fetch/async.
- Controles independientes:1.224 pares Unicorn,17layouts por sistema,incluyen alias parciales,pila,destinoRO,clienteRO y accesos cruzados/no mapeados. Orden/valores de acceso,estados de fallo y memoria coinciden. Son controles del instrumental,no cierre arquitectónico80386.
- CFG ampliado con101entradas Win32:7.657/7.658/7.663instrucciones FE/SE/Me;0fixups al sufijo movido,0transferencias inesperadas y0lecturas de código documentadas hacia él. Persisten15transferencias indirectas por sistema;no admisión.
- InspecciónNMI read-only nueva:contratoMe11 de96bytes exactos extraído delW4 sólo enRAM.13controles RAM pasaron:CR3erróneo,alias residual,dosVMMválidos,prefijoPARITYalterado,ciclo y firma cruzando chunk. Sin VM,inyecciónNMI ni escritura de handlers.
- Próximo controlador nativo:source/run_system_workload_ext2_nmi.py,con mismo protocolo/guard/UID/helper y plazo efectivo;añade tres snapshotsNMI de lectura. --inspect pasó. Un error de enlaceNMI se conserva como negativo instrumental sin reparar ni atribuirlo aWindows. No se arrancó Me12.

## Avance 2026-12-10T12:33:35.776973+00:00
- El perfilador histórico w9p sólo aceptaUSE16:se detectó antes de utilizarlo enworkersUSE32. No se infieren ceros de ejecución del filtro. Nueva variante privada permite16/32;fuente cambió una condición.
- Compilación separada:1.028 objetos de enlace fijados verificados,sin recompilar CPU. ComparaciónCOFF R3:74funciones,únicamentew9p_tick cambia;54secciones de datos byte-idénticas. Se conserva LEA RIP relativo a función y padding final no ejecutable como normalizaciones explícitas;no se relajan offsetsABI. FallosR1(.text.unlikely) yR2(dirección de callback/padding) preservados.
-20controles nativos C pasaron:filtro32 original reproducido,filtro nuevo,igualdad16,CR3/CS/base,máscaras,retired/aborted,64bits y capacidad512. EXE privadoSHA411e12a350b67f9d76d3b71af13e47d68b14290b6b68d1294e787057c6b3de2b,56.158.221bytes. EXE anterior intacto.
- Primer NTFSlink devolvióWinError5 del anfitrión después del enlace exitoso;no se repitió compilación ni enlace. La escalación específica aprobada completó33hardlinks verificados,0payload duplicado yqt.conf local;ninguna VM arrancada.
- Control nativo del contador preparado(sin ejecutarlo):bancoPIT independiente con258.342retirements esperados,calibración de estados y mismo modeloCPU. Sólo se ejecutará bajo guard original después de terminar la cola actual.
- Módulo de16sitios USE32 y diferencias por fase pasó10controles RAM,incluye igualdad con entradasEAPI y negativos de pérdida/reset/código alterado. Próximo controlador:source/run_system_workload_ext3_counts.py --run. --inspect pasó;reutiliza sóloRAWprivado y mantieneNMIread-only. La prueba nativa del contador es requisito previo al arranqueMe12.
- ColaFLAGS22392/sesión34978 sigue esperandoAm5x86/160 por86Box ajeno24008. No se creó otro coordinador ni se preparóMe12.

## Avance 2026-12-10T12:53:14.198663+00:00
- NIC1394 RVA4360:alternativa exacta7B F0094C27003BC9(LOCK OR[EDI+0],ECX conSIBsiníndice;CMP ECX,ECX). Reemplaza5157E80D220000;sinCLI,NOP ni trampolín. Sucesor4367/436A/4370 mataEDX/ECX/EAXantes del uso normal.2UNSAT cierran actualización atómica deOR y endpoint tras4373;3SAT preservan retorno vivo,operando mutable yFLAGSsinCMP. No se excluyen escritores deltargetpara ese subcontrato;no se descartan los negativosNMI del resto.
- Falta certificar entradas/código observado,memoria/lifetime,fallos antes de las muertes,PIT y regresión;no integración. Fuentes:prove_nic4360_atomic_projection.py yNIC4360-atomic-projection-proof.json.
- Proveniencia real Me:constructorNIC4236 reserva138h,creaobjeto130h enallocation+8,tagN13d;targetobject+1Ch queda dentro de la reserva(UNSAT). NDIS.VXD registra módulo sintéticoNDIS.SYS con272exports,distintos de162serviciosDDB. NdisAllocateMemoryWithTag resuelve aobj1:48E0 ->7D70 ->VMM1A7 ->obj1:11326,flagscuartoargumento0. No se supone unaimplementaciónNT:residencia deheapMe yvida completa siguen en revisión.
- Auditor inicial deproveniencia carecía de rutaZ3;R2usa la dependencia local existente,sin descargas. Banco gráfico o juegos no ejecutados. ColaPIT siguebloqueadaporVMajena;ISO/discos privados siguen sin nuevas escrituras.

## Avance 2026-12-10T13:12:37.521753+00:00
- NIC4360:384pares con0/1/2writersprevios ywriterposterioropcional conservaron endpoint completo;cuentan24/35/46 instrucciones enreferenciaCAS y6enalternativa(con4desucesor),no ciclos. AmboscasosROfallan;contextosdistintosguardados,sinreparación.
- Callback430E tiene45instrucciones CFG. Barrido byte-level encuentra JE4348→4360 y falsoJNS433D dentrodeloperandoCALL433C.0literalesRVA/VA/relocsalwindow. No se declara cierreindirectoglobal.
- BancoPIT USE32 preparado contra R4histórico2ccdb054...,guard/auxiliarcompletos:55.232bytes,833HIGHLOW. Tresfixtures RAMpasaron12controles y3slotsdeIOsintética;no mediciones. PrimerfixturecarecíaGDT,elR2instala descriptoresflatigualalloader. PreparadorR1fallóporseparacióndenewline;R2conserva fuente anterior.
- Notasbilingües NIC4360-NOTES-ES.md / EN.md documentanbytes,offsets,demostraciones,negativos ypuertas pendientes. Auxiliar6574sigueactivoparaotroscallers,noesespaciolibre. ISO_R6e yMe11intactos.
- ColaFLAGSsiguependiente;estado13:08reporta ahora guardajenoocupado,envezdeplain86BoxPID24008. No se tocóningunamquinaajena. Próximoarranque seguirun_system_workload_ext3_counts.py alfinalizarlacola y salirPID.

## Avance13:38UTC — inicializador y continuidad
- Releídas las instrucciones globales y del proyecto; continúa la extensión de5horas sin ampliar almacenamiento ni alcance.
- Interlocked-init-successor-liveness.json:3UNSAT cierran sólo la proyección normal EAX/seisFLAGS en los tres llamadores ya documentados a06:13.3SAT conservan el negativo de residuo privado de pila en EBP-4 del sucesor. No hay admisión ni DLL nueva.
- Precisión del auditor:la pasada ad-hoc posterior filtrada por MEM_EXECUTE omitió _INIT, que sí marca CODE. El informe original ya incluía esas llamadas; no es un hallazgo nuevo ni invalida aquel inventario.
- ColaPIT única PID22392 espera el quinto perfil bajo el guard compartido; cuatro perfiles completos. No se inició Me12 ni se modificaron ISO/discos.

## Avance14:01UTC — memoria nativa y observación preparada
- VMM-heap0-native-page-flags.json:24fixtures ejecutan bytes reales hasta publicar descriptor0 y después el helper de nuevas páginas; envía20000080h aPageAllocate.1UNSAT conserva el bit80h. Se detienen antes del warmup real:el primer fixture intentó continuarlo sin sus servicios y falló como instrumental; negativo r2 preservado. No es prueba de residencia/lifetime completa.
- Me11-heap0-witness-identity.json:6ventanas del asignador/initializer/PageAllocate con bytes y fixups semánticos idénticos al stock;W4 sólo enRAM.
- NIC4360-active-ISO-payload-identity.json:FDI extrajo únicamente NIC1394.SYS(55KB);BASE2.CAB byte-idéntico a su extent deISO R6e. SHA del miembro igual alR4 usado por el PIT preparado. No se modificó ISO/CAB.
- Proveedor del registro VMM encontrado al incluir objetos de inicialización:VMM-registry-provider-provenance.json resuelve9entradas en3sistemas. La ausencia en el CFG previo no implicaba ausencia en todo VMM. Falta dominancia completa de escritura de salida; consulta abstracta intraprocedural en marcha(sesión8610), no repetirla.
- early-initializer-observer-qualification.json:11controles del observador read-only. Controlador nativo preferido ahora source/run_system_workload_ext4_init_r2.py --run; mantiene guard único, controlUSE32 previo y separa registros de ambos boots. --inspect pasó, no VM/RAW nuevos.
- QuintoPIT aún pendiente bajo guard original; cuatro perfiles completos. MantenerISO y referencias intactas.

14:06UTC:consulta abstracta RegOpenKey r2 terminó por memoria agotada deZ3, sin certificado. Proceso salió; noVM ni falloWindows. Consulta original152585B preservada. Reformular con motor simbólico, memoria512MB y tiempo acotados.

## Avance14:22UTC — CompareExchange exact32
- Variante32B de VWIN32 sustituye carga2B por SIB+disp0 de4B y elimina MOV redundante:conservaPC exacto de todos los accesos a datos/RET,sinNOP ni selector por operación.51UNSAT normales y51con interferencia de memoria a cortes de acceso;1.224 pares de máquina pasaron(alias,RO,ausentes,fronteras). No certifica split físico/recuperación global ni atomicidad nueva.
- Win32-compare-exact32-entry-review.json reutilizaCFG aceptado:0entradas/lecturas conocidas en intervalo cambiado;15transfers no resueltas por sistema siguenabiertas.
- BancoPIT8casos(igual/desigual,align0/8,A/A yA/B),5perfiles preparado.8controles y384slots sintéticos completaron enRAM;ningunaVM/imagen. Falla inicial de preflight porHANDLE de prioridad mal tipado preservada;R2 usa firmaWin64 correcta. Medición nativa y frecuencia siguenpendientes. NotasES/EN incluyenbytes,offsets y límites.
- DominanciaRegOpenKey:SPACER con512MB/120s terminó rápido pero modelo abstracto encontróSAT;no es falloWindows. Se identificó abstracción POP inmediato imprecisa y escape de puntero de status;R4 preservaSAT condicionado y requiere resumen real del helper3C24. No se admitió selector.
- VMM-PageAllocate-commit-flag-provenance.json:9controles yUNSAT/SAT muestran propagación exacta20000080→20060080;no generalizar a todas las combinaciones(88h normaliza80h). Esto no prueba residencia completa ni queFIXED implique paginación.

## Avance14:44UTC — entradas, fetch y selección CPU
- VWIN32-bounded-switch-expansion.json:3UNSAT para22destinos iniciales bajo MOVZX/CMP/JA. Añade139instrucciones por sistema(7796/7797/7802totales),sin nuevas referencias al intervalo exact32. Los15transfers del auditor siguenincluyendo el switch condicionado; runtimewriters/entradas indirectas globales no se cierran.
- Snapshot VWIN32 read-only preparado y7controles pasaron:derivaobjeto5 desdePM_API delDDB,contrasta tabla22pointers y3ventanas acotadas(sin inferir tamaños dearrays). Controlador preferido:source/run_system_workload_ext4_init_r3_callbacks.py --run. --inspect pasó;después del reboot hace enlaceVWIN32 nuevo. NoVM/RAW preparados.
- Win32-exact32-fetch-conditions.json:3UNSAT con base deobjeto alineada a página,límiteCS y página residente;1SAT demuestra que una carga más larga podría cambiar el contexto de fallo de fetch si cruza página. Direcciones idénticas de acceso a datos no bastan sin esa condición. Persisten vida de página/decoder/entradas/perfilado.
- Me11-CPU-loader-historical-path-identity.json:el siteCPU,stubAC y DOSprefix completo son byte-idénticos al parche cuyo boot histórico dioGetWinFlags1825h(CPU386). No equivale aobservación actual,pero el selector nuevo podría ser redundante. No atribuir ahorro hasta ver rutas/punteros enMe12;priorizar worker exact32 sobre añadirselector dearranque.
- DominanciaRegOpenKey r5 sigueSAT abstracto; r6 sininline agotó el límite512MB y quedóunknown,0admisiones. Mantenerlímites y negativos,no aumentarrecursos para forzarprueba.
- HashPITexact32:manifest fija bytes físicosCRLF;fixture fija textoLF quecompiló. Win32-exact32-PIT-source-hash-semantics.json verifica ambas referencias,sin repetirpruebas aceptadas.
- ColaPIT única22392/sesión34978 espera quinto perfil; lasVM ajenas no se interrumpen. PreservarISO,Strict,Me11 y maestros.

## Avance15:31UTC — distinción entre medios y disco instalado
- KERNEL32-active-ISO-native-route-review.json:FDI y comparación directa conISO de todos losCAB usados. FE/SE llevanDLL completa stock; Me lleva540672B frente536576B originales,con4selectoresCPUID/AC por operación en83000h/83090h/83120h/831B0h. Initializer original51B intacto;0coincidencias brutas de transfers relativos a las4entradas privadas y0aliases exportados. Computados/writers siguenabiertos.
- No confundir Me11:suDLL antigua tiene8bytes deJMPs en entradas; laISO Me utiliza detours en los opcodes hacia auxiliares de.rsrc ejecutable. Las dos hipótesis iniciales fallidas(stock vs8B y tamañoidéntico) se conservaron como negativos estáticos, no fallosWindows ni ISO. FDICopy no se repitió en revisión final; se usaron certificados cerrados. Copias extraídas idénticas a archivos existentes se eliminaron sólo después de comparar sus bytes,con referencia por contenido.
- Active-ISO-VWIN32-and-CPU-loader-identity.json:los VWIN32 completos de3ISO son stock y el worker32B coincide exactamente con el demostrado. FE/SE DOSprefix idéntico alstock. Me DOSprefix completo,siteAC ystub sonidénticos al parche histórico que dioWF_CPU3861825h. No es observación nueva de una instalación desdeISO.
- Restaurar KERNEL32 stock enMe podría quitar4auxiliares y4096B dearchivo sin añadirselector:el despacho original yaes único por inicialización. Sigue condicionado a entradas/celdas legítimas,capacidadCPU y regresión;no se escribióDLLcandidata ni ISO. No atribuir ahorro386 cuando el inicializador yaelige elslow path.
- La colaPIT única22392 aún espera AMD160 por VM ajena. Quedan~8min hastaúltimo inicio conservador deMe12(15:38:56UTC,9000s antescierre). No se modificará ese presupuesto sin evidencia ni se interrumpirá ningunaVM ajena. Continuar pruebas de bajo consumo si no queda libre.

## Avance15:48UTC — presupuesto nativo y campañas preparadas
- Último inicio deMe12(15:38:56UTC) transcurrió con el guard compartido ocupado. La validación de dos boots queda pendiente;no se reduce el mínimo9000s ni se mueve el cierre. Me11/datos8 conservan sus rutas y bytes.
- CPU-guard-cost-PIT-in-memory-qualification.json pasó3controles y144slots sintéticos;CPU-guard-capability-controls.json pasó28controles con ID/AC/CPUID modelados explícitamente. No son mediciones de86Box. Banco real pendiente.
- RegOpenKey r8 continúaSAT en abstracción refinada; no se presenta como contraejemploWindows ni se admite modificación.
- source/run_component_pit_campaign.py preparado e inspeccionado:hashes de4bancos correctos,prioridad exact32,guard,IOS,NIC;un único guard ycontrolUSE32 previo. No espera ni iniciaVM si22392 sigueactivo. Define cierre temporal explícito y conserva casos incompletos. NingunaVM ni imagen creada al inspeccionar.

## Avance16:11UTC — cierre de subcontratos sin integración
- KERNEL32-dispatch-reference-evidence.json:78.622/79.250/80.492 instrucciones desde raíces declaradas FE/SE/Me;cada slot tiene sólo JMP público y store del inicializador como referencias absolutas. Persisten160/160/165 transfers indirectas;no cierre global.32 bytes solapados por DLL son ocho probes deliberados. Nuevo mapa protege24ventanas y144controles preservan su acceso inválido.
- Me-ISO-public-Interlocked-dispatch-controls.json:240pares sobre bytes reales y capacidades explícitas,48negativos deWFerróneo y4diferencias de fallos en pila privada. La ruta lenta se detiene sin simular éxito. No esWindows ni admisión.
- Me-KERNEL32-complete-delta-and-inverse-recipe.json certifica36bytes diferentes en prefijo,cuatrofastbodies,seiscamposDWORD y página4096B. Reversión enRAM reproduceoriginal exacto;0diferencias no clasificadas. Auxiliares576B+3520Bceros. NoDLL/ISO escrita. InformesES/EN separan ahorro potencial de archivos,imagen virtual y rendimiento pendiente.
- VMM-PageCommit-lock-branch-controls.json:24controles nuevos ejecutan rama real posterior al fault-in;flag20060080 y lockfield0 solicitaPageLock,inc sólo después de éxito,falla va a cleanup. PageLock está explícitamente simulado;no prueba residencia global.
- NIC4360-callback-precondition-contract.json:45instrucciones,6dominadores,helper65BAreal preservaESI/EDI/ECX;3UNSAT cierran máscara10000,destinoobject+1C y límites/alineación/no-split bajo contrato del asignador. Ventana callback R4 idéntica al stock. R1 incluía por error la rama de rechazo en un intervalo de direcciones;R2 usa ancestrosCFG y conserva negativo.
- Barrido cruzado de referencias privadas en corpusMe conservado en marcha(sesión4519);no extracción ni ISO activa inferida por nombre. ColaPIT22392 aún espera guard ajeno;no duplicar.

## Avance 2026-12-10T16:14:16.171528+00:00
- Me-KERNEL32-minimal-native-window-recipe.json conserva todoelarchivo,secciones,permisos,dirdata,SizeOfImage yauxiliares;restaura26bytesde4cuerpos nativos yrecalculachecksum(28valoresbyte cambian). SHAresultado enRAM e3dc3d92a2c1ccb98da22c8eb2cbd45d130444017a9b4b1ab32aa9bfde09dd88. NoDLL escrita niadmisión. Mantiene ambos frentes:restauraciónmínima sinrecuperarbytes y restauracióntotal4KBcon puertasadicionales dereferencias/permisos.

## Avance 2026-12-10T16:40:04.655457+00:00
- FLAGS: cinco perfiles completos,1.200 muestras y75filas derivadas. Snapshot02 conserva01; no nuevas admisiones.
- SelectorCPU: seis caminos simbólicos completos y12consultasUNSAT cierran GPR,FLAGS modeladas,ESP,argumentos vivos y decisión ID/maxleaf/familia/AC bajo pila válida privada y código inmutable. CPU-guard-symbolic-stack-and-dispatch-proof.json. No es certificado de excepciones ni Windows.
- CorpusMe:6.458contenidos únicos(392.760.860B),1.575PE y229LE. Cuatro literales pertenecen al inicializadorK32;dos externos son muestras de audioWAVE. Se añadió identidad física deK32/VMM32activos;VWIN32 yaestaba cubierto porhash. No se presume corpusactivo completo.
- Nuevo alcance de entradas interiores:26direcciones en cuatroventanas modificadas,6.460contenidos,1.576PE,230LE. Tres coincidencias brutas:dosJcc aparentes en operandoPUSH deK32 y un literal enWindows.CHM;no tratarlos como instrucciones. Direcciones calculadas siguen abiertas.
- BancoPareto ampliado a16casos(original32/exact32/compact30,EQ/NEQ,align0/8,A/A). R1 fue rechazado por desbordar el área del controladorROM antes de crear imagen. R2 mueve sólo control no medido a40000h,conservaTIMER30000h/DEST11000h;16controles y768slots sintéticos pasaron. Mapa sin solapamientos.
- ColaFLAGS22392 terminó y salió. Coordinador28408 adquirió guard original, y controlUSE32 real pasó:258.342retirements exactos,0overflow/aborts,CS8/base0/CR3=0.
- Primer ParetoAm386 completó16controles/768muestras. Datos preliminares:exact32≈0ahorro;compact30≈2ciclos enEQ y≈0enNEQ. Un86BoxXP ajeno(PID23148) apareció durante el caso pese al guard;se conserva cualificación de interferencia,no se presenta como medición exclusiva ni gananciaWindows. PID propio23900 salió normalmente.
- Defecto del coordinador:comparaba disponibilidad global con cierre propio y clasificó el procesoXP como problema del caso. Corregido en queue_component_pit_campaign_r2.py:comprueba PIDpropio por separado,guard por caso,espera antes del siguiente inicio. PID28408 y23900 ausentes verificados. Nueva cola única24240/sesión29879;esperaXP sin tocarlo. Reutiliza controlUSE32 aceptado y guarda r2;repetición justificada r3 con nuevoUID/directorio y mismos bytes/algoritmos.
- No Me12,discosWindows oISO nuevos/modificados. Plazo18:38:56UTC,cierre18:08:56UTC;no juegos/FPS.

## Avance 2026-12-10T17:07:44.470640+00:00
- Se clasificaron las tres coincidencias interiores:los dos74h son ModR/M de PUSH[ESP+0Ch] en438Ch;el literal deWindows.CHM cae dentro del stream MSCompressed/Content,con directorioITSF/ITSP/PMGL y firmaLZXC verificados.0entradas de instrucciones reales establecidas; no se cierran direcciones calculadas.
- Active-ISO-IOS-identity-and-FLAGS-sites.json:los IOS completos deFE/SE/Me son stock(69454/69570/80147B). El site y todos los bytes del callee revisado coinciden. FDI seleccionó sóloIOS;cadaCAB usado se comparó conISO. Duplicados pequeños eliminados sólo tras comparaciónbyte a byte. R1 no guardaba el diccionarioFDI como certificado;se conserva negativo yR2lo guarda inmediatamente. NoCAB/ISO reconstruido.
- IOS-RF-expanded-local-endpoint-proof.json:12UNSAT+1SAT amplían dominio normal aRF0/1. RFtermina0 enoriginal y alternativas bajo semántica de instrucciones correctas;no se exige RFentrada0. No es#DB/DR6/DR7nativo ni cierre de excepciones;residuo privado distinto sigue como negativo.
- RF-retirement-ROM-preparation-r3.json y rf_retirement_rom_r3.py preparan4controles de RF/DR0/DR6 trasIRETD;patrón esperado[1,0,1,1]. Payload262518B sólo enRAM;0imagen/VM. Fuente R3 agrega verificaciónCPU/epoch;buildASTigualR2. No se modificaron CPUobj ni emulador. ObservaciónR8 deRF residual se mantiene en su alcance;no se invalida por sospecha la comparaciónRF0aceptada.
- decoder-cost-PIT-preparation.json:5controles y240slots sintéticos pasaron. ComparaMOVcarga2B/SIB+disp04B yMOVregistro2B/RETvacío para no atribuir sinmedida el resultado neutroexact32 a una causa. No añade candidatosni VM; sólo elegible después de terminar la cola actual.
- component-PIT-analysis-snapshot-01.json:768muestras provisionalesAm386,r2 con solapamientoXP explícito. Estado del único coordinador24240/sesión29879:esperaPID23148. No relanzar ni duplicar. Me12 sigue diferido;ISO,Strict ydiscosWindows intactos.

## Avance 2026-12-10T17:38:32.152636+00:00
- Instrucciones globales,Downloads yN releídas;extensión autorizada sigue fijando cierre18:08:56UTC yfin18:38:56UTC. No nueva extensión ni agentes.
- Snapshot02 decomponentPIT:3perfiles/2304muestras/144filas;R3Am386 reproducecompact30≈2ciclosEQ yexact32≈0;R3DX2 ambas≈1cicloEQ,NEQ≈0. R3Am386 termina con anfitrión libre;DX2 observaVMajena3248 al final. Las comprobaciones extremas no prueban exclusividad del intervalo. No gananciaWindows niadmisión.
- Me-ISO-public-Interlocked-CAS-NEQ-controls.json:60pares adicionales de comparación desigual,12negativosWFerróneo,12controles nativosRO. El destinoRO falla incluso si comparando no coincide;modeloUnicorn, no pruebaWindowsCOW. No se repitieron240controles anteriores.
- Me-KERNEL32-MINIMAL-ADDENDUM-ES/EN.md documenta26bytesdeventanas+checksum,28valores distintos,conservación de secciones/permisos yauxiliares. No se cuenta relleno no ejecutado como ahorro.
- checkpoint-verification-through-024.json:24checkpoints/8088pins/23enlaces/10miembros comprimidos;0errores.
- Única cola24240/sesión29879 sigue esperandoVMajena3248. No tocar procesosajenos ni iniciarsegunda cola. Me12diferido;ISO/discos intactos.

## Avance 2026-12-10T17:49:50.356917+00:00
- NIC4360-lifetime-order-controls.json:16controles de prefijo real CreateVc y5comprobaciones de flujo. Callback libera su referencia+3Ch después de4360h/parent-release4382h/unlock4390h;parent usa otro contador+8h. Contexto publicado42A7h aún tiene referencia0;la incrementa59D4h después. No se demuestra callback prematuro alcanzable enMe;se exige contrato NDISinitialize-before-dispatch.
- VMM-PageCommit-mask-variant-controls.json:48controles nuevos(máscaras88h y0),2UNSAT+1SAT. Inicializador188h escribe1:62D0;80000188hescribeceldavecina1:62D4. ANDbyteFEen+1quita100h yconserva80h;preinit0no pidebloqueo. Fixup-anchoredwindows no soncertificado de alcanzabilidad/orderglobal.
- NIC4360-retriable-write-fault-controls-r2.json:16pares RO conreparaciónexterna yreinicioexplícito desde GPR/FLAGSprevios. Endpointigual;contextosdefallo distintos permanecen. R1hookTrue produjo continuación sinstore RMW enUnicorn;negativo conservado,no falloWindows. NoCOW/PT/handlerWindows demostrado.
- REPRODUCTION-AND-GATES-ES.md registra reproducción,identidades,veto de alias/diagnóstico,frentesPareto,puertas yrestricciones. Scripts de verificaciónfinal preparados,no ejecutadosaún.
- Colaúnica24240ha completado tambiénDX4 en r3;continúa esperandoVMajena21588. No duplicar. Cierre18:08:56/fin18:38:56UTC.

## Avance 2026-12-10T18:03:55.053459+00:00
- VMM-PageCommit-actual-PageLock-controls.json retira elstubD288h:48controles ejecutanhelperoriginaljunto conPageCommit,conmarcosdistintos/alias,saturación ypresión0/1. PageLocktraduce la página quecontieneelpunteroPTE,medianteFF800000h;no espor definición elmarcodedatos. ESIpreservado. E35Bhpermanece corte0/1;no residenciaWindows.
- VMM-PageLock-frame-projection-proof.json:4UNSATdirecciones;SATsólo testigo de aliasposible. VMM-PageLock-composed-lock-fields-proof.json:2UNSAT+1SATde efectoscompuestos;distinct1/1,alias2. Unstubretornoéxitosinefectosnoesmodelo universal delhelper. Nose pruebaaliasalcanzableenMe.
- Me11-PageLock-witness-identity.json:5ventanasnuevas yfixupsigualesalVMMinstaladoMe11. W4sóloenRAM,discoreadonly. Noidentidadresidenteinferida. PAGELOCK-COMPOSITION-ADDENDUM.md describeES/ENalcancesycondiciones.
- Snapshot03componentes:4perfiles3072muestras192filas,provisionalr2Am386+R3Am386/DX2/DX4. DX4≈1cicloEQambasvariantes/≈0NEQ. Restantespendientesdelguard.
- Scripts de cierre yreportes preparados;noexperimentonuevoWindows/ISO. Plazoautorizado18:38:56UTC,cierre18:08:56UTC. La colaúnica24240hoy esperaelguarddeotroproyecto ydebedejar deintentarinicioscuandoquedenmenosde300s. No iniciarRF/decoder niMe12 despuésdeese umbral.

## Cierre documental 2026-12-10T18:17:56.205351+00:00
- protected-integrity-closeout.json:63referencias+2Strictcorrectas. Me10-preservation-closeout.json:pack/basecorrectos,RAWausenteintencional,no regenerado. instrument-executables-closeout-integrity.json:2EXEcorrectos.
- component-PIT-coordinator-closed.json:24240/sesión29879 terminó0,queue_closed_budget18:04:03UTC. component-PIT-exit-inventory.json:10PIDspropios,nointerseccióncon2emuladoresajenosactivos. No stop/kill/restartajeno.
- FINAL-REPORT-ES.md/EN.md distinguenconcurrencia/faults/microcost/Windows;report-draftsconserva versiones anteriores. final-report-evidence-review.json:69checks,0fallos,sin repetirexperimentos.
- Recursos último informe:SSD337275731968→314025271296B;R10eacumulado2101923840B ynetosesión195534848B,extremosmuestreados. No RAW/ISO nueva,mediosdescargadosojuegos.
- Pendientes:2AMDCompareExchange,guardCPU/IOS/NICnativos,RF/decoder;Me12presupuesto9000s;runtimeWindows,vida/recuperación/referencias antes deadmisión. No relanzar sin nueva sesión autorizada.
