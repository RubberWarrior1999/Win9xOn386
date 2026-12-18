"""Render compact bilingual checkpoint documentation from executed evidence."""
from resources import P,O
from pathlib import Path
import json,datetime,re
from storage_report import make as storage
def load(name):return json.loads((O/name).read_text())
def link(label,name):return '['+label+'](<'+str((O/name).resolve()).replace('\\','/')+'>)'
def readable(text):
 out=[];fenced=False
 for line in text.splitlines():
  if line.startswith('```'):fenced=not fenced;out.append(line);continue
  if fenced or re.fullmatch(r'[| :\-]+',line):out.append(line);continue
  parts=re.split(r'(`[^`]*`|\[[^\]]*\]\([^)]*\)|https?://[^\s)]+|\b\d{1,3}(?:,\d{3})+\b)',line)
  for k in range(0,len(parts),2):
   t=parts[k].replace('Windows9x','Windows 9x').replace('MeCirrus','Me con Cirrus').replace(' yMe',' y Me').replace('Intel486','Intel 486').replace('IntelDX4','Intel DX4').replace('segmentoNE','segmento NE ').replace('objetoLE','objeto LE ')
   t=re.sub(r'([,;])(?=\S)',r'\1 ',t)
   t=re.sub(r':(?=[^\s\d\\/])',': ',t)
   t=re.sub(r'\b(Los|los|Las|las|de|a|en|En|con|por|El|el|la|al|y|No|no|Se|sus|All|all|of|and|the|The|most|with|from|to|at|these|current|s|registró|capturó|demostraron|repitieron|contiene|conservan|tiene|tienen|unos|añade|sobre|fase|fases|modo|error|produce|produced|generated|adding|compared|retaining|completed|with|remain|covers|captured|reproduced|reconciles|expanded|queries|consultas|ejecutaron|perdió|agrega|ejecuta|puerto|índice|offset|archivo|objeto|banco|manipuladores|manejadores|anchuras|direcciones|unroll|saves|exact)(?=\d)',r'\1 ',t)
   t=re.sub(r'(?<=\d)(UTC|GB|GiB|MiB|KiB|bpp|bytes|píxeles|objetos|archivos|consultas|controles|superficies|fases|eventos|flujos|casos|ciclos|entradas|instrucciones|s)(?=\b)',r' \1',t)
   parts[k]=t
  for k in range(1,len(parts),2):
   if parts[k][:1].isdigit() and re.search(r'[A-Za-z]\.$',parts[k-1]):parts[k-1]+=' '
  out.append(''.join(parts))
 return '\n'.join(out)+'\n'
def main():
 st=storage();cost=load('cost-catalogue.json');cache=load('tool-cache-benchmark.json');utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
 table=['| CPU | IMUL ×−6 compacto | ADD+LEA rápido | 2194 compacto16 | 2194 C7 exacto17 |','|---|---:|---:|---:|---:|']
 for cpu,name in [('386','Am386 DX-40'),('dx2','Intel486DX2-66'),('dx4','IntelDX4-100'),('am5x86','Am5x86-133'),('am5x86_160','Am5x86-160 experimental')]:
  data={r['case']:r for r in cost['rows'] if r['cpu']==cpu and r['unroll']==16};table.append('| '+name+' | '+' | '.join(f"{data[k]['cycles_saved_per_operation']:.4f}" for k in ['NEG_compact_minus6','NEG_fast_ADD_LEA','2194_compact16','2194_exact17_C7'])+' |')
 costs='\n'.join(table)
 largest='\n'.join(f"| `{r['path']}` | {r['allocated_bytes']:,} |" for r in st['largest_new_files'][:8])
 es=f'''# Windows9x R10d: checkpoint de investigación, contratos y mediciones

Fecha de este checkpoint: {utc}. La sesión empezó el 6 de diciembre de2026 a las05:51:30UTC. Se trabajó en copias privadas, sin ventanas visibles. Las tres ISO R6e continúan intactas. No se instaló una nueva superoptimización de Windows ni se promocionó una ISO.

## Resultados concretos y comparación con R10c

| Indicador | R10c conservado | R10d ejecutado |
|---|---:|---:|
| Fases gráficas de FE | 8 | 12 |
| Parejas de matriz anterior | 49 | 49, payload idéntico salvo UID |
| Nuevos casos de fases9–12 | 0 | 80 |
| Comparación exacta nueva | No en esta campaña | 655.360 píxeles BGR, cero diferencias |
| Objetos generados en la referencia elegida | 417 | 573 en FE-A3;575 en FE-A1/A2 |
| Formas completas distintas de CFG | 116 | 177;61 nuevas |
| #PF generados y reintentos completados | 25.810 | 25.897 en FE-A3 |
| Captura de contexto | Muestras por grupos | Todos los25.897 eventos, sin pérdidas |
| Prototipos DF=0 compactos | 157 | 195 sobre FE-A2;no instalados |
| Bytes potenciales acumulados entre generaciones | 1.024 | 1.214;no son espacio persistente |
| Nuevas integraciones certificadas en Windows | 0 | 0 |
| Nuevos auxiliares/trampolines eliminados en Windows | 0 | 0 |

FE-A1/A2/A3 son ejecuciones nuevas; los análisis repetidos de R10c no se cuentan como nuevos arranques. FE-A1 y A2 tienen575 objetos y el mismo contenido de sus1.150 flujos de objeto/bitmap. FE-A3 utiliza el comparador de píxeles y produce573 objetos: no se confunden esas poblaciones ni se suman como formas únicas. Los195 prototipos pertenecen al análisis de FE-A2;las248 oportunidades locales ponderadas de FE-A3 son sitios/chunks, no248 prototipos completos.

## Campaña gráfica y prueba del comparador

Configuración FE: Am386 DX-40,32MiB,Cirrus GD5422 ISA,640×480×8. Se confirmaron la profundidad real y las entradas a CIRRUS.DRV y DIBENG;el nombre de la tarjeta en la configuración del emulador por sí solo no se usa como evidencia del controlador activo.

Las fases1–8 anteriores se conservaron. La fase9 agrega49 combinaciones de anchuras1,3,7,16,31,33,65 y operaciones/orientaciones;la10 añade seis rellenos con recorte y tres comparaciones de texto;la11 ejecuta16 transferencias pantalla/superficie cerca de cuatro fronteras de64KiB;la12 añade seis repintados de ventanas STATIC superpuestas. Los77 casos no textuales tienen un oráculo escalar;los tres de texto comparan dos rutas GDI y no demuestran independientemente el rasterizador de fuentes. Son cargas sintéticas ampliadas, no una colección de videojuegos ni una medida de aplicaciones representativa de todos los usos.

FE-A3 comparó todos los píxeles de80 superficies completas de128×64. El comparador produjo controles `[0,1,0,0]`:igualdad,un bit BGR alterado,restauración y cambio sólo de alfa ignorado. Hubo cero errores de API y cero diferencias BGR. Las49 parejas antiguas conservan su regresión de payload/hashes;no se convierten retrospectivamente en una comparación píxel a píxel.

Evidencia: {link('resultados gráficos','windows/fe-A3/graphics-analysis.json')}, {link('calificación de CFG','windows/fe-A3/generated-code-qualification.json')}.

## Excepciones y bancos: contratos nuevos con alcance delimitado

FE-A3 capturó12.842 fallos error4,12.843 error5,143 error6 y69 error7. Los25.897 regresaron primero al sitio original y completaron el reintento;no quedaron profundidades pendientes ni eventos descartados. Se conservaron GPR,DF y las banderas aritméticas materializadas en esos retornos. Se capturó también la página del operando antes del fallo en cada evento. Esto describe los binarios originales;no certifica automáticamente una secuencia transformada.

Las bases de DS/ES sí pueden cambiar legítimamente. El manejador empieza en `C00758C8h` en esta ejecución;calcula el banco a partir de CR2 y un inmediato mutable. En25.875 eventos la rama de actualización satisface la relación observada. Los22 restantes toman la salida de rango hacia el manejador anterior y mantienen las bases:entrar al encabezado de VFLATD no implica ejecutar su cambio de banco. El primer ensayo que impuso esa relación a todas las entradas quedó conservado como resultado negativo.

La ruta observada actualiza el inmediato de `SUB EAX,imm32` en `C00758D0h..C00758D3h`,escribe bytes de base de descriptor en `C0075E94h` y `C0075E97h`,recarga ES/DS y programa el puerto3CEh,índice9. Es código que se modifica a sí mismo:su inmediato es estado del selector y queda protegido contra propagación constante y reutilización como espacio libre. Estas direcciones son de esta captura, no offsets estáticos transferibles a otros sistemas.

Z3 demuestra separadamente la relación modular de apertura con base alineada a64KiB y sin desbordamiento lineal,y la codificación física de banco Cirrus bajo `bank<16`. Se conserva el contraejemplo banco16:el campo de cuatro bits lo trunca. La cota matemática anterior de4MiB no constituye por sí sola un contrato físico de VRAM. Se mantiene el rechazo de ensanchar cuatro lecturas de byte a un DWORD que cruce una frontera de banco.

El archivo stock VFLATD tiene una plantilla candidata en objetoLE1,offset144h,archivo744h..790h. Las instrucciones reales de los manejadores4/5/7 están desensambladas a partir de sus ventanas ejecutadas. Falta demostrar toda la cadena de construcción/especialización y la propiedad del módulo dentro del VMM32 empaquetado;la semejanza con la plantilla no cierra esa obligación.

Evidencia: {link('todos los PF','windows/fe-A3/full-PF-analysis.json')}, {link('certificado finito de bancos','bank-event-certificate.json')}, {link('rutas ejecutadas','bank-contract/runtime-banked-handler-paths.json')}, {link('relación condicional','banked-restart-contract.json')}.

## Vida del objeto19 y observadores de código

El observador v3 amplió la captura a todas las fases:519 cambios de ventanas iniciales y3.900 operaciones REP de almacenamiento,sin descartes. Las4.635 copias desde el objeto19 tienen testigo de una de209 limpiezas completas con la misma base y el mismo CR3 antes de la lectura. Se reprodujeron los dos teoremas compartidos sobre cobertura USE16 REP STOSD e independencia del código anterior;no se duplicaron sus archivos.

El cierre es local al instante de limpieza:los bytes escritos a cero dejan de depender de su contenido anterior. No demuestra todos los consumidores,alias,liberaciones,reentrada o caminos concurrentes posteriores. La versión v2 perdió19 ventanas iniciales;v3 corrigió esa cobertura y preservó el resultado anterior. Ningún byte mutable se ha asignado a auxiliares persistentes.

Evidencia: {link('cobertura de las limpiezas','windows/fe-A3/zero-coverage-review.json')}, {link('análisis temporal','windows/fe-A3/runtime-buffer-contract-analysis.json')}.

## SMT, modos y familias de cadenas

Se repitieron246 consultas históricas con verificación separada de factibilidad:todos los dominios fueron SAT;205 consultas de diferencia fueron UNSAT y41 SAT,con los resultados anteriores reproducidos. Es una auditoría sobre evidencia histórica,no246 nuevas pruebas de Windows. Los controles rechazan dominios contradictorios y prefijos LOCK/REP fuera de sus modelos específicos;el modelo distingue USE16/USE32 y overrides como FS.

El inventario R10d contiene377 archivos SMT:326 UNSAT y51 SAT en la reproducción final. Los SAT incluyen contraejemplos conservados;no son fallos que deban ocultarse. Los estados finales,las excepciones de operandos,la alcanzabilidad,los observadores y la concurrencia siguen siendo obligaciones distintas.

Se ejecutaron816 controles de MOVS/LODS/STOS/CMPS/SCAS,anchuras1/2/4,modos y direcciones16/32,DF0/1,REP/REPE/REPNE y cuentas cero/no cero,contra una referencia escalar independiente y Unicorn existente. Los816 estados finales de RAM/GPR/flags coincidieron;672 trazas ordenadas coincidieron. En144 casos CMPS,Unicorn notificó lecturas ES antes de DS:el orden queda abierto y no se atribuye a Windows ni se generaliza a MMIO. Se demostraron24 invariantes modulares de punteros;se conservan contraejemplos de mitades superiores,cuenta cero,ZF inicial y solapamiento. No se ejecutó un trabajo nuevo de QEMU.

Las siete parejas del modelo local incluyen cinco con igualdad de estado final y contexto de fallo de operandos,y dos sesgadas con igualdad final pero contraejemplo excepcional en EDI. El candidato inverso de diez bytes sigue rechazado bajo el contrato completo. Los40 sitios DF=1 anteriores no se convierten en40 sustituciones aprobadas.

Una ROM de32 píxeles ejecutó los cuerpos completos original/STOS compacto en Am386 y DX2,bajo cuatro posiciones junto a una página ausente. En cada CPU hubo ocho fallos/reintentos emparejados,marcos completos iguales,32 píxeles exactos y guardas intactas. Es Ring0/RAM:Ring3,MMIO,COW y Windows requieren sus propias pruebas. Las revisiones negativas r1/r2 del instrumental se conservaron;la r3 inicializa idénticamente la futura pila del marco de excepción.

Evidencia: {link('auditoría histórica','verifier-audit.json')}, {link('modelo y controles','model-domain-review.json')}, {link('cadenas','string-family-contracts.json')}, {link('ROM Am386','fault-boundary-r3/386/results.json')}, {link('inventario SMT','proof-inventory.json')}.

## DIBENG aritmético: bytes, offsets y Pareto

En los tres módulos stock,segmentoNE1:09C3h corresponde al offset de archivo1003h;segmento3:2194h al3B74h. Esos offsets de archivo sólo son válidos para los SHA enumerados en el manifiesto. No hay fixups solapados en las dos ventanas;esto no demuestra la ausencia de entradas indirectas ni observadores.

| Sitio/variante USE16 | Bytes | Longitud |
|---|---|---:|
| 1:09C3 original NEG/IMUL6/ADD | `F7D8 6BC006 03F0` | 7 |
| Compacta IMUL−6/ADD | `6BC0FA 03F0` | 5 |
| Rápida NEG/ADD/LEA/ADD | `F7D8 01C0 678D0440 03F0` | 10 |
| 3:2194 original MOV/AND/CMP | `668BF0 6681E6000000E0 6681FE000000C0` | 17 |
| Compacta MOVimm/AND/CMP | `66BE000000E0 6621C6 6681FE000000C0` | 16 |
| Exacta C7 MOVimm/AND/CMP | `66C7C6000000E0 6621C6 6681FE000000C0` | 17 |

Z3 demostró los registros completos y las banderas finales de las dos alternativas de09C3 para todos los valores de entrada. La aritmética es módulo2^16;las mitades superiores se conservan y ADD SI,AX vuelve a definir las banderas finales. No se exige que EAX tenga su mitad superior a cero para la LEA truncada a AX. Escribir sólo cinco bytes sobre siete dejaría ejecutar el ADD antiguo restante:se necesita reconstrucción o compactación certificada,que no se ha instalado.

Las alternativas de2194 también tienen igualdad final demostrada. La forma C7 conserva el final del bloque y la posición del CMP,aunque cambia una frontera interna. La flexibilización de TF/#DB del perfil Performance no elimina las obligaciones de entradas,lecturas de código o recuperación.

El manual Intel da9–14 ciclos para IMUL registro con inmediato8 y describe terminación anticipada;NEG/ADD/LEA tienen costes base separados. Para estas constantes,el cálculo documental base da13 ciclos al cuerpo original de09C3,11 al compacto y8 al rápido,antes de costes adicionales de prefijos/búsqueda y del modelo de memoria. No se usa ese cálculo como medida física ni para sustituir la medición del cuerpo completo. [Intel IMUL](https://www.scs.stanford.edu/05au-cs240c/lab/i386/IMUL.htm),[NEG](https://www.scs.stanford.edu/05au-cs240c/lab/i386/NEG.htm),[ADD](https://www.scs.stanford.edu/05au-cs240c/lab/i386/ADD.htm),[LEA](https://www.scs.stanford.edu/05au-cs240c/lab/i386/LEA.htm).

Evidencia: {link('sitios de los tres sistemas','arithmetic-sites-three-systems.json')}, {link('IMUL/ADD+LEA','ADD-LEA-USE16-proof.json')}, {link('alternativas2194','DIBENG-2194-encoding-proofs.json')}.

## PIT: resultados de cinco perfiles independientes

La serie aceptada es `timing-common-caller-r2`. Conserva dirección y bytes del llamador entre variantes,alineación nativa0 para2194 y3 para09C3,cuerpo USE16 real,preparación idéntica,controles A/A,órdenes ABBA/BAAB y desenrollados1/4/16. La captura y los controles funcionales quedan fuera del tiempo medido. Se mantienen todos los valores y rangos empíricos;no son intervalos de confianza estadísticos.

La tabla muestra ciclos ahorrados por operación con desenrollado16 en el intérprete de86Box;un valor negativo indica regresión. No es rendimiento de hardware físico ni una mejora medida dentro de Windows.

{costs}

La compacta IMUL−6 y la rápida ADD+LEA permanecen en Pareto:tamaño frente a velocidad. En Am386,la rápida varía aproximadamente6,1–8 ciclos según desenrollado/contexto. La compacta2194 ahorra un byte potencial pero no ciclos reproducibles en la disposición corregida;C7 pierde aproximadamente dos ciclos en Am386. No se presenta ya como un ahorro Windows de dos ciclos.

Las series de cadenas confirmaron aproximadamente un ciclo favorable para LODS inverso en Am386 y una regresión de tres en486. STOS inverso depende de alineación:con destino no alineado mejora en Am386 pero empeora en486;alineado mejora en ambos. El candidato sesgado tiene ventajas locales de tiempo pero mantiene el veto excepcional. Las series exploratorias con preparación dentro del cuerpo,las disposiciones anteriores y el error de solapamiento captura/contador de la primera serie common-caller están conservados y separados de esta tabla.

No se encontró el código privado Server2003v64;se implementaron los controles solicitados usando las referencias disponibles. No se afirma haber ejecutado el instrumental exacto de esa otra investigación.

Evidencia: {link('catálogo90 filas','cost-catalogue.json')}, {link('datos Am386 aceptados','timing-common-caller-r2/386/results.json')}.

## Frecuencias y selección de trabajo

FE-A3 registró573 objetos,3.541 copias,1.189 copias de recetas,575 entradas desde fuera del objeto y12.065 entradas contando retrocesos del bucle. Los2.341.152 intentos se reconcilian con2.315.255 instrucciones/REP completados y25.897 abortos;no hubo REP parciales pendientes. Los contadores de generación no se confunden con ejecuciones.

La forma más frecuente aporta456.980 completadas,aproximadamente19,74% del total,y25.640 abortos. Las oportunidades locales trasladadas mediante hashes de CFG completos suman12.898 comienzos STOS y3.104 LODS completados. Esto prioriza el cierre de sus contratos,no autoriza multiplicar una ganancia ROM de otra forma por esos conteos.

El sitio DIBENG3:2194 tuvo523 entradas calificadas en FE-A3,527 en FE-A2 y285 en Me-A1. No se calificaron entradas1:09C3 en estas cargas;un cero de cobertura no demuestra que sea inalcanzable. Falta medir con precisión el coste de generación/compactación/selección y su amortización antes de instalar un optimizador dinámico.

Evidencia: {link('prioridades dinámicas','generated-frequency-priorities.json')}, {link('sitios calificados','qualified-site-frequencies.json')}.

## FE,SE y Me: resultados separados

Los tres constructores que seleccionan DIBENG stock se revalidaron por hash,21 segmentos,tablas de entradas,fixups y coherencia fastload. FE/SE usan SHA `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`;Me `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`. Se conservan los1.580 bytes de cola,58.784 de fastload y251.072 de diferencia de archivo como categorías estructurales anteriores,no como RAM ahorrada ni reducción comprimida de ISO medida.

FE completó la campaña indicada. Me-A1 arrancó con DIBENG stock y completó12 fases y80 hashes,cero errores API,pero en VGA640×480×4bpp. Se calificaron907 entradas VGA.DRV y285 DIBENG3:2194;el capturador de generación dependiente del cargador FE no registró objetos en Me y eso no significa que DIBENG no se ejecute.

Me-A2 falló en DIF_INSTALLDEVICE con error2. Me-A3 falló al abrir la clave del dispositivo con error13. Me-A4 creó esa clave mediante SetupDiCreateDevRegKeyA,aplicó la sección original del INF y reinició;el registro guardó modo8 pero la pantalla continuó4bpp. Me-A5 reintentó la instalación de clase después de esa creación y volvió a error2;la clave de software anterior fue retirada por el instalador fallido. Se conservan logs,árboles CREG vivos y checkpoints de cada estado. No se declaró fallo de Windows ni se vaciaron arbitrariamente ConfigFlags,PTE o políticas de firma. La causa exacta del archivo/estado ausente sigue abierta;el aviso certclas.inf no demuestra por sí solo ser la causa.

SE no tiene disco instalado retenido disponible;el usuario confirmó que no lo conserva. Recibe auditoría estructural y de bytes,no una prueba de arranque inventada. No se descargaron medios ni se reconstruyó una instalación histórica. Los cierres de emulador no se presentan como apagados limpios de Windows ni como estabilidad prolongada de una variante nueva.

Evidencia: {link('auditoríaNE','stock-NE-constructor-audit.json')}, {link('Me VGA','windows/me-A1/results.json')}, {link('último intento Me','windows/me-A5/results.json')}, {link('configuración Me','windows/me-A5/configuration-audit/live-display-registry.json')}.

## Instrumental, conservación y libros de espacio

Se crearon tres observadores privados cambiando sólo su unidad automation.c;se enlazaron los objetos disponibles,sin editar núcleos de CPU. v1 guardaba flags aritméticos lazy sin materializar y no se usa para certificarlos;v2 añadió lectura pura materializada y páginas previas;v3 amplió la vida observada del búfer a todas las fases. Cada ejecución conserva el hash del ejecutable. Los UID únicos y el buzón firmado se comprueban independientemente del CR3 actual;las fases diagnósticas98/99 no constituyen por sí mismas prueba de actividad del invitado. La comunicación del ensayo escribe sólo sus comandos de buzón;no se alteraron manejadores,PTE ni código Windows para suprimir fallos.

La caché por contenido redujo el análisis de573 objetos de {cache['baseline_median_seconds']:.3f}s a {cache['cached_median_seconds']:.3f}s medianos,aceleración {cache['observed_speedup']:.2f}× en ABBA/BAAB con concurrencia anfitriona registrada. Redujo decodificaciones573→307 y comprobó el resultado completo idéntico,con707 aciertos de contenido en el control operativo. Modo,raíces,base,presupuesto y versión del decodificador forman la clave. Se conservan hashes por objeto y todas las comprobaciones de entradas;no se cacheó una aprobación SMT eliminando obligaciones.

Los1.214 bytes acumulados de prototipos dinámicos no son1.214 bytes residentes libres. Se mantienen independientes de los609 bytes anteriores protegidos de ACPI/1394BUS y de las expansiones de DIBENG. Hay cero bytes persistentes nuevos certificados,cero asignados,cero auxiliares reintegrados y cero trampolines eliminados en Windows durante R10d. La asignación de XADD y CMPXCHG,seguida de BSWAP,carece todavía de destinos persistentes certificados;los bytes de otros módulos o generaciones no son recursos intercambiables. Las seis reintegraciones CMPXCHG anteriores de KS/NIC1394 mantienen sus obligaciones de escritores,NMI,atomicidad y recuperación;no recibieron una nueva certificación global en esta sesión.

Se preservaron contraejemplos,resultados negativos y referencias. La verificación final comparó15 archivos de referencia,incluidas las tres ISO y los discos fuente,y dos archivos Strict comprimidos,que se descomprimieron incrementalmente sólo hacia SHA-256. Todos coinciden;no se restauraron imágenes Strict eliminadas. No se reconstruyeron cadenas CAB/ISO en R10d:su verificación histórica no se cuenta como una extracción nueva.

Evidencia: {link('medición del instrumental','tool-cache-benchmark.json')}, {link('control operativo','windows/fe-A3/cached-qualification-control.json')}, {link('conservación','reference-preservation.json')}, {link('biblioteca17 contratos y SCC','contract-library.json')}.

## Almacenamiento y coordinación

GB son10^9 bytes. Espacio SSD inicial:{st['initial_SSD_free_bytes']/1e9:.3f}GB;final de este checkpoint:{st['final_SSD_free_bytes']/1e9:.3f}GB;mínimo observado:{st['minimum_observed_SSD_free_bytes']/1e9:.3f}GB. Crecimiento neto del proyecto:{st['net_project_growth_bytes']/1e9:.3f}GB;máximo observado por muestreo:{st['maximum_observed_net_project_growth_bytes']/1e9:.3f}GB. El aumento del espacio libre global refleja también otros proyectos y no se atribuye a una limpieza propia.

Se aplicaron guardas antes de imágenes/capturas y periódicamente durante las VM:reserva10GB,presupuesto5GB,prohibición de nuevas imágenes/trazas extensas por debajo de35GB y análisis de bajo consumo a25GB. Diez controles de frontera pasaron sin asignar imágenes de prueba. Por debajo de la reserva se permite únicamente análisis sin crecimiento;no se obliga a detener las matemáticas por actividad externa.

Se mantuvo como máximo una VM Windows y dos ROM pequeñas de manera simultánea,a prioridad baja. Sólo quedan dos discos privados completos de esta sesión,FE-A3 yMe-A5. Los estados previos se conservan como deltas zlib de64KiB contra fuentes congeladas;cada reconstrucción se comparó byte a byte y por hash antes de reutilizar el archivo privado. Los objetos y bitmaps repetidos se almacenan por contenido con verificación de todos los flujos. No se creó un ZIP de documentación con imágenes o RAM duplicadas.

| Archivos nuevos mayores | Bytes asignados |
|---|---:|
{largest}

Los tamaños finales exactos,el pico muestreado y su fecha están en {link('consumo','storage-summary.json')};no se afirma un máximo continuo no observado.

## Cola y decisiones restantes

Se cerraron las regresiones finitas de FE,los retornos originales capturados,la relación de banco por rama,los límites estructurales de tres NE,la aritmética local y los controles indicados. La biblioteca distingue contratos locales,condicionales,finitos y globales abiertos;una SCC no es una prueba.

Siguen abiertos:propiedad/construcción completa de VFLATD,consumidores y alias globales del objeto19,todas las entradas indirectas,concurrencia/reentrada,recuperación Ring3 de cada variante,selección nativa486 de una integración nueva,coste de generación,MeCirrus y SE en ejecución. El cierre de esas obligaciones precede a instalar un candidato. No se promocionaron los195 prototipos ni se atribuyó estabilidad de los originales a ellos. La mejora de rendimiento Windows de la nueva variante permanece sin medir.

La cola y los checkpoints conservan hipótesis,resultados,cierres y bloqueos. {link('Cola persistente','queue.json')}, {link('recetas de reproducción','REPRODUCTION.md')}.
'''
 es=es.replace('Se demostraron24 invariantes','Se demostraron12 invariantes')
 (O/'REPORT-ES.md').write_text(readable(es),encoding='utf-8')
 en=f'''# Windows9x R10d research checkpoint

{utc}. All3 R6e ISOs,Strict archives and retained source disks remain unchanged. No new Windows optimization or ISO was promoted. Work ran offscreen with at most1 Windows VM and2 small ROM VMs,below normal host priority.

FE completed12 phases,retaining49 legacy matrix regressions and adding80 cases. FE-A3 compared655,360 complete BGR pixels with0 differences;the comparator detected an injected bit difference. It generated573 objects and177 complete CFG forms,61 more than R10c's116. FE-A1/A2 produced575 objects;these populations are distinguished.

All25,897 generated page faults were captured without drops and retried successfully:12,842 error4,12,843 error5,143 error6,69 error7. Original GPR,DF and materialized arithmetic flags were restored.25,875 faults took the bank-update arm and22 range-rejected faults chained to the previous handler. Every bank-update event satisfied the observed selector relation. The handler's self-modified SUB immediate is protected state,not constant/free space. A separate SMT contract requires bank<16 for the actual Cirrus four-bit register;bank16 truncation remains a counterexample.

The same-base/same-CR3 reset analysis covers4,635 source-object19 copies with209 complete zero-fill witnesses. This closes byte independence at those reset boundaries,not every later consumer,alias or concurrency path. v3 captured519 first-window changes and3,900 REP stores without drops.

The local synthesis expanded157 DF0 prototypes to195 over FE-A2,1,214 cumulative potential bytes. Persistent certified bytes,installed transformations,helper reintegrations and removed Windows trampolines remain0. DF1 biased-store fault counterexamples remain rejected. No shared bytes are transferred across modules or generated lifetimes.

Historical SMT replay reproduced246 queries after separate feasible-domain checks. The current377-file inventory reproduced326 UNSAT and51 SAT results,including negative controls.816 scalar-reference/Unicorn string tests matched final RAM/GPR/flags;144 CMPS cases retain unresolved read ordering. A separate offscreen Am386/DX2 Ring0 RAM fixture compared complete32-pixel kernels at four page boundaries,with8 paired faults/retries perCPU and exact results. These fixtures are not Windows,Ring3,MMIO,COW or concurrency certificates.

## USE16 timing,cycles saved in the86Box model

The accepted common-caller-r2 protocol preserves caller/body addresses,uses native NE alignment,untimed state controls,A/A,ABBA/BAAB and unroll1/4/16. All outliers remain. The table selects unroll16;it is not physical hardware or Windows throughput.

{costs}

Keep both compact IMUL−6 and fast ADD+LEA in Pareto. The16-byte2194 version saves1 potential byte but no reproducible cycles under the corrected layout;exact17-byteC7 regresses on Am386. Source bytes,NE/file offsets and fixup overlap checks for all3 systems are in arithmetic-sites-three-systems.json.

FE-A3 reconciles2,341,152 attempts with2,315,255 completed instructions/REPs and25,897 aborts. Generation and execution counts remain separate. Generation-time cost and amortization have not been measured accurately;no dynamic optimizer is installed.

All3 stock DIBENG constructors passed structural NE/fixup/fastload checks. Me-A1 completed the12-phase hash workload under actual VGA4bpp,with qualified DIBENG calls. Native Cirrus installation remains incomplete:the last class-installer attempt returns error2,after a separate successful driver-key/INF-registry experiment still left VGA active. These are configuration failures,not established Windows crashes. There is no retained installed SE disk and no SE runtime claim. No installation media was downloaded or historical disk regenerated.

A content/read/decode cache improved the573-object host analysis from{cache['baseline_median_seconds']:.3f}s to{cache['cached_median_seconds']:.3f}s median,{cache['observed_speedup']:.2f}×,with exact complete result equality and no removed gates. This is an instrumental improvement.

SSD free:{st['initial_SSD_free_bytes']/1e9:.3f}GB initial,{st['final_SSD_free_bytes']/1e9:.3f}GB final;project net growth{st['net_project_growth_bytes']/1e9:.3f}GB,sampled peak{st['maximum_observed_net_project_growth_bytes']/1e9:.3f}GB. Other projects affect global free space. Two private raw disks remain;older current-session states are verified zlib deltas. Protected source hashes and streamed Strict decompression hashes all match. No media is duplicated in a documentation ZIP.

Global code/data observers,indirect entries,bank callback ownership,variant exception/concurrency contracts,CPU selection and new-variant Windows stability remain open. The Spanish report and persistent queue distinguish completed,conditional and unexecuted work.

{link('Full Spanish report','REPORT-ES.md')} · {link('Reproduction','REPRODUCTION.md')} · {link('Storage','storage-summary.json')} · {link('Queue','queue.json')}
'''
 en=en.replace(costs,costs.replace('compacto','compact').replace('rápido','fast').replace('exacto','exact'))
 (O/'REPORT-EN.md').write_text(readable(en),encoding='utf-8')
 repro=f'''# Reproducción de R10d con almacenamiento limitado

Raíz:{O}. Todos los scripts usan herramientas/dependencias locales ya conservadas. No hay paso de descarga. Use Python con `-B -X utf8` para no crear cachés en referencias históricas. No ejecute un generador sobre rutas de releases,referencias o una ejecución finalizada.

## Verificación sin VM ni imágenes nuevas

En PowerShell:

```powershell
python -B -X utf8 '{O / 'source/replay_smt.py'}'
python -B -X utf8 '{O / 'source/qualify_code_cached.py'}' fe-A3
python -B -X utf8 '{O / 'source/verify_preservation.py'}'
python -B -X utf8 '{O / 'source/check_resource_policy.py'}'
```

El primer comando lee proof-inventory.json,comprueba los SHA y reproduce los resultados,conservando SAT negativos. Los otros controles escriben sólo pequeños informes propios;para una reproducción publicada independiente,copie los scripts/JSON necesarios a una carpeta nueva y cambie la raíz de salida,conservando las referencias de entrada por hash. No vuelva a ejecutar `replay_smt.py --record` sobre el inventario publicado.

Los modelos locales se implementan en source/model_review.py y las familias de cadenas en source/string_contracts.py. Su ejecución principal regenera informes de investigación:use salida independiente si quiere repetirla después de congelar este checkpoint. Z3 y las dependencias se leen de los directorios conservados del laboratorio. Los377 archivos locales y las consultas externas compartidas tienen sus alcances en los manifiestos;la igualdad de una consulta no sustituye alcance,entradas o concurrencia.

## Contenido comprimido y checkpoints actuales

source/object_store.py ofrece `read_object(case,index,kind)` y source/cached_evidence.py un lector de una pasada. objects-content.json relaciona cada objeto/bitmap con el SHA-256 de un flujo en content/objects.zlibpack. Cada lectura descomprime y verifica longitud/hash;no es necesario volver a crear todos los .bin.

Los discos privados actuales son windows/fe-A3/disk.img y windows/me-A5/disk.img. No son maestros. Todos los estados R10d finalizados poseen disk-checkpoint.json y disk-checkpoint.zlibdelta. El delta usa bloques64KiB,offset de imagen,offset/longitud del flujo y SHA por bloque. Para reconstruir **sólo un checkpoint actual de R10d** cuando sea necesario:

1. Verifique el hash y tamaño del base_path de su JSON;abra esa base sólo para lectura.
2. Compruebe espacio previsto y presupuesto;prefiera reutilizar un disco privado cerrado cuyo estado anterior esté verificado. No copie múltiples discos completos.
3. Para cada bloque,lea la base y sustituya sólo los bloques indicados por el flujo zlib validado. Escriba en un destino privado distinto de la base.
4. Compruebe SHA completo contra target_sha256 y cada bloque antes de arrancar.
5. El NVRAM y86box.cfg de cada caso están conservados. Los estados Me anteriores son importantes:Me-A5 contiene el último intento fallido,no es una demostración Cirrus funcional.

No se ejecutó una restauración durante esta sesión. No aplique este procedimiento para recrear discos históricos eliminados:la restricción del usuario continúa vigente. Las referencias Strict comprimidas se verifican en streaming,sin escribir sus imágenes descomprimidas.

## Repetición temporal y funcional

Las ROM yprotocol.json aceptados están en timing-common-caller-r2/<CPU>;sus resultados incluyen todos los ticks,UID,native-state controls y rangos. CPU:386,dx2,dx4,am5x86,am5x86_160. source/common_caller_timing.py exige carpeta nueva;no sobrescriba los resultados existentes. Para repetir,designe una salida privada nueva,conserve versiones de herramientas y deje misma frecuencia,RAM,intérprete,alineación,semillas,llamador y orden. El guard de recursos debe aprobar antes de construir la pequeña ROM. No abra ventana;use lanzamiento offscreen y prioridad baja como en el script. La ROM se carga desde su micro.img retenida;no necesita un disco Windows.

La ROM de fallos aceptada está en fault-boundary-r3/386 y/dx2;las r1/r2 permanecen como resultados negativos del instrumental. No sustituya r3 por ellas ni compare muestras de protocolos distintos como si fueran idénticas.

Los invitados gráficos se construyen desde source/build_expanded_guest.py y source/build_pixel_guest.py;la variante de comparación exacta es guest-expanded-pixels. La preparación y ejecución están en prepare_trial.py,reuse_trial.py y controls-lifetime.py. Los tags se usan una sola vez,con freshUID y snapshot previo;no basta editar run-started.json para repetir una ejecución. Configure una carpeta nueva y un tag nuevo autorizado,reutilizando sólo una copia privada exclusiva y conservando antes su delta. Máximo1 Windows VM. El guard exige profundidad real8bpp para Cirrus;no desactívelo para forzar Me.

El observador v3 está en emulator-v3;su build.json fija el SHA. Los DLL Qt compartidos están en emulator/app,con PATH/QT_PLUGIN_PATH definidos por el lanzador. source/build_observer.py construye revisiones privadas v1/v2/v3 y no debe escribir sobre el86Box maestro. Los fallos iniciales por plugins,la corrección lazyflags y los límites de observación están documentados en REPORT-ES.md. No se cambió el CPU core para obtener resultados favorables.

## ISO,CAB y regresiones

R10d no añade un constructor de ISO ni una nueva release;las ISO activas R6e no recibieron estas superoptimizaciones. source/verify_preservation.py comprueba sus SHA. La documentación y recuperación anteriores del laboratorio permanecen en recovery-20261203 y r6;no se ejecutan aquí para regenerar medios históricos. Las tres elecciones stock DIBENG se auditan en stock-NE-constructor-audit.json,con los offsets en arithmetic-sites-three-systems.json.

Una futura integración debe tener carpeta/perfil propio,contratos cerrados,una sola transformación,A/A yA/B,validación de cadenas CAB y extracción completa,instalación/arranque/estabilidad y mejora reproducible antes de promover otra ISO. No mezcle los1.580 bytes de cola,58.784 de fastload,251.072 de archivo,609 protegidos y1.214 potenciales dinámicos como si fueran un único espacio libre. No descargue medios ni reconstruya ISO por el solo hecho de repetir demostraciones SMT.

## Fallos conocidos y conservación

Me-A2/A5:class installer error2. Me-A3:OpenDevRegKey error13. Me-A4:creación de clave y sección INF correctas,modo efectivo todavía4bpp. Se preservan deltas y logs. SE carece de disco instalado;no se sustituyen sus pruebas por FE. Los timeouts del instrumental no son fallos de Windows por sí solos.

Los límites10/25/35GB y el presupuesto5GB están en source/resources.py y sus diez controles. Consulte storage-summary.json antes de una imagen o captura. No hay ZIP con discos/capturas duplicadas. Los archivos mayores y el pico muestreado están registrados;el espacio libre global también cambia por otros proyectos.
'''
 (O/'REPRODUCTION.md').write_text(readable(repro),encoding='utf-8')
 state={'UTC':utc,'profile':'Performance research checkpoint, no integration promoted','active_ISOs_modified':False,'stock_NE_systems':['98fe','98se','me'],'FE_runtime':'A3 12phases655360 exactBGR pixels0mismatch;573objects177forms25897PF/retries','Me_runtime':'A1 VGA4bpp12phase hash regression passed;Cirrus class install still error2 inA5','SE_runtime':'unavailable, no installed disk','persistent_bytes_new_certified':0,'new_Windows_integrations':0,'new_Windows_throughput_improvement_measured':False,'helper_priority':['XADD','CMPXCHG','BSWAP'],'queue':'queue.json','report_ES':'REPORT-ES.md','report_EN':'REPORT-EN.md','reproduction':'REPRODUCTION.md','storage':'storage-summary.json','only_current_private_raw_disks':st['retained_raw_private_disks']}
 (O/'CURRENT-STATE.json').write_text(json.dumps(state,indent=2),encoding='utf-8')
 (O/'README.md').write_text('# Windows9x R10d\n\n'+link('Informe completo en español','REPORT-ES.md')+' · '+link('English checkpoint','REPORT-EN.md')+' · '+link('Reproducción','REPRODUCTION.md')+'\n\nISO R6e intactas. Sin nueva integración Windows;prototipos y contratos con alcance explícito.\n\n'+link('Estado','CURRENT-STATE.json')+' · '+link('Cola','queue.json')+' · '+link('Consumo','storage-summary.json')+' · '+link('Preservación','reference-preservation.json')+'\n',encoding='utf-8')
 print('Wrote bilingual reports, reproduction, README and current state.',flush=True)
if __name__=='__main__':main()
