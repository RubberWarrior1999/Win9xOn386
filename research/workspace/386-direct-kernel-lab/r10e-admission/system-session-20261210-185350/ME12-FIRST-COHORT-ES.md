# Me12: primera cohorte nativa de la nueva sesión

UID `61fb4e3bc9f7f2ce7c883a20487389e1`. Arranque iniciado el 10 de diciembre de2026 a19:03UTC; apagado nativo confirmado a19:52:50UTC. Una instancia, Am386DX40+387,32MiB,CirrusGD5422ISA,640×480×8bits, intérprete86Box7.0. Ensayo sin ventanas visibles, juegos ni modificación de ISO.

Las16 fases alcanzaron el apagado ordinario. El reinicio confirmó un marcador persistente exclusivo y la selección original de los trabajadores lentos. El inicializador de KERNEL32 devolvió4 en ambos arranques. GetSystemInfo identificó386 y el ensayo AC no pudo cambiar AC. Estos resultados corresponden a esta configuración; no certifican todos los procesadores.

No se declara un pase funcional completo: se conservaron tres errores del diagnóstico. Notepad inició y cerró normalmente. Calculator y Paint no estaban en el disco, confirmado tanto en Me11 inmutable como en el disco cerrado. La prueba RO obtuvo la excepción de escritura esperada, pero su predicado exigía un código de terminación propio de otra implementación de Windows. Me devolvióFFFFFFFF.

El archivo de excepción de80bytes verifica firma, versión, UID, PID del hijo, C0000005, acceso de escritura, objetivo y EIP BFF64389 del trabajador original CAS. Sus campos coinciden con el diario. No se alteraron PTE, permisos ni recuperación. Este acceso fallido refuerza el veto a eliminar incondicionalmente la comprobación de escritura de la API pública incluso cuando la comparación no coincide.

Las pruebas seriales realizaron64 llamadas de cada una de las cinco API Interlocked desde el hilo principal. Las256 operaciones de dos hilos pasaron sus verificaciones de resultados y unicidad. Memoria, copia/verificación de256KiB,64 rellenos GDI y medida de texto no añadieron errores. Esto no equivale a estabilidad prolongada ni a representar aplicaciones ausentes.

El contador de instrucciones y las entradas de API coinciden en la fase serial. No hubo pérdidas del observador. En los intervalos2–13 se retiraron77 entradas CompareExchange de VWIN32:45 coincidencias y32 desigualdades. La entrada pública registró78 retiros; el trabajador lento registró77 y un intento abortado por la prueba RO. La variante compacta podría ahorrar aproximadamente90 ciclos locales con el coste Am386 previo de2ciclos por coincidencia. No está integrada, y no se suma ese cálculo como rendimiento conseguido. La variante exacta había resultado aproximadamente neutra en Am386.

Las frecuencias incluyen actividad concurrente de Windows. CR3 se comparte entre procesos: la atribución del hilo principal exige su FS ligado a la entrada firmada. Los contadores de Ring0 no permiten atribuir todos sus retiros a un proceso por CR3. Los tiempos de entrada a retorno son inclusivos, cuantizados y potencialmente solapados. No hay todavía frecuencias de sitios USER,GDI,DIBENG o x87.

La identidad instalada de KERNEL32 es la adaptación Me11 de536576bytes, distinta del archivo540672bytes de la ISO. El ensayo no admite la retirada de4096bytes ni valida la receta mínima sobre la identidad ISO. Se mantienen esas obligaciones separadas.

La auditoría FAT de ambos volúmenes cerrados pasó. Me12 se conserva mediante base congelada más delta25294953bytes; el volumen de datos mediante delta13339006bytes. Ambas reconstrucciones se compararon enteras, byte por byte. No se crearon copias RAW. Las referencias Strict, Me11 y las tres ISO permanecen intactas.

La cohorte R3 tiene UID nuevo, rutas absolutas de accesorios y un predicado RO más fuerte: incluye PID, versión, objetivo asignado, tipo de acceso, EIP, CS y firma de ejecución. Sus18 controles negativos/positivos no reemplazan la ejecución de Windows. Los dos accesorios proceden de la extracción conservada del medio adaptado. La repetición se justifica por esas dos diferencias de configuración del instrumental.

Evidencia: `Me12-closed-disk-and-fault-audit.json`, `Me12-first-cohort-frequency-analysis.json`, los diarios/certificados de `windows/me-system-12`, `RO-diagnostic-R3-regression.json` y checkpoint005. Los resultados iniciales no se reescriben para convertirlos en un pase.
