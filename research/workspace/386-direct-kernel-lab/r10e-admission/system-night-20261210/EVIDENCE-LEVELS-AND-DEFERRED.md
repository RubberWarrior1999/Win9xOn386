# Alcance de la evidencia / Evidence scope

Una prueba SMT cierra únicamente su fórmula y precondiciones. Ejecutar bytes originales en Unicorn no equivale a ejecutar Windows. Un banco PIT en 86Box mide el modelo del emulador; tampoco demuestra rendimiento físico ni frecuencia dentro de Windows. La identidad instalada o en disco no acredita por sí sola residencia, permisos o alcanzabilidad durante la ejecución.

SMT establishes the encoded formula under its stated assumptions. Unicorn byte execution, native 86Box ROM execution and actual Windows execution are separate evidence classes. On-disk identity does not establish runtime placement, permissions, residency or reachability. No new Windows candidate was admitted in this session.

|Familia / Family|Prueba local / Local proof|ROM/86Box nuevo / New ROM results|Windows nuevo / New Windows results|Pendiente / Remaining|
|---|---|---|---|---|
|VWIN32 CompareExchange exact32|51UNSAT normales,51interferencia;1.224pares de memoria|Am386,DX2,DX4;cohorteR2separada/provisional|Ninguno / None|Entradas,fetch/residencia,recuperación,colocación yfrecuencia|
|VWIN32 compact30|Endpoint yfallos conmapaPC separado|Mismos tres modelos;≈2ciclosEQAm386|Ninguno / None|PCdefallos cambiados;2bytes aún no certificados libres|
|KERNEL32 Me: receta mínima|26Bdeventanas+checksum;guard12UNSAT;controles públicos240+60|Coste delguard/API completa pendiente|Ninguno / None|Detección/despacho reales,entradas privadas,pila yregresión|
|FLAGS: LAHF/SAHF ysin guardado|Contratos deFLAGS/AH/OF condicionales;negativos preservados|5 perfiles, 1.200 muestras;no sustitución universal|Ninguno / None|Aplicación en sitios cuyos contratos completos cierren|
|IOS14|Equivalencia local,pila viva yRF;residuo privado negativo|BancoPITyRF/DR preparados,no ejecutados|Ninguno / None|Observadores,entradas,asincronía,fallos ytemporización|
|NIC1394:4360h|384pares con escritores abstractos,16de vida local,16de reintentoRO|Coste R4/alternativa pendiente|Ninguno / None|NDIS,lifetime,recuperación,binding yfrecuencia|
|Seis CAS KS/NIC conCLI|Normales locales ynegativosNMIgenéricos;sin exclusión global|Sin admisión ni asistencia nueva|Ninguno / None|Escritores reales,hooks,alias,memoria,atomicidad yvida|
|PageCommit/PageLock|48controles compuestos;proyección4UNSAT;campos2UNSAT+SAT|No campaña nativa Windows del asignador|Ninguna ejecución; identidad en disco de 5 ventanas|E35Bpresión,apertura,frame-in,init,lifetime yfallos anidados|
|Observador USE32|COFF74funciones/54datos ycontroles instrumentales|258.342 retiros exactos en Am386|Enlace aWindows sólo cualificado sintéticamente|Me12real,CR3/contextos yfrecuencias|
|FATyreferencias|Auditor estructural yhashes decontenido|No prueba de rendimiento|Discos cerrados leídos;ningún nuevo arranque|Regresión funcional completa de futuras variantes|

Las frecuencias de generación de código y de ejecución son magnitudes diferentes. Esta sesión no produjo ninguna frecuencia Windows nueva de los candidatos. Los contadores del control positivo cuentan sus instrucciones de prueba, no invocaciones de API dentro del sistema operativo. No se rellenan esos coeficientes con cero ni con tasas de un juego histórico.

Generation counts and execution counts are different. The positive observer control counts its own test instructions, not Windows API invocations. No candidate Windows frequencies were produced. Missing coefficients remain unknown; historical game cohorts are not a controlled system-wide A/B comparison.

Los ensayos con escrituras RO conservan las diferencias de contexto. La reparación externa del fixture es una hipótesis, no una implementación de COW. En PageLock, el SAT de alias inicial era sólo un testigo de direcciones posibles; la prueba posterior compone los efectos de memoria. No se estableció alcanzabilidad de ese alias ni una carrera NDIS prematura en Windows Me.

RO-fault controls preserve differing fault contexts. Fixture permission repair is a hypothesis, not COW implementation. The first PageLock alias SAT was an address witness; the subsequent proof composes memory effects. Neither actual Windows alias reachability nor premature NDIS callback reachability was established.

La línea Strict se conserva como referencia. Performance puede cambiar fronteras TF y número de instrucciones, pero eso no autoriza diferencias funcionales de memoria, excepciones, atomicidad o recuperación. Las ISO siguen siendo R6e experimental; reconstruirlas exactamente no convierte los candidatos pendientes en cambios integrados.

Strict stays preserved. Performance permits changed TF boundaries and instruction counts while retaining functional memory, exception, atomicity and recovery guarantees. Byte-exact R6e recovery does not integrate deferred candidates or establish a newly stable release.
