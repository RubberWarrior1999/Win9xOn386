"""Consolidation only. No experiment, disk image or VM launch."""
from pathlib import Path
import json,hashlib,datetime,shutil,sys
D=Path(__file__).resolve().parent;E=D.parent;S=E/'system-session-20261210-185350'
J=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
sys.path[:0]=[str(E/'source'),str(S/'source')]
from resources import allocated,usage
from host_vm_observer import vm_processes
from run_remaining_pit import alive
events=[json.loads(l) for l in (D/'pit-events.jsonl').read_text().splitlines()]
assert events[-1]['event']=='time_limit' and not alive(events[-1]['pid'])
cases=[];table=[]
for p in sorted(D.glob('timing*/*/results.json')):
 r=J(p);o=J(p.parent/'host-concurrency-observation.json');proc=J(p.parent/'process.json')
 assert not alive(proc['pid'])
 assert r['host_window_visible'] is False
 rows=[x for x in r['summary'] if x['unroll']==16 and not x['case'].startswith(('AA','BB'))]
 cases.append(dict(path=str(p.relative_to(D)),samples=len(r['rows']),emulator=r['pinned_emulator_sha256'],foreign_overlap=o['foreign_overlap_observed'],observer_errors=o['errors'],summary=rows))
 table.extend('| '+p.parent.parent.name+' | '+p.parent.name+' | '+x['case']+' | '+format(x['cycles_saved_per_operation'],'.3f')+' | '+('Sí' if o['foreign_overlap_observed'] else 'No observado')+' |' for x in rows)
a=J(D/'audit/checkpoint-final.json')
for name,h in a['hashes'].items():assert sha((D/'audit'/name).read_bytes())==h,(name,h)
for name,r in J(D/'compact/manifest.json')['artifacts'].items():
 assert sha((D/'compact'/name).read_bytes())==r['sha256']
recovered=J(D/'recovery.json');total,largest=usage();files=sorted([dict(path=str(p.relative_to(D)),bytes=p.stat().st_size,allocated=allocated(p)) for p in D.rglob('*') if p.is_file()],key=lambda x:x['allocated'],reverse=True)
samples=[]
for l in (E/'resource-samples.jsonl').read_text().splitlines():
 r=json.loads(l)
 if r['UTC']>='2026-12-12T22:51:40':samples.append(r)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
end_free=shutil.disk_usage(D).free
resource=dict(utc=now,initial_free=205935648768,final_free=end_free,initial_project_allocated=recovered['first_scan'],final_project_allocated=total,maximum_observed_project_allocated=max([total]+[r.get('session_allocated_bytes',0) for r in samples]),new_folder_allocated=sum(x['allocated'] for x in files),largest_new_files=files[:12],maximum_project_bytes_is_sampled=True,global_free_change_includes_other_projects=True,project_growth_limit=10000000000)
(D/'resource-final.json').write_text(json.dumps(resource,indent=2))
(D/'measurements-summary.json').write_text(json.dumps(cases,indent=2))
scope='''Se trabajó desde las 22:51:40 UTC del 12 de diciembre de 2026. El coordinador PIT terminó a las 23:13:46 UTC. El cierre técnico previsto era 23:18:40 y el final 23:21:40. La consolidación excedió el presupuesto solicitado. No se atribuye a Windows ese retraso. El último checkpoint histórico era 008 y mantenía un indicador de sesión activa ya vencida. recovery.json verifica ocho checkpoints encadenados, 481 registros de archivos y 138 rutas distintas, junto con los prefijos de diario y el enlace al checkpoint anterior. Se revisaron también 70 archivos posteriores del experimento Me12b. No se relanzó el coordinador histórico.

Se realizaron pruebas locales en RAM y bancos privados de 86Box, con un único coordinador y exclusión del proyecto. Las ISO, discos instalados y binarios de referencia no fueron modificados por esta sesión. No se descargaron medios ni se regeneraron imágenes históricas. Las 17 máquinas de prueba terminaron. No se certifica exclusividad absoluta del host mediante observación a intervalos.

| Sistema | Resultado individual |
|---|---|
| 98 FE | Quince módulos LE auditados. Veintiún sitios post-386 en el grafo ampliado. Reintento NTKERN nativo coherente en 48 controles. 1394BUS ofrece 84 bytes condicionales de inicialización y un auxiliar con 7 bytes potenciales. |
| 98 SE | Quince módulos LE auditados. Veintitrés sitios post-386 en el grafo. Reintento NTKERN coherente en 48 controles. 1394BUS ofrece 77 bytes condicionales y 7 potenciales en un auxiliar. No se dispone de disco instalado de SE para pruebas Windows. |
| Me | Quince módulos LE auditados. Treinta y un sitios en el grafo. 1394BUS ofrece 84 bytes condicionales. Bucle VMM 1:E363 medido en tres CPU. Me12b revisado con reinicio y apagado, con cierre de Paint pendiente. |

Las coincidencias estáticas no demuestran ejecución en un 386 ni son necesariamente instrucciones pendientes de parche. Se separaron 114 firmas crudas de CMPXCHG, CMPXCHG8B, XADD, BSWAP e INVLPG. De ellas, 35 eran interiores o atravesaban otras instrucciones, 72 no tenían un camino directo resuelto y siete estaban en fronteras de instrucciones. El alcance ampliado de 75 sitios incluye otras familias y guardas. Se analizaron 29 objetos USE16, 21 raíces LE16, inicialización DOS, fixups, servicios y entradas LE. El servicio VMM 1B5h añadió cuatro WBINVD condicionales. INVLPG Me 19:D23 continúa sin raíz certificada y no se clasifica como código muerto. Los 420 controles DOS y 768 de guardas CPUID son modelos condicionados, con negativos conservados. Ver audit/AUDIT-ES.md y summary.json para las listas completas.


Los contratos Interlocked se estudiaron desde KERNEL32 a VMM y VWIN32 con transferencia y entorno modelados. composition-controls.json registra 684 ejecuciones con pila SS.B=0/1, incluidos 288 pares locales. restart-controls.json conserva 486 controles de acceso y reanudación sintética. Exact32 mantiene PC en sus 114 controles comparables. Compact30 cambia PC en 30 de 114. No se ha demostrado la reconstrucción de #PF real, COW, accesos divididos, vida útil ni exclusión de escritores. nested-controls.json contiene 1.026 ensayos condicionados y resultados no serializables. No se afirma que la interferencia modelada sea alcanzable en Windows. Un filtro de seguridad interrumpió al agente y se conservó la evidencia sin repetir esa línea ni declarar cerrado el contrato.

La revisión independiente de Me12b verifica UID, hashes de los diarios, las 320 operaciones seriales y una historia coherente de 256 ExchangeAdd. Hubo 128 llamadas por hilo, cero solapamientos y sólo un cambio de hilo en orden de devolución. Por ello no valida contención real. Se rechazaron seis controles negativos del verificador. En el intervalo completo hubo 77 CompareExchange VWIN32, 45 coincidencias y 32 diferencias, más una excepción en la ruta protegida anterior a VWIN32. La captura de excepción contiene la escritura esperada y el proceso termina con FFFFFFFF. Las dos inicializaciones devolvieron EAX=4. Notepad y Calc terminaron correctamente. Paint abrió, pero al cierre devolvió WAIT_TIMEOUT=258 y STILL_ACTIVE=259. La imagen conservada muestra Paint abierto. No se atribuye el tiempo de espera a una instrucción incompatible sin evidencia adicional.

Se construyó guest-r4/R10EUX.EXE, 31.574 bytes, con -march=i386 y sin CRT. Comprueba exportaciones de 55 importaciones en los tres sistemas stock. Añade semáforos por rondas para exigir alternancia entre hilos, y selecciona una ventana principal visible, habilitada, estable y sin propietario antes de enviar WM_CLOSE. No termina procesos por fuerza. Es un instrumento preparado, todavía sin ejecución en Windows y sin admisión funcional. No sustituye los resultados históricos.

En 1394BUS se investigaron 54 BSWAP de selector 386, dieciocho por sistema, y 22 enlaces evitables. Se conservaron 6.840 pares normales y 88 reinicios sintéticos. Los 22 controles de lectura de instrucciones hallaron 17 cambios de dirección de fallo y cinco fallos omitidos, por lo que siguen vetados. Los enlaces directos también alteran la ruta anterior a inicialización. Las entradas de cinco bytes requerirían doce bytes para reintegrar la secuencia general, un déficit de siete.

FE RVA B7B y SE RVA 1552 admiten localmente BSWAP EAX; AND EAX,FFFFh por SHR EAX,16; XCHG AL,AH; TEST EAX,EAX de siete bytes. Z3 y 768 pares sostienen el resultado y los flags definidos. AF conserva su carácter indefinido. La publicación in-place introduce una escritura en otra página y una imagen intermedia incorrecta, y permanece vetada. Una propuesta independiente cambia sólo el auxiliar 386 en FE 8060 y SE 9330, conserva el selector, reduce de 42 a 39 instrucciones y deja siete bytes condicionales. Pasó 512 pares y 16 controles de pila protegida. Quedan residencia, observadores asíncronos y referencias.

La compactación estable de inicialización de 1394BUS libera potencialmente 84/77/84 bytes FE/SE/Me en 35 fragmentos, después de revisar 7.424 residuos de alineación. No constituyen una reserva contigua. La variante densa de 141 bytes por módulo mueve PC de escritura y no se acumula con la estable. La reutilización de los fragmentos exige cerrar la publicación, ausencia de escritores y observadores y los permisos reales. Cero bytes certificados recuperados en entregables, cero trampolines eliminados y cero cambios integrados por sistema.

Las demostraciones aritméticas, los controles de tamaños de pila y el método de inicialización se reutilizaron entre sistemas, con fuentes y hashes propios. No se trasladaron offsets ni contratos por similitud. Las variantes originales y los perfiles superiores se conservaron.
'''
report='# SESSION-9X-30MIN-FINAL\n\n'+scope+'\n\nMediciones PIT\n\nSe completaron '+str(len(cases))+' bancos y '+str(sum(x['samples'] for x in cases))+' muestras. La tabla muestra el ahorro por operación con desenrollado 16. Los valores proceden del modelo de 86Box y de su PIT emulado. Incluyen controles A/A y B/B y orden ABBA/BAAB. No se midió una mejora global dentro de Windows. Los costes de guardas y operaciones sin llamada corresponden exactamente al protocolo de cada banco. El banco Am5x86 133 de CompareExchange tuvo solapamiento observado con una VM ajena. Las restantes filas sin solapamiento observado tampoco certifican exclusividad continua del host.\n\n| Banco | CPU | Comparación | Ciclos ahorrados | Solapamiento observado |\n|---|---|---|---:|---|\n'+'\n'.join(table)+'''
\nLos resultados del bucle VMM mantienen sus siete bytes y ahorran aproximadamente dos ciclos en Am386 y uno en DX2/DX4. Es una medición local con salida común adaptada, sin el proveedor completo ni frecuencia real de presión de memoria. No produce bytes libres. La comparación de CompareExchange confirma aproximadamente un ciclo en los dos Am5x86 con igualdad y cero en desigualdad en este modelo. Las muestras y rangos empíricos completos quedan en measurements-summary.json y cada results.json. No se confunden con intervalos de confianza estadística.

Los perfiles Am5x86 para IOS, NIC, guardas, decodificación y presión siguen pendientes. El coordinador terminó por presupuesto antes de iniciarlos. El banco RF no se ejecutó en esta ronda. El ahorro medido del helper NIC no demuestra ausencia de escritores NMI ni el contrato de su publicación. Las sustituciones IOS conservan sus obligaciones previas de EFLAGS y contexto. No se integran por tener una cifra favorable.

Siguientes obligaciones, en orden de prioridad. Ejecutar y calificar el instrumento R4 en una cohorte Windows privada futura. Obtener frecuencias reales de los sitios candidatos y validar contención. Cerrar observadores de código y publicación de 1394BUS. Completar las CPU pendientes antes de decidir perfiles. Mantener el original cuando falte prueba.

Archivos modificados por esta ronda. Únicamente los archivos de esta carpeta, inventariados en FINAL-MANIFEST.json. Los fuentes, resultados y manifiestos de audit y compact tienen sus certificados propios. contracts conserva scripts y tres JSON de pruebas. build_r4.py y sus fragmentos generan el instrumento nuevo. pit_session.py utiliza los bancos anteriores verificados por hash con salida y plazo propios. recheck_me.py revisa evidencia histórica sin acceder a RAW. No hubo reconstrucción CAB/ISO ni validación nueva de instalación FE/SE. No se borraron datos.

Reproducción. Revisar recovery.json y los manifiestos antes de repetir pruebas. Las instrucciones del auditor se encuentran en audit/AUDIT-ES.md. Para compactación revisar compact/COMPACT-ES.md. Cada banco conserva protocol.json, bytes, configuración, UID, resultados y observación del host. pit_session.py está acotado al plazo de esta sesión y preserva carpetas existentes, por lo que no sirve para relanzar silenciosamente una ronda. Una repetición justificada necesita otra carpeta y otro plazo. build_r4.py genera una sola entrega y verifica los proveedores stock locales. Su EXE nunca se instaló durante esta sesión.
'''
report+='\n\nAlmacenamiento\n\nSSD inicial '+str(resource['initial_free'])+' bytes. SSD final '+str(end_free)+' bytes. Proyecto inicial '+str(resource['initial_project_allocated'])+' bytes asignados. Proyecto final '+str(total)+' bytes. Máximo observado '+str(resource['maximum_observed_project_allocated'])+' bytes. La variación global incluye otros proyectos. Los muestreos no certifican un máximo continuo. La carpeta de esta ronda ocupa '+str(resource['new_folder_allocated'])+' bytes asignados antes del informe. Continúan vigentes el límite acumulado de 10 GB y las reservas anteriores. resource-final.json enumera los doce archivos nuevos mayores.\n'
(D/'SESSION-9X-30MIN-FINAL.md').write_text(report,encoding='utf-8')
state='Sesión consolidada. '+now+'\n\nEl informe SESSION-9X-30MIN-FINAL.md recoge los resultados y las limitaciones. Diecisiete bancos PIT completos. Ninguna VM propia ni coordinador activo. Referencias e ISO intactas por acción de esta sesión. No hay integración nueva ni bytes libres certificados. R4 compilado y pendiente de prueba Windows.\n\nSiguiente checkpoint de trabajo es esta carpeta y su FINAL-MANIFEST.json. No reanudar automáticamente los coordinadores anteriores.\n'
(D/'CURRENT-STATE.md').write_text(state)
with (D/'INTERRUPTIONS.md').open('a',encoding='utf-8') as f:f.write('\nCierre consolidado '+now+'. La revisión del reloj tras la pausa de interacción mostró 23:31 UTC. Los experimentos PIT habían cerrado a 23:13:46. La documentación final excedió el plazo solicitado, sin nuevos ensayos tras recuperarse el reloj. Causa exacta del intervalo sin actividad del agente no confirmada.\n')
manifest={str(p.relative_to(D)):dict(bytes=p.stat().st_size,sha256=sha(p.read_bytes())) for p in D.rglob('*') if p.is_file() and p.name!='FINAL-MANIFEST.json' and 'process.json'!=p.name and p.suffix!='.log' and p.name!='automation-requests.jsonl'}
(D/'FINAL-MANIFEST.json').write_text(json.dumps(dict(utc=now,files=manifest,process_auth_logs_preserved_but_not_embedded=True),indent=2))
assert all(sha((D/p).read_bytes())==r['sha256'] for p,r in manifest.items())
print(json.dumps(dict(banks=len(cases),samples=sum(x['samples'] for x in cases),manifest_files=len(manifest),free=end_free,allocated=total,new_allocated=resource['new_folder_allocated'])))
