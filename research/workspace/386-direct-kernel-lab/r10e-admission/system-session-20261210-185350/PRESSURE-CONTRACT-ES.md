# Presión de memoria: composición y candidato nuevo

La ampliación ejecuta instrucciones originales de VMM de Me en Unicorn. No se ejecutó un nuevo manejador Windows ni se reparó una PTE real. Las ISO y referencias permanecen intactas.

Se añadieron 14 escenarios del trabajador `1:E35B`, el ayudante `1:10228` y la rama sencilla de `1:C22D`. Se conservaron explícitamente dos cortes: la respuesta del proveedor `VCache 048B:0012` y los efectos internos de `1:BF13` más allá de su ABI. Después, 48 controles enlazaron esos cuerpos con PageCommit y el PageLock original. La asignación inicial, el resultado de frame-in, la apertura recursiva y la selección de la rama de PTE siguen siendo entradas del fixture.

El retorno no describe todo el efecto. Tras una recuperación parcial, puede devolverse cero aunque ya haya cambios en la contabilidad y una palabra PTE sintética. La rama de respuesta inválida del proveedor limpia `1:6684`; E35B lo decrementa después y el fixture observa `FFFFFFFF`. No se clasifica esto como fallo de Windows: faltan las invariantes y el comportamiento real del proveedor. Se rechaza usar un simple resultado booleano para certificar todo el estado.

Tres consultas SMT dieron UNSAT y dos negativos dieron SAT. Entre ellos está el contraejemplo que impide convertir sin precondiciones dos SUB consecutivos y JBE en una comparación con una suma: el segundo SUB sobrescribe CF y un desbordamiento anterior cambia la interpretación. El JSON conserva entradas concretas y la regresión del contraejemplo.

Un candidato Performance de siete bytes surgió de esta misma ruta:

| Campo | Original | Alternativa |
| --- | --- | --- |
| Región lógica | VMM objeto 1, E363h–E369h | Misma región |
| Bytes | `8B C7 4F 85 C0 74 2F` | `85 FF 8D 7F FF 74 2F` |
| Instrucciones | MOV EAX,EDI; DEC EDI; TEST EAX,EAX; JZ E399 | TEST EDI,EDI; LEA EDI,[EDI-1]; JZ E399 |

El salto sigue en E368h y el siguiente INC de memoria en E36Ah. Dos pruebas SMT cierran los flags definidos, EDI, la condición del salto y la reconvergencia de EAX bajo su vivacidad explícita. Un SAT conserva la diferencia de EAX intermedio: no es candidato Strict. AF queda indefinida por TEST en ambas rutas; no se promete una nueva definición arquitectónica.

Los 14 pares de ejecución del fixture profundo tienen iguales registros, flags, memoria y eventos finales. Cuatro pares adicionales inyectan fallos de lectura/escritura y reintentan desde el contexto anterior a la instrucción; la reparación de permisos sucede fuera del hook de acceso inválido. En dos puntos EAX difiere mientras está muerto y se vuelve a definir antes de su uso. Son controles sintéticos de reinicio, no certificación de recuperación Windows.

El grafo previamente cualificado contiene una entrada conocida al bloque, el salto de vuelta desde E391h, y no encuentra entradas interiores, fixups ni lecturas conocidas sobre esos siete bytes. El módulo conserva 102 transferencias sin resolver. La firma equivalente no aparece en FE/SE; no se extrapola el candidato a sus VMM.

El manual del 80386 asigna dos ciclos a cada [MOV de registro](https://www.scs.stanford.edu/05au-cs240c/lab/i386/MOV.htm), [DEC de registro](https://www.scs.stanford.edu/05au-cs240c/lab/i386/DEC.htm), [TEST de registro](https://www.scs.stanford.edu/05au-cs240c/lab/i386/TEST.htm) y [LEA](https://www.scs.stanford.edu/05au-cs240c/lab/i386/LEA.htm). La suma teórica pasa de seis a cuatro, con el salto común aparte. No son ciclos medidos ni rendimiento conseguido.

El nuevo banco local prepara A/A, B/B y A/B, entradas cero/no cero y alineaciones 0/3. Conserva el desplazamiento JZ 2Fh, añade terminales comunes de prueba y deja el relleno INT3 sin ejecutar. Sus 12 controles y 576 slots pasaron en RAM con I/O sintética. El PIT nativo y los cinco perfiles permanecen pendientes y subordinados a Me12 y a los bancos anteriores.

El observador de memoria nuevo pasó diez controles de procedencia, bytes, fixups y páginas ausentes. Está preparado para enlazar servicios y hasta diez sitios VMM sin provocar carga de páginas. Aún no produjo ninguna frecuencia Windows. No se reutiliza el banco activo de Me12 para fingir esas frecuencias.

Estado: sin admisión, sin bytes de archivo recuperados, sin parche Windows aplicado. Faltan entradas y observadores globales, bytes/residencia vivos, recuperación Windows, frecuencia, PIT y regresiones. Las evidencias están en los archivos `VMM-pressure-*`, `VMM-PageCommit-through-cache-worker-controls.json`, `pressure-loop-PIT-*` y `live-memory-observer-qualification.json` de esta sesión.
