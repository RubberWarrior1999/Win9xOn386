# Composición de PageCommit y PageLock / PageCommit–PageLock composition

## Español

Esta ampliación conserva los ensayos anteriores y retira un corte de su modelo. `VMM-PageCommit-actual-PageLock-controls.json` ejecuta las instrucciones originales del helper Me VMM objeto1:D288h, llamado desde objeto7:15F1h, junto con el tramo posterior al frame-in de PageCommit. Son48controles nuevos; no se reemplaza el código del sistema ni se usa una VM Windows.

El argumento es el puntero PTE suministrado en `[EBP+10h]`. El helper calcula:

```text
aperture_address = FF800000h + ((pointer >> 12) * 4)    [módulo 2^32]
table_frame_PFN  = DWORD[aperture_address] >> 12
table_metadata  = DWORD[VMM_object1_base] + table_frame_PFN * 16
table_lock      = DWORD[table_metadata + 8]
```

Esto identifica la página que contiene el puntero, a partir de una apertura y un descriptor global explícitamente suministrados por el fixture. No equivale por definición al descriptor del marco de datos devuelto por el frame-in y conservado en ESI por PageCommit. El helper guarda/restaura ESI; PageCommit incrementa su propio campo en15FEh sólo después del éxito.

Los casos incluyen máscaras188h/88h, contador ya bloqueado, contador saturado, éxito/fallo del trabajador de presión y dos PFN distintos o iguales. Con ambos campos inicialmente cero y éxito, los marcos distintos terminan1/1; si comparten descriptor termina2. El trabajador E35Bh se mantiene como corte explícito que devuelve0/1; no se certifica su reclamación real ni fallos anidados.

La prueba de proyección derivada del desensamblado tiene4UNSAT sobre las direcciones. La composición de campos añade2UNSAT y1SAT que compara las actualizaciones con un retorno de éxito sin efectos. El SAT de alias en el primer informe era sólo un testigo de que el mapa permite igualdad de PFN; no demostraba por sí solo un fallo funcional. El informe de composición y los controles de máquina establecen el resultado de los contadores bajo sus precondiciones.

Esto no invalida los antiguos ensayos como pruebas del modelo con stub declarado. Refina qué no se podía deducir de ellos. No prueba que el alias suceda en Windows Me, que la apertura esté inicializada en todas las entradas, que la página sea residente durante toda la vida del objeto ni que no haya desbloqueos posteriores. Tampoco prueba atomicidad o recuperación ante fallos. No se modificó ninguna PDE/PTE de un sistema real, ISO ni disco.

Fuentes y resultados:

- `source/qualify_pagecommit_actual_pagelock.py`
- `VMM-PageCommit-actual-PageLock-controls.json`
- `source/prove_pagelock_frame_projection.py`
- `VMM-PageLock-frame-projection-proof.json`
- `source/prove_pagelock_composed_lock_fields.py`
- `VMM-PageLock-composed-lock-fields-proof.json`

## English

This addendum preserves earlier evidence and removes one explicit model cut. The48new controls execute the stock Me VMM1:D288h helper together with PageCommit's post-frame-in path. No Windows binary or VM was modified.

The helper receives PageCommit's PTE pointer. It resolves the page containing that pointer through the supplied FF800000h aperture, extracts its PFN and indexes16byte physical-frame metadata. That frame is not inherently the data frame returned by frame-in. The helper preserves ESI; PageCommit increments its own ESI+8field only after helper success.

Controls cover distinct/aliased frames, saturation, existing locks, masks188h/88h and pressure success/failure. With both lock fields initially zero, successful distinct frames end1/1; an aliased descriptor ends2. Four address-projection UNSAT proofs and two composed-update UNSAT proofs support this local model. A SAT query explicitly distinguishes the composed memory effects from a no-side-effect success stub. The earlier address-only alias SAT was merely a mapping witness.

The deeper E35Bh pressure worker is still a0/1return cut. Frame-in, global initialization, aperture contents, valid mapped ordinary RAM and absence of asynchronous changes remain supplied preconditions. Actual Windows reachability, allocator residency, later unlocks, lifetime, concurrency and recovery remain open. Earlier stub-based results keep their original scope; they do not become native allocator certificates. No actual Windows page-table repair, ISO write or disk write occurred. No candidate was admitted.

## Identidad instalada / Installed identity

Me11-PageLock-witness-identity.json confirma cinco ventanas nuevas byte a byte y sus fixups semánticos frente al VMM instalado de Me11. Incluye PageCommit, PageLock, trabajador de presión y los dos pares de escrituras de máscaras. W4 se decodificó sólo en RAM; disco e ISO intactos. No demuestra identidad residente ni bases en ejecución.

Five new windows and semantic fixups match the closed Me11 installed VMM. Read-only W4 decoding remained in RAM. Runtime relocation, residency and permission state are not inferred.
