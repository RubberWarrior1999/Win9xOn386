# FLAGS: mediciones descriptivas del modelo86Box

Los valores positivos son ciclos ahorrados por operación; los negativos son regresiones. USE32, intérprete, mismo cuerpo y llamador por variante,256iteraciones y despliegues1/4/16. La tabla muestra despliegue16; todos los casos,distribuciones y controlesA/A permanecen en el JSON y en los resultados crudos.

|Caso|Am386 DX40|Intel486DX2|IntelDX4|Am5x86/133|Am5x86/160|
|---|---:|---:|---:|---:|---:|
|AA_SAVE32|0.000|0.000|0.000|0.000|0.000|
|LAHF_AH_and_OF_dead|2.996|3.001|3.008|3.001|3.012|
|no_save_CF_OF_dead|8.995|9.003|9.003|9.003|9.003|
|LAHF_save_EAX_OF_dead|-3.000|1.009|1.003|1.009|1.015|
|LAHF_SETO_full_arithmetic|-9.003|-3.997|-3.990|-3.983|-3.994|

EnAm386, ahorrar el guardado exige demostrar AH/OF muertos según el caso. Conservar EAX mediantePUSH/POP elimina el beneficio y produce una regresión en este banco. La secuenciaSETO de conservación aritmética también resulta más lenta. El mismo supuesto no se transfiere a486:los costes medidos cambian por perfil.

El ahorro deLAHF/SAHF sin conservarEAX es de≈3ciclos del modelo,frente a4ciclos por la suma de las tablas del [manual80386 LAHF](https://www.scs.stanford.edu/nyu/04fa/lab/i386/LAHF.htm),[SAHF](https://www.ardent-tool.com/CPU/docs/Intel/386/manuals/prref386/SAHF.htm),[PUSHF](https://www.scs.stanford.edu/nyu/04fa/lab/i386/PUSHF.htm) y[POPF](https://www.scs.stanford.edu/nyu/04fa/lab/i386/POPF.htm). Se investigará la diferencia del modelo; no se presenta como dato de hardware.

No es una mejora medida deWindows. La vivacidad,las condiciones de pila/memoria y las excepciones siguen pendientes para cada sitio real. No se aplicó ningún binario ni se modificó unaISO. Pendientes:ninguno en este banco.
