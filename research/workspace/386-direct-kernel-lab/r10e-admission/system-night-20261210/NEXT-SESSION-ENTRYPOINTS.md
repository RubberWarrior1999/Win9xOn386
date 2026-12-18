# Entradas para una próxima sesión / Next-session entry points

## Estado y duración / State and duration

Esta sesión no autoriza nuevas ejecuciones después de su cierre. El punto de entrada es `CLOSEOUT-COMPLETED.json`, seguido de checkpoint028, su verificación y la cola persistente. Si todavía no existe el certificado de cierre, leer el estado actual y comprobar la identidad del coordinador; no inferir un fallo ni relanzar por una etiqueta histórica.

The next entry point is `CLOSEOUT-COMPLETED.json`, checkpoint028, its chain verification and the persistent queue. A future run requires an explicit new user request and a valid new time budget. Historical session files do not grant a new run. A missing final certificate alone is not a Windows failure or permission to restart.

## Me12: inspección y condiciones / Inspection and conditions

El controlador preparado más reciente es:

```powershell
python -B -X utf8 "C:\Users\user\Downloads\386-direct-kernel-lab\r10e-admission\system-night-20261210\source\run_system_workload_ext4_init_r3_callbacks.py" --inspect
```

Es un punto de inspección, no un comando de inicio. La cadena Ext2–Ext4 usa `effective_session.get_session()`; el archivo base `run_system_workload.py` conserva el plazo original. No ejecutar directamente una versión antigua suponiendo que ya incorpora la extensión. No editar `SESSION.json` histórico. Una sesión nueva debe registrar su autorización y plazo antes de adaptar/reutilizar el controlador.

La ruta `--run` exige al menos 9.000 segundos antes del cierre de experimentos, guard compartido original, anfitrión disponible, control de observador válido y presupuesto de almacenamiento. La copia de Me11 y datos8 no se duplicó ni movió en esta sesión. La preparación futura contempla mover sólo sus dos RAW privados a `me-system-12` y `fe-system-data-9`, después de verificar base, delta, certificado, hash y apertura exclusiva. Los certificados, deltas, maestros y Strict permanecen intactos. `fe-system-data-9` es un volumen de datos, no una validación del sistema FE.

`prepare_system_case.py` no debe ejecutarse a ciegas tras un fallo parcial: comprobar primero `Me12-preparation-progress-state.json`, rutas reales y certificados. No repetir un movimiento ya realizado ni copiar otro RAW para ocultar un estado divergente. Conservar los resultados y reparar el instrumental dentro de la autorización vigente.

The latest prepared controller accepts `--inspect`; it does not start the guest in that mode. The wrapper chain applies the effective deadline, while the original base file retains its historical deadline. A future `--run` needs the full minimum start budget of 9,000 seconds, original shared guard, host availability, valid observer control and fresh storage checks. Do not lower the budget or start a second coordinator. Preparation reuses two existing private RAWs without a full copy; their original certificates/deltas and masters remain preserved. Inspect partial progress before any retry. The secondary FE-named image is data only.

## Prioridad de bancos / Bank priority

Los resultados aceptados de FLAGS ya cubren los cinco perfiles. CompareExchange R3 cubre Am386, DX2 y DX4; faltan ambos Am5x86. El Am386 R2 se conserva como cohorte provisional y no se mezcla con R3. Los bancos guardCPU, IOS y NIC tienen preflight funcional, pero no temporización nativa de esta sesión. RF y decoder están preparados aparte. No repetir perfiles aceptados sin una razón técnica documentada.

The existing Pareto bank has separate EQ/NEQ, alignment 0/8, A/A and unroll 1/4/16 cases. Future native results need new run identities and preserved raw data. Full-service Windows dispatch, actual call frequencies and stability remain separate from ROM/PIT timing. The former coordinator 24240 exited 0; its PID is historical, not a live ownership token.

## Restauración de ISO en caso de regresión / ISO recovery after regression

**No se necesita regenerar una ISO por los resultados de esta sesión: ninguna fue modificada. No se ejecutaron los comandos siguientes.** Son referencias para una futura restauración explícitamente solicitada; comprobar espacio y elegir una salida nueva. No restaurar revisiones históricas eliminadas para repetir investigación ya aceptada.

The three active files remain byte exact. The following recovery references are not a new restoration request and were not executed. Recovery reproduces R6e, including its historical limitations; it does not integrate DIBENG, KERNEL32, VWIN32 or other new candidates automatically.

|Sistema / System|ID de recuperación / Recovery ID|SHA256 esperado / Expected SHA256|
|---|---|---|
|98 FE|`windows-98-fe-386-isa-r6e-experimental`|`6f0df62cde3bde0ad134bb4248d5696dae7861a466736fbbc11eaf2c23eeded1`|
|98 SE|`windows-98-se-386-isa-r6e-experimental`|`8aa173fea20f572198c4a3fbec4f28cfe8abd12f8aee724b7653821349c1a52d`|
|Me|`windows-me-386-isa-r6e-experimental`|`d92eb9a60aa11140f16fd867077fddc70ad9d44d5a3fad2028710eba3aa33b3a`|

La receta conservada es `recovery-20261203/recover_iso.py restore --release ID --output RUTA_NUEVA.iso`. Rechaza sobrescribir un archivo existente y usa el almacén local de recuperación, sin descargar otra ISO. Para conocer los argumentos completos y la versión del almacén, leer primero:

- `C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\README-ES.md` / `README-EN.md`.
- `C:\Users\user\Downloads\386-direct-kernel-lab\cleanup-20261204\README-ES.md` / `README-EN.md`.
- Informes y offsets por sistema en `recovery-20261203/98fe`, `98se` y `me`.

No se dispone de un HDD instalado SE recuperable. Una futura validación dentro de SE necesitaría una instalación nueva desde su ISO conservada, con autorización y presupuesto propios; no se simulan sus frecuencias con FE o Me.

SE has no available installed HDD checkpoint. Future WindowsSE frequencies require a separately authorized installation from the preserved ISO; FE/Me frequencies do not substitute for it. Strict recovery remains separate, using the verified compressed references. Do not create historical RAWs during this closed session.
