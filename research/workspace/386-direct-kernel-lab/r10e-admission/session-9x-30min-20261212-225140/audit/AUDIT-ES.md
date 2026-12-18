# Auditoría transversal de arranque y selectores

## Alcance del grafo estático

Se verificaron los hashes de 45 informes LE v3 y sus fuentes. Se partió del EIP LE, control DDB y raíces de servicios, distinguiendo 16/32 bits por objeto. Las hipótesis de inicio en cero de objetos USE16 se mantuvieron en un grupo aparte. Los 21 EIP LE USE16 entre 29 objetos ejecutables USE16 no produjeron coincidencias de las familias buscadas. El análisis de arranque MZ se hizo por separado. No se decodificó el DWORD de servicio después de INT 20h como instrucciones de VxD.

|Sistema|Módulos|Nodos incluyendo hipótesis|Nodos VMM nuevos por EIP frente a raíces DDB de este analizador|Sitios post-386 en grafo directo|Firmas sin raíz / internas / en frontera|
|---|---:|---:|---:|---:|---|
|FE|15|89 340|7 665|21|20 / 11 / 0|
|SE|15|90 729|7 665|23|25 / 11 / 0|
|Me|15|89 565|6 925|31|27 / 13 / 7|

Los 75 sitios USE32 no muestran solapamiento ni fixup en la instrucción dentro de este grafo. Son **coincidencias estáticas condicionales**, incluidas las protegidas por comprobaciones. Las 114 firmas crudas tienen alcance distinto, limitado a CMPXCHG, CMPXCHG8B, XADD, BSWAP e INVLPG. Los cinco CMPXCHG y dos XADD de Me en frontera ya constaban en DDB stock. La tabla no incluye los cuatro WBINVD resueltos posteriormente por tabla ni las rutas generadas por los parches. La lista de sitios y familias aparece en `summary.json` y los testigos en `*-roots.json`. Se omiten saltos indirectos sin destino certificado. Los gráficos admiten llamadas que regresan y ramas no necesariamente tomadas.

## VMM y el cargador DOS

Los certificados de las ISO vinculan los prefijos completos de DOS analizados. En la parte LE coinciden bytes y fixups de 11/11 ventanas FE, 11/11 SE y 11/12 Me respecto a las referencias iniciales. En Me sólo difieren ocho bytes en 18:1D70–1D77 de la ventana examinada. Su selector lleva al helper 5E30 en el perfil 386, y a 5EF0 → 1D78 → 1D7C en la ruta nativa. Se verificaron 128 trayectos sintéticos con parada previa a la operación compartida. Este selector de VMM es distinto del de NTKERN. No se certificó la atomicidad del helper.

|Elemento|FE y SE|Me|
|---|---|---|
|Campo DOS y posición inicial de archivo|DS:D6, 94F6|DS:F6, 8C76|
|Prueba de ID y OR 10h|1903, 191D|1081, 109B|
|Dirección reconstruida|DS×16 + 30h + A6h|DS×16 + 4Ch + AAh|
|Consumidor y escritura de flags|5:05B0 y 5:0607|21:1021E y 21:10275|
|Llamada directa al inicializador|5:0A00 → 15B2|21:10674 → 111FC|
|Llamada directa al consumidor de 1ABh|5:0DC9 → 07B8|21:10A50 → 10428|
|Servicio 1ABh|13:11F6 FE, 13:121E SE|6:1153|
|CPUID posterior condicionado|5:0816|21:1048C|

Los campos iniciales son cero en la imagen y no reciben una reubicación MZ. En las escrituras directas identificadas sólo el OR de la prueba cambia el bit 4. El indicio `0F A2` en FE/SE DOS 1AF2 cruza el final de un CALL y el inicio de MOV. El bloque de 31 bytes del sondeo pasó 140 casos por sistema con lecturas de flags proyectadas. Hay 5 UNSAT y 3 SAT por sistema en `*-producer.json`. Se conservaron los negativos de bit residual, cambio de otro bit de EFLAGS y etiqueta no nula de nivel bajo. La comparación del sondeo se realiza sobre todo el XOR, no exclusivamente sobre ID.

En los fragmentos USE32, para los 128 valores de entrada con 10h limpio se obtienen 80000000h y características cero. Dos CF de entrada por estado dan 256 controles por versión. 1ABh devuelve CF=1 y EAX=0, lo que salta el CPUID posterior. Se probó el caso adverso de etiqueta cero, que sí deja pasar al CPUID. Me omite también los cuatro MOV CR4 de ese bloque. El grafo intraprocedimental de cada entrada LE comprueba que la escritura domina la llamada al inicializador y ésta domina la llamada directa al consumidor. Siguen abiertas las otras entradas por puntero, seis llamadas anteriores por sistema, conservación de DS, alias, efectos de callbacks, estado real de ID, mapeo y orden global.

## Servicio VMM 1B5h

Con los fixups de tabla de FE y Me y comparaciones directas de SE, 24 controles de despacho por sistema separan el caso 0 de los demás. WBINVD aparece en FE 1:4984/49A8, SE 1:49B8/49DC y Me 19:0D43/0D67. Los siete candidatos literales VMM invocan 5 o 13. No demuestran ejecución del caso cero. No se ejecutó WBINVD. El candidato INVLPG Me 19:0D23 carece de fixup directo al inicio y de CALL/JMP rel32 local identificado. Se conserva pendiente, sin clasificarlo como código muerto.

## Reproducción y conservación

Desde esta carpeta usar Python con `-B`. Orden de scripts para una reproducción justificada en copia privada con la misma jerarquía de proyecto:

1. `boot.py`, `summary.py`, `windows.py`, `services.py`, `also.py`, `callers.py`, `order.py`.
2. `guards.py`, `dispatch.py`, `producer.py`, `realmode.py`, `bound.py`, `actual_selector.py`.
3. `retry.py`, `me_entry.py`. Para revisar sin repetir pruebas, usar `verify.py`.

Los scripts usan las dependencias locales y el lector LE v3. No generan ejecutables ni imágenes. `checkpoint-01.json` fija la primera etapa y `INTERRUPTIONS.md` incluye dos incidencias previas del ensayo. No se recuperaron bytes certificados ni se eliminó ningún trampolín de los medios.

