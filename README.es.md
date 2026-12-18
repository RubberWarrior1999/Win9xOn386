# Win9xOn386

Elige sólo la ISO original compatible: el paquete de parche, la detección del sistema, el arranque y las rutas nuevas están integrados.

**Aplicación portátil para Windows:** descarga el EXE autónomo desde
[Releases](https://github.com/RubberWarrior1999/Win9xOn386/releases).
No requiere instalar Python. Anfitrión Windows 10/11 x64; perfiles experimentales.
[Uso y reconstrucción](tools/win9x-builder/STANDALONE.md).

La aplicación Windows prepara medios nuevos fuera de línea desde la ISO original exacta y verifica los CAB y toda la ISO: [Win9xOn386 con ventana y CLI](tools/win9x-builder/README.es.md). Las ISO completas de FE, SE y Me pasaron la verificación; FE se construyó por etapas reutilizando CAB idénticos ya verificados. Sigue pendiente validar una instalación limpia invitada.

Parches experimentales de compatibilidad con Intel 80386 e investigación de optimización binaria para **Windows 98 FE, Windows 98 SE y Windows Me**.

[English](README.md) · [Estado actual](docs/STATUS.md) · [Catálogo de componentes](docs/COMPONENTS.md) · [Índice de lectura](docs/RESEARCH-INDEX.md) · [Aplicar componentes](docs/PATCHING.md) · [Investigar y reproducir](docs/RESEARCH.md)

Este repositorio reúne los fuentes, modificaciones, offsets, detección del procesador, pruebas, contraejemplos, investigación gráfica y mediciones de los tres proyectos. Comprende R6e y las investigaciones posteriores R7–R10e. Los documentos históricos conservan sus afirmaciones y fechas originales. El estado actual se explica en la guía enlazada.

**El proyecto es experimental y conserva defectos pendientes.** R6e es la revisión de los medios retenidos. Las optimizaciones posteriores no se integran automáticamente. No se ha demostrado una instalación limpia completa de todas las variantes actuales, estabilidad prolongada ni una mejora reproducible del rendimiento global de Windows. La receta principal de NTKERN.VXD de Me incluye directamente la revisión actual del componente.

En FE y Me existen evidencias de instalaciones y pruebas privadas concretas. La última prueba Me12b llegó al reinicio y al apagado nativo, con un tiempo de espera al cerrar Paint. No equivale a validar una instalación nueva de la ISO R6e. En SE se conserva la evidencia de la instalación histórica, pero faltaba su disco instalado durante el perfilado más reciente.

Los aplicadores portables usan Python 3.10 o superior y su biblioteca estándar.

```sh
python -m unittest discover -s tests -v
python tools/read_research.py COMPLETO-ES.md
python tools/read_research.py instructions-offsets.json
```

El índice `patches/r6e/index.json` identifica las recetas disponibles. El aplicador exige el tamaño y SHA-256 exactos del componente original, verifica el resultado y escribe sólo en un archivo nuevo.

```sh
python tools/apply_component.py patches/r6e/RECETA.json local-media/ORIGINAL --output local-output/MODIFICADO
```

Los nombres del ejemplo deben sustituirse por los de una receta real y su componente. Las recetas reconstruyen componentes individuales a partir de las referencias locales retenidas. Para preparar los medios completos, utiliza el constructor Windows enlazado arriba.

`research/workspace/` conserva fuentes y documentos legibles. La evidencia generada de mayor volumen está en `research/archives/`. El índice comprimido `research/provenance.json.gz` registra las rutas y los hashes originales y publicados. `tools/read_research.py` permite buscar y extraer un documento verificado sin ejecutar sus fuentes. Se documentan también los archivos omitidos y las redacciones.

Se conservan las distinciones entre pruebas formales, simulaciones de componentes, mediciones del intérprete de 86Box y observaciones dentro de Windows. Los resultados de un perfil de CPU no demuestran el rendimiento de otro ni del equipo físico. Strict y Performance mantienen sus obligaciones propias de memoria, excepciones, concurrencia y privilegios.

Para reproducir las instalaciones hacen falta medios propios de Windows, dependencias externas y la configuración documentada del laboratorio. Las ISO, los ejecutables completos de Windows, el almacén CAB, los discos de VM, claves de producto, ROM y registros de autenticación permanecen fuera de la publicación. Muchos fuentes históricos conservan rutas y dependencias locales y requieren preparar una copia privada del entorno.

El código, las herramientas y la documentación propios del proyecto se publican con [licencia MIT](LICENSE), elegida por su propietario. El material de Microsoft y las dependencias externas conservan sus condiciones. Consultar [NOTICE.md](NOTICE.md).
