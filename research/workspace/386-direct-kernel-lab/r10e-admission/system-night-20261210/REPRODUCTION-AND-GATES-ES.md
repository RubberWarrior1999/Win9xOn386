# Reproducción y continuación de la sesión integral

La sesión original comenzó el 10 de diciembre de 2026 a las 05:38:56 UTC. La extensión explícita añade cinco horas: cierre de experimentos a las 18:08:56 UTC y plazo final a las 18:38:56 UTC. `SESSION.json` es histórico e inmutable; `SESSION-EXTENSION-01.json` y `source/effective_session.py` definen el plazo efectivo. Esto no autoriza otra sesión después del plazo.

## Recuperar el estado, sin duplicar procesos

Leer `CURRENT-STATE.md`, `RESEARCH-QUEUE.json`, `INTERRUPTIONS.md`, el checkpoint más reciente y sus snapshots de estado. Consultar el PID propio y `process.json` de cada caso antes de considerar un relanzamiento. El último coordinador de esta sesión es `source/queue_component_pit_campaign_r2.py`, PID24240, sesión de herramienta29879. El PID puede dejar de existir al cerrar la cola; no es una orden de relanzamiento. Los estados vivos no son certificados inmutables.

El coordinador adquiere el guard original de `Windows31-RealMode/tools/vm_guard.py` antes de cada caso y comprueba la ausencia de otras VM. No basta con ese guard para certificar que otro proyecto no inició una VM durante el intervalo: se conserva la cualificación del anfitrión por caso. No detener procesos ajenos. No iniciar un segundo coordinador mientras el primero permanezca activo. Las comprobaciones de salida usan el PID de nuestra VM, no la disponibilidad global del anfitrión.

## Verificar, sin repetir ensayos aceptados

Desde PowerShell, sustituir `N` por esta carpeta y usar un nombre de salida nuevo:

```powershell
python -B -X utf8 "$N/source/verify_checkpoint_chain_v2.py" nueva-verificacion
python -B -X utf8 "$N/source/reverify_protected_closeout.py" nueva-integridad
python -B -X utf8 "$N/source/summarize_session_storage.py" nueva-medicion-almacenamiento
```

Estos programas escriben sólo sus informes y muestras de recursos; no reconstruyen ni reparan discos. La verificación Strict descomprime incrementalmente sin guardar RAW. El segundo programa compara los archivos protegidos, manifiesto Me11, bases, packs y destinos con los hashes del inicio. La igualdad de esos tres insumos conserva la evidencia de reconstrucción completa ya aceptada; no se repite esa prueba sin un cambio que la justifique.

`source/analyze_component_pit.py NN` genera una nueva instantánea descriptiva con ese sufijo, sin relanzar VM. Conserva muestras crudas, A/A, despliegues1/4/16, ABBA/BAAB, medianas, MAD, IQR, percentiles, identidad de bytes y cualificación de interferencia. No sobrescribir instantáneas anteriores. Un resultado de ejecución ROM no es una frecuencia Windows.

Muchos programas históricos de pruebas abortan si su archivo de salida ya existe; algunos antiguos lo sobrescribirían. No ejecutarlos indiscriminadamente sobre esta carpeta. Una repetición técnicamente justificada necesita nuevo UID, directorio y manifiesto, conservando los resultados anteriores y verificando otra vez las dependencias y el presupuesto.

## Identidades e instrumentos

El ejecutable original fijado para FLAGS es `../integration-round2/emulator-guid-bind/app/86Box-win9x-profiler.exe`, SHA256 `e8396f3342d5e0faab8b8ebdc785ae268790edc62e5202485a8ebbad43d2b7db`.

El observador privado USE32 es `emulator-use32-counters/app/86Box-win9x-profiler.exe`, SHA256 `411e12a350b67f9d76d3b71af13e47d68b14290b6b68d1294e787057c6b3de2b`. Sólo amplía el filtro de modo del instrumental. Los objetos CPU permanecen intactos; la cualificación COFF compara74funciones y54datos y el control nativo contó258.342PUSHFD exactos, sin overflow ni abortos. El ejecutable del proyecto y sus fuentes originales no se reemplazaron.

Los bancos preparados y sus cualificaciones están en los informes `*-PIT-preparation*.json` y `*-PIT-in-memory-qualification*.json`. No hay que confundir preflight Unicorn con temporización real del modelo. Las imágenes de1,44MB son bancos ROM privados sin HDD Windows; las pruebas son sin ventanas visibles. Los callbacks suministrados en los modelos están declarados como cortes explícitos, no como implementación real de Windows.

## Puertas de integración

|Familia|Contrato local disponible|Puertas que permanecen abiertas|
|---|---|---|
|VWIN32 CompareExchange exact32|Registros/FLAGS/memoria local, interferencia modelada, fallos de datos con PC conservado|Entradas calculadas, fetch/residencia, colocación real y recuperación Windows; medir todos los perfiles|
|VWIN32 compact30|Mismo resultado normal y controles de fallos con mapa de PC;2bytes potenciales|Los PC de accesos cambian; falta certificado de recuperación y de espacio libre. No convertir los2bytes en relleno reutilizable certificado|
|KERNEL32 Me, restauración mínima|Cuatro ventanas26B+checksum, campos/auxiliares/permisos conservados; controles de capacidad y comparación fallida|Detección y despacho reales en Windows, entradas privadas/indirectas, excepciones de pila y regresión. Los auxiliares conservados no se declaran obsoletos|
|KERNEL32 Me, restauración completa|Receta inversa en RAM reproduce stock;4096B potenciales|Además, permisos de `.rsrc`, imagen/secciones y referencias a la página retirada. No confundir con restauración mínima|
|IOS14|Equivalencia normal bajo contrato de pila y RF, archivos completos stock en las tres ISO|Observadores, entradas, vida/residencia de pila, asincronía, fallos y control RF nativo; temporización pendiente|
|NIC1394:4360|Proyección LOCK OR+success FLAGS, destino y máscara locales, 384controles con escritores, alineación y límites condicionales|Vida real del objeto/parent, NDIS, binding/frecuencia, referencias y recuperación. Mantener diferencias de contexto de fallo|
|Seis CAS KS/NIC con CLI|Controles normales y contraejemplos NMI genéricos preservados|No se ha demostrado escritor NMI real sobre el objeto, pero tampoco exclusión global de hooks/alias. CLI no excluye NMI; no admitir por reintento|
|DIBENG y catálogo aritmético|Inventario histórico260variantes y22prioritarias, contratos locales y Pareto|Mantener vetos de plantillas/lectores, fixups, entradas y recuperación; la depuración flexible no elimina esas obligaciones|

Ningún candidato nuevo se ha integrado durante esta sesión. No hay ahorro aplicado de bytes, trampolines o memoria residente que pueda atribuirse a ella. Sin frecuencias dinámicas Windows no se inventan coeficientes de beneficio acumulado ni se fuerza una solución no vacía de selección entera.

## Continuación de Windows

Me12 está preparado, pero no ejecutado. Su presupuesto mínimo de9000segundos dejó de caber a las15:38:56UTC; no reducirlo para producir una validación parcial presentada como completa. No se movieron `../windows/me-apps-11/disk.img` ni `../windows/fe-appdata-8/disk.img`. Una futura sesión expresamente autorizada debe verificar el par cerrado, espacio y exclusión antes de reutilizarlo, sin copiar otro RAW completo.

La carga `guest-system-r2/R10EUX.EXE` tiene16fases sin juegos: capacidades, Interlocked serial y concurrente, memoria, archivos, aplicaciones, GDI, AV esperado del hijo, recursos, reinicio, persistencia y apagado. El controlador más reciente preparado es `source/run_system_workload_ext4_init_r3_callbacks.py`. No hay resultados nuevos de arranque, escritorio o estabilidad atribuibles a esa carga.

Quedan preparados aparte los controles RF/DR0/DR6 (`source/rf_retirement_rom_r3.py`) y la calibración de cargas ModR/M/SIB (`source/generated_decoder_cost_pit.py`). Un catálogo de fuente no demuestra la conducta del ejecutable; no corregir el emulador a partir de una sospecha de RF. El patrón RF esperado es[1,0,1,1], pendiente de ejecución nativa.

## ISO y almacenamiento

FE y SE conservan KERNEL32 stock; Me R6e contiene cuatro helpers de selección por operación. Me11 es otra identidad: sus8bytes de diferencia frente a stock no son el mismo parche de la ISO. No trasladar conclusiones entre esos binarios sin comparar hashes.

Las tres ISO R6e permanecen intactas. Esta sesión no genera una revisión que haya que regenerar. Las recetas históricas de medios y reconstrucción están en `../../r6/README-ES.md`, `../../recovery-20261203/README-ES.md` y `../../cleanup-20261204/README-ES.md`; no se ejecutaron ni se restauraron ISO históricas. No descargar medios nuevos.

Conservar el límite acumulado R10e de5GB, reserva absoluta10GB, suspensión de operaciones grandes bajo35GB y análisis de bajo crecimiento al alcanzar25GB. El guard actual adopta25GB como reserva operativa conservadora. Medir el espacio real antes de cada imagen; distinguir bytes lógicos, asignados y enlaces físicos. No atribuir al proyecto toda caída del SSD compartido. No borrar evidencias negativas, packs únicos, ISO, maestros, Strict, Me10 ni Me11.
