# VWIN32 CompareExchange: variante Performance de32bytes

Estado:contrato local demostrado; sin admisión, modificación de Windows o ISO.

FE/SE:objeto1:1B18h;Me:objeto1:1B20h. Las tres versiones contienen el mismo bloque32B.

Original:`8b5424048b74240c8b5c24108b4c24148b063bc175048bc1891e89421cc21400`

Alternativa:`8b5424048b74240c8b5c24108b4c24148b4426003bc17502891e89421cc21400`

La carga en+10h cambia de `8B06` a `8B442600` (`MOV EAX,[ESI+0]`,SIB sin índice,DS). CMP pasa de+12h a+14h;JNE de+14h a+16h y usa desplazamiento02h. Se elimina MOV EAX,ECX original+16h sólo por la condición de igualdad. El store al objetivo(+18h),el store Client_EAX(+1Ah) y RET14h(+1Dh) conservan direcciones y bytes. La carga también conserva su dirección. Registros completos,FLAGS y orden de accesos se comparan sin mapa deEIP.

Evidencia:51UNSAT normales;51UNSAT con memoria común arbitraria antes de cada acceso;1.224 pares de máquina,17layouts por sistema,incluidos alias,páginasRO,ausentes y fronteras. El modelo de interferencia conserva registros/flags/código del entorno y no demuestra accesos físicos partidos ni atomicidad nueva.

Revisión de entradas reutiliza el CFG ya verificado(101entradas Win32 y DDB):0referencias conocidas a+10h..+17h. Persisten15transferencias sin resolver por versión y observadores externos; no se interpreta ausencia de coincidencias como cierre global.

Se ejecutó enRAM el banco preparado:8controles y384slots conIOsintética. No son medicionesPIT. Se compararán igualdad/desigualdad por separado,alineaciones0/8,cinco perfiles,A/A yABBA/BAAB,con ambos cuerpos y llamadores en las mismas direcciones. La ROM añade unRET inalcanzable común tras los32bytes; ese byte no forma parte de una modificación del módulo.

El manual Intel80386 da2ciclos para MOV registro/registro. Quitar esa instrucción no certifica2ciclos netos:la carga usa dos bytes más y debe medirse su coste deSIB/disp8 y prefetch,sobre todo en la rama desigual. Referencia:https://www.scs.stanford.edu/05au-cs240c/lab/i386/MOV.htm

Pendiente:medición nativa de cinco perfiles,frecuencia por camino dentro deWindows,entradas indirectas/lecturas de código completas,decodificación/recuperación Windows,excepciones físicas partidas y regresiones. Los contadores de Me12 preparados incluyen entrada del worker,MOV de igualdad y ambos stores,pero sus cifras aún no existen; no se inventan pesos. No se cambian perfiles486/superiores ni referenciasStrict.

Reproducción,sin VM:source/prove_win32_compare_exact32.py;source/qualify_win32_compare_exact32.py;source/prove_win32_exact32_interference.py. PreparaciónPIT:source/prepare_win32_exact32_pit_r2.py(ya creado,no sobrescribir);preflight:source/qualify_win32_exact32_pit_memory_r2.py. Las fuentes anteriores y sus negativos se conservan. No ejecutar directamente generated_win32_exact32_pit.py:requiere coordinador compartido original,después de las prioridades activas.
