# VGA.DRV de FE, SE y Me

Se analizaron seis archivos: escritorio y MINI en cada sistema. Se aplicaron 63 cambios en cada archivo de escritorio y ninguno en MINI. Los otros once candidatos del flujo decodificado quedan sin cambiar por AF vivo hacia un retorno/llamada, un límite o flujo sin resolver.

La transformación de dos bytes SHL reg,1 a ADD reg,reg conserva el valor, las otras porciones del registro y CF/OF/SF/ZF/PF. AF es indefinida en SHL; solo se cambia cuando safe_AF demuestra una sobrescritura definida antes de cualquier lectura. Se recorren todos los sucesores conocidos, incluidas ramas; un ciclo sin observación no consume AF. Un límite desconocido, llamada o retorno bloquea la prueba. Se excluyen campos del cargador y entradas solapadas conocidas.

analysis.json conserva las decisiones y los puntos que sobrescriben AF. build.json identifica los 189 sitios aplicados, sus bytes, offsets de segmento/archivo y hashes. tests.json contiene 136.302 entradas de opcodes y 1.024 casos de cadenas reales de cuatro doblados más SBB, además del control LAHF que expone AF. Las pruebas no son una invocación completa de GDI/VGA.

El tamaño de los archivos no cambia. No se cambian accesos de memoria o puertos de vídeo, exportaciones, fixups ni checksum NE (cero en los originales). La selección explícita del CAB de origen impide reemplazar la variante de MINI con el archivo de escritorio. No se observaron escrituras directas con prefijo CS en el flujo decodificado revisado; eso no prueba la ausencia de todo código generado o modificado indirectamente.

El manual del 386 da 3 ciclos frente a 2 para estas formas de registro. No hay medición de FPS ni del escritorio. La mejora solo es aplicable cuando se usa este controlador. Falta la validación gráfica en 86Box. Véase [el informe R5](../README-ES.md) y el [manual de Intel](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf).
