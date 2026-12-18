# NIC1394, RVA4360: candidato Performance condicionado

Se conserva la ISO R6e y no se ha escrito un controlador nuevo. Esta investigación corresponde a Windows Me. La identidad del payload NIC1394 de la ISO activa todavía debe contrastarse antes de una integración.

| Campo | Original | Alternativa |
| --- | --- | --- |
| RVA | 4360h | 4360h |
| Bytes | `51 57 E8 0D 22 00 00` | `F0 09 4C 27 00 3B C9` |
| Instrucciones locales | PUSH ECX; PUSH EDI; CALL 6574h | LOCK OR [EDI+0],ECX; CMP ECX,ECX |
| Tamaño | 7 bytes | 7 bytes |
| Bytes recuperados | — | 0 |

El SIB27h utiliza EDI como base y ningún índice; el desplazamiento8 explícito es cero. No hay NOP, CLI, trampolín ni selector por operación en la alternativa. El CMP final reproduce CF=0, PF=1, AF=0, ZF=1, SF=0 y OF=0 del CMP de salida satisfactoria del bucle original.

El sucesor original permanece en sus direcciones: MOV EDX,[ESI+10h] en4367h, MOV ECX,[ESI+0Ch] en436Ah, MOV EDI,[ESI+20h] en436Dh y LEA EAX,[ESI+0Ch] en4370h. Al llegar a4373h, EDX/ECX/EAX temporales ya se sobrescribieron. Las comprobaciones anteriores de firmaN13d y estado de borrado permanecen fuera del bloque.

## Evidencia

- SHA256 de NIC1394 original: `e898ef76287b0112b100edf8969c7622129dd44954a2e5e4b7e285ed79c5f416`.
- `NIC4360-atomic-projection-proof.json`:2 UNSAT y3 negativos SAT. Cierra el endpoint normal proyectado y la actualización atómica con máscara fija; conserva los negativos de retorno vivo, máscara mutable y eliminación del CMP.
- `NIC4360-writer-controls.json`:384 pares con0/1/2 escritores anteriores y un escritor posterior opcional. Coinciden GPR,FLAGS,objeto y pila viva. La referencia CAS ejecuta24/35/46 instrucciones contando cuatro del sucesor; la alternativa6. Son recuentos del control, no ciclos ni rendimiento Windows.
- El caso de escritura sobre páginaRO falla en ambos, con contextos internos diferentes conservados. No demuestra recuperación Windows.
- `NIC4360-entry-audit.json`:45 instrucciones del CFG del callback430Eh; rama4348h→4360h válida. El barrido de todos los bytes encuentra además7922 en433Dh, dentro del operando CALL433Ch, no una instrucción JNS del camino documentado. No hay literales RVA/VA de32bits ni fixupsHIGHLOW hacia los siete bytes. Las entradas indirectas globales siguen abiertas.

## Memoria y propietario

El constructor4236h llama al asignador en4260h, reserva138h bytes, utiliza8 de cabecera y publica un contexto de130h bytes con firmaN13d. El destino queda en allocation+24h. La consulta SMT de límites es UNSAT bajo ausencia de wrap de la reserva.

Se resolvió la implementación de Me: NDIS.VXD registra el módulo sintético NDIS.SYS con272 exportaciones, distintas de162 serviciosDDB. NdisAllocateMemoryWithTag apunta a objeto1:48E0h, que pasa longitud y tres ceros al thunk7D70h; éste termina con VxDJmp VMM1A7h, cuyo destino es objeto1:11326h. La residencia de su heap y la vida completa del contexto siguen pendientes de certificado. La [documentación NDIS5.x](https://learn.microsoft.com/en-us/previous-versions/windows/hardware/network/ff550767%28v%3Dvs.85%29) especifica memoria residente; se mantiene separada de la evidencia específica de Me.

La estructura de callbacks construida alrededor de38E6h conserva los punteros a4236h y430Eh y se entrega a NdisMCmRegisterAddressFamily en393Ah. El código de liberación5962h resta8 al contexto y llama a NdisFreeMemory cuando su referencia llega a cero. Falta completar el contrato de despacho y propiedad a través del proveedor.

## Banco y puertas pendientes

`NIC4360-PIT-preparation.json` prepara USE32 con una referencia R4 conservada: SHA256 `2ccdb054e31768d65ac9d69930077acea4054410b3e39812785ed4b7800d6bc9`. Incluye su selector y auxiliar completos,55232 bytes reubicados con833 HIGHLOW, A/A y ABBA/BAAB. No supone que R4 sea el payload R6e actual.

`NIC4360-PIT-in-memory-qualification-r2.json`:tres fixtures de capacidades,12 controles completos y tres ventanas con PIT sintético. El fixture instala la GDT que el loader real aporta. No se creó imagen ni VM; no existen mediciones nativas de este banco todavía.

Quedan: memoria ordinaria/residente/permisos/vida, observadores y entradas indirectas, recuperación ante excepciones, selección de CPU durante inicialización, PIT nativo, uso real del controlador y regresiones Windows. No se requiere excluir escritores del destino para el subcontrato OR atómico con máscara fija; esto no cierra los otros contratos KS/NIC ni invalida sus contraejemplos.

La reducción de instrucciones y las diferencias TF/#DB pertenecen a Performance. Strict y los perfiles nativos conservan su referencia. El auxiliar6574h continúa siendo usado por otros llamadores y no se marca como espacio libre.
