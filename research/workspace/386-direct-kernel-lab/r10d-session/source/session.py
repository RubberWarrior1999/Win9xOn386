"""Persistent dependency queue and immutable checkpoints for the authorized R10d session."""
from pathlib import Path
import json,datetime,os,shutil,argparse
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r10d-session'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write(p,x):
 p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(x,indent=2,ensure_ascii=False),encoding='utf-8');os.replace(tmp,p)
def initialize():
 if (O/'queue.json').exists():return
 tasks=[
 ('verifier',1,[], 'Auditar factibilidad y modelos compartidos', 'Las equivalencias locales requieren precondiciones SAT y modelos de flags/segmentos correctos.', ['factibilidad','dominio','indefinidos','memoria','modos'], ['auditar157 consultas','contraejemplos vacuos y flags','reproducir resultados']),
 ('timing',1,[], 'Adaptar protocolo temporal v64', 'Separar capturas del bucle y controlar A/A y ABBA evita sesgos del instrumental.', ['PIT','preparación','captura separada','por CPU'], ['leer v64','A/A','ABBA/BAAB','cinco CPU']),
 ('full_faults',1,[], 'Capturar cada #PF y primera reanudación', 'Los 25810 fallos se pueden reconciliar con contextos completos y manejadores.', ['pre-op','notificación','primera vuelta','PTE','DF','objeto'], ['captura completa o límites explícitos','errores4,5,6,7','trazas manejador']),
 ('graphics',1,[], 'Ampliar cargas gráficas reproducibles', 'Nuevos ROP, tamaños, texto y fronteras alcanzarán formas adicionales.', ['hashes','paletas','recorte','signatura','A/A'], ['49 parejas antiguas','nuevas fases','datos deterministas','dos referencias']),
 ('fe_reference',2,['graphics','full_faults'], 'Ejecutar FE ampliado A/A', 'Referencias independientes permiten distinguir instrumental y comportamiento gráfico.', ['misma configuración','UID único','salidas','contextos'], ['arranque','doce fases o cobertura equivalente','comparación A/A']),
 ('buffer',2,['full_faults'], 'Cerrar épocas y consumidores del objeto19', 'Las limpiezas separan código ejecutado y píxeles, con caminos todavía desconocidos.', ['asignación','alias','lecturas','limpiezas','concurrencia'], ['referencias NE','dominio de cada limpieza','observadores adicionales']),
 ('vflatd',2,['full_faults'], 'Identificar VFLATD y contratos de bancos', 'La selección de bancos explica parte de los PF, sin implicar COW.', ['RAM/VRAM','apertura','fronteras','manejador'], ['resolver callbacks','anchuras y orden','PTE antes/después']),
 ('matrix157',2,['verifier'], 'Matriz de aceptación de157 prototipos', 'Obligaciones compartidas pueden cerrar candidatos completos.', ['DF','vivos','flags','memoria','referencias','recuperación','observadores','coste'], ['fila por bloque','CFG/SCC/dominancia','certificados con alcance']),
 ('reverse',3,['verifier'], 'Revisar40 sitios DF1', 'Algunos contextos pueden admitir ajuste de punteros; no todos contienen ADD de cierre.', ['EDI/ESI/EAX','DF','flags','reinicio'], ['inspección individual','SAT excepcional conservado','relación de estados']),
 ('strings',2,['verifier','timing'], 'Certificar familias de instrucciones de cadena', 'Las relaciones nativas son demostrables en USE16/USE32 bajo dominios explícitos.', ['MOVS/LODS/STOS/CMPS/SCAS','REP/REPE/REPNE','DF','segmentos'], ['SMT','ROM funcional','mediciones completas']),
 ('ne_le_pe',3,['verifier'], 'Superoptimización USE16/USE32', 'El modo y los fixups impiden transferir certificados PE directamente.', ['NE','LE','PE','SSA parcial','flags vivos','prefijos'], ['muestras alcanzables','sintetizar alternativas','veto por observadores']),
 ('generator_profile',2,['full_faults','graphics'], 'Perfilar generación y ejecución separadamente', 'El ahorro debe superar la preparación y compactación.', ['generación','ejecución','reuso','tiempo','frecuencia'], ['rangos por forma','instrucciones completadas','break-even']),
 ('pareto',3,['timing','matrix157','generator_profile'], 'Prioridad dinámica y Pareto por CPU', 'Frecuencias verificadas y contratos deben guiar los costes.', ['coste total','tamaño','CPU','contrato'], ['fronteras por contexto','sin extrapolar ROM a Windows']),
 ('stock_dib',2,[], 'Validar constructor que selecciona DIBENG original', 'La expansión vetada no cambia los payloads originales.', ['payloads','NE','entradas','fixups','límites','cargador'], ['tres sistemas','FE funcional','Me funcional si arranca','SE sin disco no simulado']),
 ('me_boot',2,[], 'Diagnosticar y probar Me en copia privada', 'Existe un checkpoint Me que permite un control independiente.', ['arranque','driver','carga','gráficos','recuperación','apagado'], ['stock DIB privado','VGA/Cirrus si necesario','capturas diferenciadas']),
 ('se_checkpoint',3,[], 'Revisar recursos disponibles de SE', 'No se presume que exista el disco instalado que faltaba.', ['proveniencia','disponibilidad','sin descargas'], ['inventario de retenidos','estructural si no hay checkpoint']),
 ('space',3,['buffer','stock_dib'], 'Libros de espacio separados', 'El búfer mutable no puede almacenar auxiliares persistentes.', ['609 protegidos','colas','dinámicos','archivos'], ['potencial/certificado/asignado/reutilizado','sin agrupar módulos']),
 ('tool_cost',3,['verifier'], 'Perfilar y optimizar instrumental', 'Hay costes de SMT/decodificación/relectura evitables sin quitar obligaciones.', ['mismo resultado','cache por contenido','no estados viejos'], ['perfil controlado','antes/después','manifiestos']),
 ('integration',4,['matrix157','buffer','vflatd','fe_reference','timing'], 'Primera integración experimental única', 'Un candidato sólo puede aplicarse con los contratos correspondientes cerrados.', ['funcional','flags','memoria','excepciones','referencias','CPU'], ['una transformación','A/A','A/B','hashes','sin ISO']),
 ('stability',5,['integration'], 'Estabilidad y persistencia', 'Una variante nueva necesita evidencia propia.', ['actividad gráfica','almacenamiento','reinicio','concurrencia'], ['sesión prolongada','apagado limpio','datos persistentes']),
 ('report',6,[], 'Cerrar informe cuantitativo y reproducción', 'Se distinguen pruebas ejecutadas, preparadas, cierres y límites.', ['manifiestos','preservación','cantidades comparables'], ['ES completo','certificados','reproducción','cola final'])]
 rows=[]
 for key,priority,deps,title,hyp,contracts,tests in tasks:
  rows.append({'id':key,'priority':priority,'dependencies':deps,'title':title,'state':'queued','initial_state':'R10c conservado; trabajo R10d no ejecutado aún.','hypothesis':hyp,'pending_contracts':contracts,'necessary_tests':tests,'results':[],'counterexamples':[],'closed_obligations':[],'remaining_blocks':[],'updates':[]})
 write(O/'queue.json',{'started_UTC':now(),'authorized_scope':'User R10d 25-section prolonged session; no visible UI, no media downloads, protected references immutable.','resource_policy':{'max_Windows_VMs':1,'max_small_ROM_VMs':2,'no_other_project_mutations':True},'tasks':rows,'checkpoints':[]})
 attachment=Path(r'C:\Users\user\.codex\attachments\a35aea75-5d15-40d3-9ea0-6150b72d1f32\Texto pegado.txt');shutil.copy2(attachment,O/'REQUEST-ES.txt')
 write(O/'session-start.json',{'UTC':now(),'free_bytes':shutil.disk_usage(P).free,'root':str(O),'request_copy':'REQUEST-ES.txt','only_new_private_outputs':True})
def update(key,state=None,result=None,closed=None,blocked=None,counterexample=None):
 initialize();q=json.loads((O/'queue.json').read_text());t=next(x for x in q['tasks'] if x['id']==key)
 if state:t['state']=state
 for val,field in [(result,'results'),(closed,'closed_obligations'),(blocked,'remaining_blocks'),(counterexample,'counterexamples')]:
  if val:t[field].append(val)
 t['updates'].append({'UTC':now(),'state':t['state']});write(O/'queue.json',q)
def checkpoint(label):
 initialize();q=json.loads((O/'queue.json').read_text());n=len(q['checkpoints'])+1;p=O/'checkpoints'/f'{n:03}.json';q['checkpoints'].append({'UTC':now(),'label':label,'snapshot':str(p)});write(p,q);write(O/'queue.json',q)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('action',choices=['init','update','checkpoint','show']);p.add_argument('key',nargs='?');p.add_argument('--state');p.add_argument('--result');p.add_argument('--closed');p.add_argument('--blocked');p.add_argument('--counterexample');a=p.parse_args();initialize()
 if a.action=='update':update(a.key,a.state,a.result,a.closed,a.blocked,a.counterexample)
 elif a.action=='checkpoint':checkpoint(a.key or 'periodic')
 print(json.dumps({t['id']:t['state'] for t in json.loads((O/'queue.json').read_text())['tasks']},ensure_ascii=False),flush=True)
