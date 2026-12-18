from pathlib import Path
import json,hashlib,shutil,zipfile,struct,sys,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r5';V=O/'vga-review';TMP=Path(r'C:\Users\user\AppData\Local\Temp')
read=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,capstone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
rt=read(O/'build.json');tests=read(O/'tests.json');frozen=read(O/'frozen-state-tests.json');vga=read(V/'build.json');vt=read(V/'tests.json');va=read(V/'summary.json');isos=read(O/'ISO-build.json');cabs=read(O/'CAB-verification.json')
assert tests['actual_binary_comparisons']==70400 and not tests['failures']and tests['output_sha256']==rt[0]['output_sha256']
assert frozen['additional_actual_fragment_comparisons']==480 and not frozen['failures']
assert vt['opcode_input_comparisons']==136302 and vt['actual_driver_carry_chain_comparisons']==1024 and vt['sites_patched']==189
assert len(isos)==3 and sum(x['folder_members_verified']for x in cabs)==410 and all(x['all_FDI_members_exact']for x in cabs)
for x in isos:
 with Path(x['output']).open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==x['sha256']
 with Path(x['source']).open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==x['source_sha256']
# Exact byte preservation outside gateways and required PE header fields.
preserve=[];counts=[]
for rec in rt:
 b=Path(rec['baseline']).read_bytes();z=Path(rec['output']).read_bytes();p=pefile.PE(data=b);q=pefile.PE(data=z);last=max(p.sections,key=lambda s:s.VirtualAddress)
 ranges=[(last.get_file_offset()+8,4),(last.get_file_offset()+16,4),(last.get_file_offset()+36,4),(p.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),4),(p.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),4),(p.OPTIONAL_HEADER.DATA_DIRECTORY[5].get_file_offset(),8)]
 for site in rec['sites']:
  ranges.append((p.get_offset_from_rva(site['head']),len(bytes.fromhex(site['original_span']))))
  counts.append({'kind':site['kind'],'original_CMPXCHG_RVA':hex(site['CAS']),'gateway_RVA':hex(site['head']),'relocated_original_instructions':len(list(md.disasm(bytes.fromhex(site['original_span']),site['head']))),'selector_static_instructions':len(list(md.disasm(bytes.fromhex(site['guard_hex']),site['guard_rva']))),'fallback_static_instructions_including_branches_and_IF1_clone':len(list(md.disasm(bytes.fromhex(site['fallback_hex']),site['fallback_rva']))),'operation':site['operation']})
 allowed={k for a,n in ranges for k in range(a,a+n)};diff=[k for k in range(len(b))if b[k]!=z[k]]
 assert all(k in allowed for k in diff)and len(z)>=len(b)and q.verify_checksum()
 preserve.append({'system':rec['system'],'file':rec['file'],'baseline_sha256':sha(b),'output_sha256':sha(z),'earlier_bytes_changed':len(diff),'all_other_earlier_bytes_exact':True,'allowed_ranges':ranges,'checksum_valid':True})
for rec in vga:
 b=Path(rec['baseline']).read_bytes();z=Path(rec['output']).read_bytes();allowed={s['file_offset']+j for s in rec['sites']for j in range(len(bytes.fromhex(s['bytes'])))}
 assert len(b)==len(z)and all(b[k]==z[k]or k in allowed for k in range(len(b)))
 preserve.append({'system':rec['system'],'file':'VGA.DRV','variant':'runtime','baseline_sha256':sha(b),'output_sha256':sha(z),'bytes_changed':sum(a!=c for a,c in zip(b,z)),'instruction_replacements':len(rec['sites']),'file_length_unchanged':True,'headers_exports_fixups_and_other_bytes_exact':True})
(O/'binary-preservation.json').write_text(json.dumps(preserve,indent=2))
instruction_counts={'RT_original_CMPXCHG_sites_served':4,'RT_gateway_sites':4,'RT_original_instructions_displaced':sum(x['relocated_original_instructions']for x in counts),'RT_selector_static_instructions':sum(x['selector_static_instructions']for x in counts),'RT_fallback_static_instructions':sum(x['fallback_static_instructions_including_branches_and_IF1_clone']for x in counts),'RT_sites':counts,'VGA_original_SHL_instructions_replaced':189,'VGA_new_ADD_instructions':189,'VGA_files':3,'VGA_sites_per_file':63,'VGA_instruction_length_change':0,'VGA_installer_MINI_sites_changed':0,'note':'Static code counts are not dynamic performance measurements. RT original native CMPXCHG paths remain for compatible CPUs. VGA register-doubling substitutions are portable arithmetic changes; they do not alter BSWAP/XADD/CMPXCHG CPU selectors.'}
(O/'instruction-counts.json').write_text(json.dumps(instruction_counts,indent=2))
research={'NTKERN_Me_BTR':{'baseline':str(P/'r2/me/NTKERN.VXD'),'SHA256':'0ee78c7f8f7421e60bd272c12f0a1957c293ac6da2904905faf2e07afbf4d973','original_site':'object1:0xbbb8','existing_gateway':'0xfb40','existing_386_fallback':'0xf713','existing_native_copy':'0xfbc0','finding':'The current baseline already has a protected CMP/JNE/MOV fallback and CPU selector. A BTR-only update is wrong; a conditional BTR still needs the same full-word comparison, IRQ exclusion and flag reconstruction and adds work compared with the current MOV store. No additional rewrite adopted.','attempted_trial':'A scratch builder expected stock opcode bytes but detected the existing gateway before any output write. Investigation continued read-only.','files_changed':0},'CMPXCHG8B':{'sites':['Me OLEDB32:0xa1b7','Me OLEDB32:0xa39f','Me TCPIP:0x24ba5'],'finding':'Full 64-bit state/guards remain significant; no single 32-bit native replacement was established. TCPIP helper runtime reachability was not established from direct calls or absolute pointer references. No changes.','ISA_note':'CMPXCHG8B requires Pentium-era support; this is distinct from 486 CMPXCHG. No 486-native shortcut was added for it.','reference':'https://cdrdv2-public.intel.com/782156/325383-sdm-vol-2abcd.pdf'},'RT_context':{'desired_node_global':'0x13750','absolute_reference_operands':['0xd0b','0xff4','0x1016','0x101d','0x103e'],'known_store':'0xd0a','scheduler_entry':'0xb40','nonreentry_check':'0xb49..0xb59','finding':'The final optimized whole-loop paths dynamically require incoming IF=0; IF=1 clones preserve original sequencing rather than relying on an inferred stable global-node contract. Other RT hardware-specific instructions/checks, including WRMSR, remain outside this CAS change.'},'all_possible_paths_exhausted':False}
(O/'remaining-decisions.json').write_text(json.dumps(research,indent=2))
summary={'date':'2026-12-02','revision':'R5','baseline':'R4','new_RT_CAS_paths':4,'new_RT_binary_files':1,'RT_original_comparisons':70400,'RT_additional_IF0_fragment_comparisons':480,'RT_total_comparisons':70880,'VGA_files_reviewed':6,'VGA_runtime_files_changed':3,'VGA_sites_per_runtime_file':63,'VGA_total_SHL_to_ADD_sites':189,'VGA_opcode_input_comparisons':136302,'VGA_actual_carry_chain_comparisons':1024,'new_binary_files_total':4,'guest_boots':0,'graphics_benchmark_performed':False,'all_possible_CAS_paths_exhausted':False,'RT_IF_policy':tests['IF_policy'],'native_CPU_paths_and_existing_R4_repairs_preserved':True,'CAB_files_rebuilt':sum(x['modified_CABs']for x in cabs),'CAB_members_verified':410,'ISO':isos,'limits':'Instruction/CFG and file verification only. No complete Windows graphics/boot/workload validation. Protected RT paths assume UP ordinary non-faulting RAM and no transient stack-scratch alias; not a full RT driver/hardware port. VGA AF is proved overwritten before observation in the decoded strong flow; opaque/generated/overlapping paths are not exhaustively certified.'}
(O/'summary.json').write_text(json.dumps(summary,indent=2))
rt_table='\n'.join(['| RVA CAS original | Caso | Alternativa 386 |','| --- | --- | --- |']+['| '+hex(s['CAS'])+' | '+s['kind']+' | '+s['operation']+' |'for s in rt[0]['sites']])
es='''# Windows 98 FE, 98 SE y Me: revisión ISA R5

2 de diciembre de 2026. R5 añade **63 simplificaciones en VGA.DRV por sistema (189 en total)** y **cuatro rutas CAS compatibles con 386 en RT.SYS de Me**, conservando las reparaciones R4. Se modifican cuatro binarios: tres VGA.DRV de escritorio y un RT.SYS. Las tres ISO están construidas y verificadas archivo por archivo.

## VGA.DRV

Se revisaron las variantes de escritorio y MINI de FE, SE y Me. No se encontró un CMPXCHG/XADD/BSWAP ejecutable que justificara un nuevo fallback en VGA.DRV. Las 27 coincidencias CAS del inventario NE son bytes dentro de otras instrucciones en el flujo identificado.

La mejora aplicada es **SHL registro,1 → ADD registro,registro**, exclusivamente sobre registros. Mantiene el mismo resultado y las banderas definidas CF/OF/SF/ZF/PF. AF es indefinida después de SHL, mientras ADD la define: por ello, solo se aceptaron sitios cuyo flujo demuestra que una escritura definida de AF precede a cualquier observación. Se rechazaron los que llegan a llamadas, retornos, guardados de banderas, ajustes BCD o flujo sin resolver antes de esa escritura.

Cada archivo de escritorio tiene 74 candidatos en el flujo decodificado; 63 cumplen las condiciones. Son instrucciones del mismo tamaño, sin trampolines ni cambios de offsets, exportaciones, fixups o longitud del archivo. No se sustituyen lecturas/escrituras de VRAM ni accesos a puertos VGA. Las seis variantes se analizaron, pero MINI queda intacta: no se intercambian entre sí los dos archivos que comparten nombre.

El manual del 80386 indica 3 ciclos para SHL de un registro por uno y 2 para ADD entre registros. Es una reducción nominal de un ciclo por ejecución de cada instrucción cambiada, **no un porcentaje medido de mejora gráfica**. Solo afecta cuando se usa este VGA.DRV; no es una optimización del controlador acelerado de otra tarjeta.

Pasaron **136.302 comparaciones de operandos**: todos los valores de 8 bits, todos los valores de AX y valores límite/aleatorios para otros registros de 16 bits. Se comprobaron también los bits superiores de los registros de 32 bits y todas las banderas definidas. Después de una escritura definida de AF coincidieron todas las banderas. Otras **1.024 comparaciones** ejecutan dos cadenas originales del controlador de cuatro desplazamientos y su SBB final, comprobando el acarreo. Un control negativo con LAHF demuestra por qué no se puede ignorar AF sin analizar su uso. Los detalles están en [el informe VGA](vga-review/README-ES.md).

Esta modificación aritmética usa instrucciones ya compatibles; no altera los selectores BSWAP/XADD/CMPXCHG. No se midió el rendimiento de una sesión gráfica de Windows ni se comprobó visualmente el controlador en 86Box.

## CMPXCHG y RT.SYS de Me

'''+rt_table+'''

Son los cuatro sitios CMPXCHG identificados en el RT.SYS original examinado. La ruta nativa de 486 o superior conserva el código original; el selector sigue distinguiendo un 386 de un 486 sin CPUID.

Los atajos de bucle completo se usan **solo si IF ya estaba desactivado al entrar**. Con IF activado, la alternativa mantiene las cargas, ramas y orden del algoritmo original, protegiendo únicamente cada comparación/actualización con las instrucciones compatibles. Esto evita suponer que un puntero global no puede cambiar durante una interrupción. La API condicional conserva siempre la comparación completa.

En publicación se inicializa el enlace del nodo antes de publicarlo y se conserva el caso que el original considera ya publicado. En el contador, si otro acceso ya llegó al sucesor deseado, no se incrementa otra vez. En el vaciado, si otro consumidor puso la cabeza a cero, se conserva el ESI anterior y la copia esperada que el original mantiene. RtCompareExchange conserva tanto el resultado booleano como el valor escrito en el puntero de salida.

Pasaron **70.400 comparaciones** frente a instrucciones originales: funciones completas hasta RET para contador y API; continuaciones originales o salida temprana para publicación/vaciado. Se compararon registros, EFLAGS, cabeza, enlaces de ambos nodos, salida, pila viva y variables locales. Incluyen cuatro perfiles de CPU, IF activado/desactivado, carga en dos bases, alias de salida, cambios de cabeza, 192 cambios del nodo deseado y 64 vaciados después de un CAS fallido.

Otras **480 comparaciones** suministran por separado el esperado y la cabeza actual con IF=0 para comprobar todas las ramas del atajo. Son fragmentos hasta la continuación; no se afirma que cada estado artificial de entrada sea alcanzable desde la función completa. El total de RT es **70.880 comparaciones**.

Se restaura el IF de entrada, incluido IF=0, sin STI incondicional. No se introduce CLI en modo usuario. Las regiones protegidas asumen un procesador, RAM ordinaria que no provoque fallos y destinos separados del espacio temporal de pila. No prueban SMP, NMI, DMA, MMIO ni fallos de página. RT conserva otras instrucciones y comprobaciones específicas de hardware, incluidas rutas con WRMSR; cubrir sus cuatro CAS no convierte todo el controlador en un port funcional al 386.

## Cantidades, descartes y preservación

instruction-counts.json separa las 189 instrucciones SHL sustituidas de los cuatro sitios CAS servidos por las alternativas de RT. Las instrucciones originales para las CPU compatibles permanecen; no se afirma que se hayan borrado todos los opcodes CMPXCHG.

NTKERN de Me ya tenía una alternativa CMP/JNE/MOV protegida en el caso antes sugerido para BTR. Un BTR incondicional sería incorrecto; mantener la comparación y añadir BTR exigiría el mismo control y más trabajo que la escritura MOV existente. No se modificó. Los casos CMPXCHG8B mantienen comparaciones de 64 bits y no se redujeron a operaciones de 32 bits. remaining-decisions.json conserva estos hallazgos y sus límites.

La comparación de los binarios comprueba que, fuera de las entradas y campos PE necesarios de RT, todos los bytes anteriores siguen exactos. En VGA solo cambian los sitios registrados; cabeceras, tablas y demás bytes permanecen idénticos. binary-preservation.json e instruction-counts.json detallan hashes y cantidades.

## ISO y documentación

Se reconstruyeron cinco CAB y Microsoft FDI verificó **410 miembros**, incluidos los no modificados: 112 de FE, 98 de SE y 200 de Me. El constructor selecciona el VGA de escritorio por su CAB de origen y comprueba su hash; no reemplaza por error el VGA distinto de MINI. Se verifican también los destinos nuevos al reutilizar cachés, para no omitir una incorporación al manifiesto.

Cada ISO parte de su R4 completa. Se compararon todos los archivos previos en ISO9660 y Joliet: 5.134 de FE, 3.542 de SE y 956 de Me por espacio de nombres. Solo cambian los CAB previstos y las notas. La imagen interactiva El Torito se mantiene byte por byte; no se insertan usuario, organización ni clave. Las ISO R4 se conservan intactas y no se modificó ningún disco invitado.

Las ISO finales en Descargas son Windows 98 FE - 386 ISA R5.iso, Windows 98 SE - 386 ISA R5.iso y Windows Me - 386 ISA R5.iso. ISO-build.json y los SHA256 adyacentes las identifican. El paquete de fuentes incluye los informes en ambos idiomas, los binarios modificados y el paquete R4 anterior intacto como referencia. No incluye otra copia de todos los originales extraídos.

Para reproducir se requiere el laboratorio existente, los originales e inventarios previos. Orden principal: vga-flow/build/tests; r5-build/tests/frozen-tests; media-prepare/build_cabinets/isos; finalize. source/ conserva los scripts y dependencias; iteration-log.json distingue intentos de construcción, pruebas y versiones preliminares. Los JSON por sitio conservan las decisiones, bytes y pruebas de uso de AF.

**No están agotados todos los caminos posibles.** No se ha certificado código generado, entradas solapadas, todas las llamadas indirectas ni el comportamiento completo de Windows o del hardware. No hubo arranques, instalaciones nuevas ni cargas gráficas completas de R5 en 86Box.

Referencia primaria para tiempos y semántica: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), entradas ADD y SAL/SHL. [Intel SDM](https://cdrdv2-public.intel.com/782156/325383-sdm-vol-2abcd.pdf) distingue CMPXCHG8B, que requiere soporte posterior al 486. Los sitios y resultados concretos proceden de los archivos locales identificados por hash.
'''
en='''# Windows 98 FE, 98 SE and Me: 386 ISA revision R5

December 2, 2026. R5 adds **63 VGA.DRV simplifications per OS (189 total)** and **four additional 386-compatible Me RT.SYS CAS paths**, preserving R4. Four binaries change: three runtime VGA.DRV files and one RT.SYS. All three ISOs were built and file-verified.

## VGA.DRV

Both runtime and MINI variants were reviewed in each OS. No executable CMPXCHG/XADD/BSWAP requiring an additional fallback was established in these VGA files. The 27 NE CAS byte hits fall inside other instructions in the identified decode.

The accepted optimization is **SHL register,1 → ADD register,register**, restricted to registers. Results and defined CF/OF/SF/ZF/PF agree. SHL leaves AF undefined; ADD defines it. Every accepted site therefore has a CFG proof that a defined AF overwrite precedes any observation. Calls, returns, flag saves, BCD adjustments and unresolved flow stop the proof.

Each decoded runtime file has 74 candidates; 63 pass. Instruction sizes and all offsets, exports, fixups and file lengths are unchanged. No VGA memory/port access is replaced. MINI remains unchanged; distinct files sharing the name are not substituted for each other.

Intel's 80386 nominal timing is 3 clocks for a register shift by one and 2 for register ADD. This is one nominal cycle per executed replacement, **not a measured graphics speedup percentage**. It applies when this VGA.DRV is used, not to another card's accelerated driver.

There were **136,302 operand comparisons**, covering every 8-bit value, every AX value and boundary/random inputs for other word registers. Upper 32-bit register portions and all defined flags were compared; all flags agree after a defined AF overwrite. Another **1,024 comparisons** execute two original four-doubling carry chains through SBB. A LAHF negative control demonstrates why AF use must be checked. See [the VGA report](vga-review/README-EN.md).

These are portable arithmetic substitutions, not changes to BSWAP/XADD/CMPXCHG CPU selectors. No complete Windows graphics session, visual test or performance benchmark was run.

## Me RT.SYS CMPXCHG paths

'''+rt_table.replace('RVA CAS original','Original CAS RVA').replace('Caso','Case').replace('Alternativa 386','386 alternative')+'''

These cover the four CMPXCHG sites identified in the examined RT original. A 486 or newer retains original native code; no-CPUID 486 detection remains intact.

Whole-loop shortcuts run **only when incoming IF is already clear**. With IF set, the original loads, branches and ordering are cloned and only each atomic compare/update is protected. A changing desired-node global is therefore not assumed stable across an interrupt. The conditional API always retains its complete comparison.

Publication preserves initialization of the node link before publishing and the original already-published result case. The counter does not increment again if another access already reached its desired successor. The drain retains the old ESI/expected snapshot when another consumer cleared the head. RtCompareExchange preserves the output value and boolean result.

There were **70,400 original-binary comparisons**: whole counter/API functions through RET, and publication/drain continuations or early exit before node processing. GPRs, EFLAGS, head, both node links, output, live stack and locals were compared. Coverage includes four CPU profiles, both IF states, two load bases, output aliasing, head changes, 192 desired-node changes and 64 clears after a failed CAS.

Another **480 comparisons** independently supply expected/current heads with IF=0, testing all shortcut branches through their continuations. These include artificial fragment-entry states and are not presented as all being naturally reachable from the full function. RT's total is **70,880 comparisons**.

Incoming IF is restored, including IF=0, with no unconditional STI. No user-mode CLI was added. Protected paths assume one CPU, ordinary non-faulting RAM and no transient stack-scratch alias. SMP, NMI, DMA, MMIO and page-fault safety are not established. Other RT hardware instructions/checks, including WRMSR paths, remain; covering four CAS sites is not a complete 386 real-time-driver port.

## Counts, rejected cases and preservation

instruction-counts.json separates 189 SHL replacements from four RT CAS sites served. Original instructions remain on compatible-CPU paths; this is not a claim that every CMPXCHG opcode was deleted.

The suggested Me NTKERN BTR case already has a protected CMP/JNE/MOV fallback. Unconditional BTR is wrong; conditional BTR would retain the comparison/IRQ/flag work while adding cost over the existing MOV. It was not adopted. CMPXCHG8B cases retain 64-bit comparisons and were not narrowed. remaining-decisions.json records these findings.

RT byte changes are restricted to intended gateways and required PE header fields, with code/relocations appended. VGA changes only the recorded instructions; headers, tables and every other byte are identical. binary-preservation.json provides hashes and checks.

## Media and reproduction

Five cabinets were rebuilt. Microsoft FDI checked **410 members**, including unchanged files: 112 FE, 98 SE and 200 Me. Runtime VGA is selected by source cabinet plus hash, preventing accidental replacement of MINI. Cache reuse also checks that the complete current replacement set is present.

Each ISO starts from its complete R4 image. All prior ISO9660 and Joliet files were compared: 5,134 FE, 3,542 SE and 956 Me per namespace. Only intended cabinets and notes differ. The interactive El Torito image is byte-exact, with no identity or key inserted. R4 ISOs are unchanged; no guest disk was modified.

Final Downloads images are Windows 98 FE - 386 ISA R5.iso, Windows 98 SE - 386 ISA R5.iso and Windows Me - 386 ISA R5.iso. ISO-build.json and adjacent SHA256 files identify them. The source/documentation package contains both languages, changed binaries and the unmodified prior R4 package. Another full copy of extracted originals is not included.

Reproduction requires the existing lab, originals and earlier inventories. Main order: vga-flow/build/tests; r5-build/tests/frozen-tests; media-prepare/build_cabinets/isos; finalize. source/ contains scripts/dependencies; iteration-log.json distinguishes build attempts, comparison passes and preliminary images. Per-site JSON records bytes, decisions and AF proofs.

**Not every possible path has been exhausted.** Generated code, overlapping entries, every indirect call and complete Windows/hardware behavior are not certified. There were no R5 guest boots, fresh installations or full graphics workloads in 86Box.

Primary timing/semantics reference: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), ADD and SAL/SHL entries. [Intel SDM](https://cdrdv2-public.intel.com/782156/325383-sdm-vol-2abcd.pdf) distinguishes post-486 CMPXCHG8B support. Specific sites/outcomes come from hash-identified local files.
'''
for lang,text in [('ES',es),('EN',en)]: (O/('README-'+lang+'.md')).write_text(text,encoding='utf-8')
v_es='''# VGA.DRV de FE, SE y Me

Se analizaron seis archivos: escritorio y MINI en cada sistema. Se aplicaron 63 cambios en cada archivo de escritorio y ninguno en MINI. Los otros once candidatos del flujo decodificado quedan sin cambiar por AF vivo hacia un retorno/llamada, un límite o flujo sin resolver.

La transformación de dos bytes SHL reg,1 a ADD reg,reg conserva el valor, las otras porciones del registro y CF/OF/SF/ZF/PF. AF es indefinida en SHL; solo se cambia cuando safe_AF demuestra una sobrescritura definida antes de cualquier lectura. Se recorren todos los sucesores conocidos, incluidas ramas; un ciclo sin observación no consume AF. Un límite desconocido, llamada o retorno bloquea la prueba. Se excluyen campos del cargador y entradas solapadas conocidas.

analysis.json conserva las decisiones y los puntos que sobrescriben AF. build.json identifica los 189 sitios aplicados, sus bytes, offsets de segmento/archivo y hashes. tests.json contiene 136.302 entradas de opcodes y 1.024 casos de cadenas reales de cuatro doblados más SBB, además del control LAHF que expone AF. Las pruebas no son una invocación completa de GDI/VGA.

El tamaño de los archivos no cambia. No se cambian accesos de memoria o puertos de vídeo, exportaciones, fixups ni checksum NE (cero en los originales). La selección explícita del CAB de origen impide reemplazar la variante de MINI con el archivo de escritorio. No se observaron escrituras directas con prefijo CS en el flujo decodificado revisado; eso no prueba la ausencia de todo código generado o modificado indirectamente.

El manual del 386 da 3 ciclos frente a 2 para estas formas de registro. No hay medición de FPS ni del escritorio. La mejora solo es aplicable cuando se usa este controlador. Falta la validación gráfica en 86Box. Véase [el informe R5](../README-ES.md) y el [manual de Intel](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf).
'''
v_en='''# FE, SE and Me VGA.DRV

Six files were reviewed: runtime and MINI in each OS. Sixty-three sites per runtime file were changed; MINI was not changed. Eleven other decoded candidates remain unchanged because AF reaches a call/return or boundaries/flow are unproved.

The same-length SHL reg,1 to ADD reg,reg transform preserves the value, parent-register portions and CF/OF/SF/ZF/PF. SHL leaves AF undefined; safe_AF requires a defined overwrite before any observation. All known successors are followed, including branches; an unobserved cycle does not consume AF. Unknown boundaries, calls and returns stop the proof. Loader fields and known overlapping entries are excluded.

analysis.json records decisions and AF-killing instructions. build.json identifies 189 applied sites with bytes, segment/file offsets and hashes. tests.json contains 136,302 opcode inputs and 1,024 actual four-doubling/SBB carry-chain cases, plus the LAHF negative control. These are not complete GDI/VGA invocations.

File sizes, video memory/port accesses, exports, fixups and NE checksum fields remain unchanged. Source-cabinet filtering prevents substituting runtime VGA for MINI. No direct CS-prefixed writes were observed in the reviewed decoded flow; that does not exclude every indirectly generated/self-modified path.

The 386 manual lists 3 versus 2 clocks for these register forms. There is no measured desktop/FPS gain, and the change applies only when this driver is used. Full graphics validation in 86Box remains outstanding. See [R5](../README-EN.md) and the [Intel manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf).
'''
for lang,text in [('ES',v_es),('EN',v_en)]: (V/('README-'+lang+'.md')).write_text(text,encoding='utf-8')
iteration={'scope':'This R5 turn, including the separately requested VGA review','RT_build_attempts':3,'RT_first_abort':'An absolute operand in the stolen publication entry requires relocation; assertion stopped before output. Relocation handling was then retained correctly.','RT_completed_builds':2,'RT_comparison_passes':[{'comparisons':70144,'scope':'Initial head-only/stable-node fixtures.'},{'comparisons':70400,'scope':'Final IF0-only shortcut / IF1 original-loop clones, adding changed desired-node and second-clear cases.'}],'RT_frozen_state_comparisons':480,'RT_semantic_assertion_failures':0,'NTKERN_BTR_scratch_attempts':1,'NTKERN_BTR_result':'Detected already-patched gateway before any write; reviewed current fallback and rejected additional BTR as non-improving. No NTKERN binary produced.','VGA_flow_passes':1,'VGA_build_passes':1,'VGA_test_passes':1,'VGA_operand_comparisons':136302,'VGA_actual_carry_chain_comparisons':1024,'media_build_passes':2,'media_first_pass':'Preliminary Me-only RT image; not the final release.','media_final_pass':'All three final R5 images with runtime VGA and final RT. Preliminary R5 output was overwritten.','full_guest_boots':0,'graphics_benchmarks':0}
(O/'iteration-log.json').write_text(json.dumps(iteration,indent=2))
src=O/'source';src.mkdir(exist_ok=True)
for name in ['win9x-r5-build.py','win9x-r5-tests.py','win9x-r5-frozen-tests.py','win9x-r5-media-prepare.py','win9x-r5-isos.py','win9x-r5-finalize.py','win9x-vga-flow.py','win9x-vga-build.py','win9x-vga-tests.py','win9x-completion-tests.py','win9x-indirect-ne.py']:
 shutil.copyfile(TMP/name,src/name)
for f in [P/'build-lab.py',P/'r2/source/win9x-build-pe-r2.py',P/'r3/source/win9x-r3-isos.py',R/'386-cpuid-dispatch-v2/build_pe.py',R/'386-cpu-identification-audit/iso-update/microsoft_fdi.py']:shutil.copyfile(f,src/f.name)
files=[f for f in O.glob('*')if f.is_file()and f.suffix in ['.json','.md','.txt','.py']and f.name!='SHA256SUMS.json']
files+= [f for f in (O/'PE').rglob('*')if f.is_file()]
files+= [f for f in src.glob('*')if f.is_file()]
files+= [f for f in V.glob('*')if f.is_file()and f.suffix in ['.json','.md']]
files+= [f for f in (V/'patched').rglob('*')if f.is_file()]
files+= list((O/'cabs').glob('*/build.json'))
manifest={str(f.relative_to(O)).replace('\\','/'):sha(f.read_bytes())for f in files};(O/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2))
previous=R/'Windows-9x-386-ISA-R4-source-and-docs.zip';pdigest=sha(previous.read_bytes());archive=R/'Windows-9x-386-ISA-R5-source-and-docs.zip';temp=TMP/'win9x-R5-source-docs-final.zip'
with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=9)as z:
 z.writestr('README.md','# Windows 9x 386 ISA R5\n\n[Español](r5/README-ES.md) · [English](r5/README-EN.md)\n\n63 runtime VGA.DRV register simplifications per OS, plus four Me RT.SYS CAS paths. All R4 repairs preserved. Full guest graphics/boot tests remain outstanding. The previous source/documentation package is preserved unchanged under previous/.\n')
 z.write(O/'SHA256SUMS.json','r5/SHA256SUMS.json')
 for name in manifest:z.write(O/name,'r5/'+name)
 z.write(previous,'previous/'+previous.name)
 z.writestr('previous/SHA256.txt',pdigest+'  '+previous.name+'\n')
with zipfile.ZipFile(temp)as z:
 assert z.testzip()is None
 for name,digest in manifest.items():assert sha(z.read('r5/'+name))==digest,name
 assert sha(z.read('previous/'+previous.name))==pdigest
shutil.copyfile(temp,archive)
with archive.open('rb')as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
archive.with_name(archive.name+'.sha256.txt').write_text(digest+'  '+archive.name+'\n')
print(json.dumps({'status':'complete','RT_CAS_paths':4,'RT_total_comparisons':70880,'VGA_sites_per_runtime_file':63,'VGA_total_sites':189,'VGA_operand_comparisons':136302,'VGA_driver_carry_chain_comparisons':1024,'CAB_members_verified':410,'ISO':[{'system':x['system'],'path':x['output'],'sha256':x['sha256']}for x in isos],'docs_ES':str(O/'README-ES.md'),'docs_EN':str(O/'README-EN.md'),'archive':str(archive),'archive_sha256':digest,'guest_boots':0,'graphics_benchmark':False,'all_paths_exhausted':False},indent=2),flush=True)

