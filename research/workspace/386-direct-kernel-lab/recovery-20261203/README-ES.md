# Documentación completa y recuperación de Windows 98 FE 98 SE y Me

Estado al 3 de diciembre de 2026. Medios actuales: R6e experimental. R7–R9 siguen como investigación. Se conserva una ISO y el último HDD de pruebas existente por sistema; SE no tiene HDD instalado localizable. Las instantáneas de recuperación se deduplican y no necesitan las ISO antiguas.

| Sistema | Español | English | Instrucciones y offsets |
|---|---|---|---|
| Windows 98 FE | [Windows 98 FE completo](98fe/COMPLETO-ES.md) | [Complete report](98fe/COMPLETE-EN.md) | [Catálogo](98fe/OFFSETS.md) |
| Windows 98 SE | [Windows 98 SE completo](98se/COMPLETO-ES.md) | [Complete report](98se/COMPLETE-EN.md) | [Catálogo](98se/OFFSETS.md) |
| Windows Me | [Windows Me completo](me/COMPLETO-ES.md) | [Complete report](me/COMPLETE-EN.md) | [Catálogo](me/OFFSETS.md) |

## Regeneración y comprobaciones

La guía de cada sistema contiene el comando exacto de restore y el SHA-256 esperado. `recover_iso.py list` enumera las 31 revisiones recuperables; `recover_iso.py restore --release ID --output RUTA_NUEVA.iso` las reconstruye. Listar, verificar y restaurar no necesitan dependencias de Python externas. `capture-all` sí necesita PyCdlib y las imágenes presentes durante esta captura.

Las 649 fuentes preservadas se identifican en source-evidence.json. instruction-offset-ledger.json mantiene los registros de dirección sin confundir RVA, offset de archivo, segmento NE y objeto LE. Se separan cambios aplicados, prototipos y candidatos rechazados.

ISO-capture-verification.json verifica las 31 instantáneas; ISO-actual-regeneration-tests.json registra la escritura exacta de las tres actuales. cleanup-report.json y cleanup-plan.json describen los archivos eliminados y conservados. Las afirmaciones de conservación de informes históricos corresponden a su fecha y quedan sustituidas por el estado de limpieza actual.

El paquete ZIP de documentación excluye los blobs de Windows, las ISO y los HDD. La carpeta local iso-recovery es necesaria para restaurar imágenes y debe conservarse. El inventario recovery-store-inventory.json permite respaldarla aparte sin duplicar las revisiones completas.
