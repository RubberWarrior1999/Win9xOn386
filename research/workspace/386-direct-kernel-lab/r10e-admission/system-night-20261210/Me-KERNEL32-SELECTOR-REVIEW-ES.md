# KERNEL32 de Me: selectores, despacho y reversibilidad

La ISO R6e permanece intacta. Esta revisión no crea una DLL candidata ni admite una sustitución.

La DLL de la ISO tiene SHA256 4e19efef794556346001c8f6bd3faac6a8e34b2e34b18fc5842890d57bb52ca6 y 540672 bytes. Su referencia original tiene SHA256 8fa6c29b7977af9f1b6c350de0fcd40be6da8e8a5ddefe6ea61dde76eb9888ff y 536576 bytes. Me11 utiliza otra variante; sus resultados no miden estos selectores.

El comparador completo identifica 36 bytes diferentes dentro del archivo original: diez bytes efectivos de seis campos DWORD de cabecera y 26 bytes de cuatro cuerpos rápidos. No hay diferencias sin clasificar. La página añadida ocupa 4096 bytes, reserva 576 para auxiliares y conserva 3520 bytes finales a cero. Restaurar los campos y ventanas certificados y truncar esa página reproduce byte a byte el original en RAM. No se escribió ningún binario. Me-KERNEL32-complete-delta-and-inverse-recipe.json contiene offsets, bytes y hashes.

| Operación | Cuerpo nativo original | Detour actual | Auxiliar actual |
| --- | --- | --- | --- |
| Increment | 431Fh | E9 DCEC0700 + 2 NOP | 83000h |
| Decrement | 4346h | E9 45ED0700 + 2 NOP | 83090h |
| CompareExchange | 4383h | E9 98ED0700 + 1 NOP | 83120h |
| ExchangeAdd | 43B0h | E9 FBED0700 + 1 NOP | 831B0h |

Los NOP posteriores al JMP no se ejecutan por esa ruta y no se cuentan como ahorro de ciclos. Los auxiliares vuelven a comprobar ID/CPUID o AC en cada operación. El inicializador original y los cuatro valores predeterminados lentos son idénticos en ambas DLL: no hace falta inventar otro selector de arranque para evaluar la restauración.

Me-ISO-public-Interlocked-dispatch-controls.json conserva 240 pares de controles sobre bytes reales: inicializador, entradas exportadas, auxiliares y rutas nativas; RW, RO y memoria ausente, cuatro valores y capacidades explícitas. El GetWinFlags y las propiedades ID/AC/CPUID se suministran como entradas del modelo. La ruta lenta se detiene en su entrada real: no se simula el VxD como éxito. No es una ejecución de Windows.

Con WF_CPU386 correcto, las dos variantes mantienen la ruta lenta y no llegan a los auxiliares. Por ello no se atribuye un ahorro por operación al 386. Los 48 negativos de clasificación errónea muestran que la DLL original puede llegar al opcode no soportado mientras la actual vuelve a la ruta lenta. No predicen el resultado del manejador real de #UD. Cuatro negativos adicionales muestran el consumo de pila privada del selector: con la página inferior ausente la variante actual falla y la original retorna. No existe equivalencia incondicional de excepciones.

KERNEL32-dispatch-reference-evidence.json recorre raíces declaradas y encuentra exactamente una lectura absoluta de cada slot en su JMP público y una escritura en el inicializador, por sistema. Los barridos físicos también encuentran sólo esas dos referencias literales. Persisten 160/160/165 transferencias indirectas FE/SE/Me y posibles direcciones calculadas; no se declara cierre global.

Las 32 posiciones solapadas por DLL corresponden a ocho ventanas B8 33 C0 FE 00. El flujo alternativo comienza dentro del inmediato, hace XOR EAX,EAX e INC byte [EAX], y provoca el acceso inválido previsto. KERNEL32-overlap-diagnostic-protected-regions.json registra 24 regiones y 144 controles. Se protegen ambas entradas; no son relleno reutilizable.

La reconstrucción inversa podría reducir 4096 bytes de archivo e imagen virtual y devolver .rsrc de 60000040h a 40000040h. No se ha medido reducción del conjunto residente. Faltan enlaces vivos, entradas calculadas, recuperación Windows, instalación, reinicio, aplicaciones y estabilidad. El banco PIT mide únicamente el coste aislado del selector y se documentará separado de cualquier rendimiento del sistema.
