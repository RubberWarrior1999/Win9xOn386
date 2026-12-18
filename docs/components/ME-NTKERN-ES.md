# NTKERN de Windows Me, revisión 1

[English](ME-NTKERN-EN.md). La receta principal genera directamente la revisión actual desde el componente original exacto. Conserva el original y utiliza una salida nueva:

```sh
python tools/apply_component.py patches/r6e/me-ntkern-vxd-c2defa5d250d.json local/stock/NTKERN.VXD --output local/current/NTKERN.VXD
```

SHA-256 de entrada: `ab2d01dd05f9dbd3c09970c4b69702826701c166684a53b72f221ee19a66b950`.

SHA-256 de salida: `c2defa5d250def9b72032c322b58f7e35eb83c482db2b249fdb49cdb23bee956`. Ambos archivos ocupan 203.994 bytes. El aplicador verifica los hashes y rechaza sobrescrituras.

Se conservan el selector de CPU y el fallback del 386. La ruta nativa para 486 y superiores contiene MOV en el offset F860 del objeto 1, LOCK CMPXCHG en F862, JNE F862 en F866 y JMP EE24 en F868. El RET permanece en EE24. Los bytes del offset físico 16866 son `75 FA E9 B7 F5 FF FF`. El auxiliar siguiente, en F870, las dimensiones de los objetos LE y los fixups permanecen intactos.

La receta directa se reprodujo con el original privado y coincidió byte a byte con la salida probada. Los modelos de componentes cubrieron 3.840 pares original/actual, 1.536 casos del selector con resultados ID/AC/CPUID proyectados y 108 controles pareados de fallos de permisos y reanudación. Los tests portátiles comparan registros completos, banderas y memoria bajo interferencia finita. Utilizan Unicorn 2.1.4 y no acreditan por sí solos COW, vida útil de objetos ni concurrencia entre controladores dentro de Windows.

Quedan pendientes las pruebas en los modelos de CPU de 86Box y la integración dentro de Windows. La comprobación previa de la prueba sin ventanas detectó una VM activa y evitó iniciar otra. Las ISO y los discos instalados permanecen intactos. Para reconstruir medios privados, utiliza este componente antes de empaquetar los CAB, verifica el hash tras extraerlo y valida por separado la cadena CAB completa, la instalación y el arranque.

Conserva el componente original y tu checkpoint privado de medios/discos para revertir. El repositorio público no incluye binarios de Windows, ISO ni imágenes de máquinas virtuales.
