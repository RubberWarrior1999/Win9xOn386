# Diagnóstico de ejecución

La primera prueba de guards.py omitió importar re y terminó antes de ejecutar las pruebas. Tras corregir la importación pasaron FE y SE. Me se detuvo antes de ejecutarse porque el intervalo de evidencia empezaba 12 bytes antes de la rutina e incluía un fixup anterior. Se delimitó la lista por PC inicial y se probó sólo Me. Ningún intento se contó como fallo del invitado. Se preservaron los resultados de FE y SE.

La búsqueda inicial por DDB deja dos WBINVD por resolver en FE y dos en Me. dispatch.py reconoce el salto por tabla y lo contabiliza por separado en lugar de modificar los conteos históricos. La diferencia de R6e en Me 18:1D70 no se descarta. Se estudia separadamente.

