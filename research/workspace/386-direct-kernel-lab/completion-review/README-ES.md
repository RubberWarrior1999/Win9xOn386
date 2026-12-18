# Revisión ampliada de CMPXCHG en FE, SE y Me

La búsqueda produjo trece alternativas de bucles de núcleo incluidas en R4. Dos se descubrieron mediante llamadas indirectas por EDI. Véase [el informe R4](../r4/README-ES.md).

discovery-summary.json y expanded-calls.json documentan el barrido de 4.165 PE, diez llamadas adicionales y los candidatos CMPXCHG8B. raw-summary.json y kernel-segmented-raw-CAS.json registran 3.117 módulos y 369 posiciones adicionales frente a la lista lineal. nested-summary.json y nested-MZ-inventory.json registran 34 contenedores, 1.786 miembros y 52 instancias MZ. NE-expanded.json distingue flujo desde entradas/exportaciones y semillas gramaticales tentativas de tablas limitadas por máscara. WIN87EM-table-tests.json contiene 7.680 escenarios de despacho con instrucciones originales.

previous-pending-CAS-decisions.json conserva las 393 entradas previas con sus estados y evidencia nueva; new-raw-decisions.json revisa las 369 posiciones adicionales y new-call-decisions.json las diez llamadas nuevas. user-CAS-reconciliation.json relaciona las 124 posiciones de usuario con sus decisiones previas, sin convertir condiciones algorítmicas en actualizaciones incondicionales. CMPXCHG8B-decisions.json preserva el ancho y las comparaciones de 64 bits.

**No es una prueba de agotamiento de todos los caminos posibles.** Las interpretaciones locales de operandos y las tablas con entrada no demostrada se etiquetan como tales. Los casos opacos, código generado, entradas superpuestas y paquetes firmados no descodificados conservan su incertidumbre. No se parchearon bytes desconocidos por suposición.

La extracción final de CAB usa nombres de salida derivados de hash. Las rutas originales de los miembros solo se guardan como metadatos; ningún '..' del CAB se usa como ruta de escritura. No quedan miembros de esos CAB sin extraer por tener subcarpetas. Los originales extraídos permanecen en el laboratorio, fuera del ZIP de informes.
