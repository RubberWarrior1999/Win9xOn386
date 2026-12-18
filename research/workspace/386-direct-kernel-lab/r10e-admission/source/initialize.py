"""Initialize only the new R10e workspace, preserving R10d and protected media."""
from pathlib import Path
import json,datetime,shutil
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');D=P/'r10d-session';O=P/'r10e-admission'
source=D/'source/resources.py';s=source.read_text().replace("O=P/'r10d-session'","O=P/'r10e-admission'").replace('FREE_RESERVE=10*GB','FREE_RESERVE=25*GB').replace('10GB reserve','25GB operational reserve')
(O/'source').mkdir(parents=True,exist_ok=True);dest=O/'source/resources.py';assert not dest.exists();dest.write_text(s,encoding='utf-8')
shutil.copy2(Path(r'C:\Users\user\.codex\attachments\2f520a3a-afa8-4449-bd7b-296cd5fe6d42\Texto pegado.txt'),O/'REQUEST-ES.txt')
tasks=[
 ('five','Decidir admisión de cinco candidatos existentes','Vincular pruebas locales a código real y cerrar sólo sus obligaciones','Elegir cinco sitios/formas con frecuencias, pruebas y contratos claros'),
 ('hot','Explicar forma456980/25640','Determinar qué operación concentra el coste y dónde optimizar alrededor del protocolo de bancos','ReconstruirCFG,recetas,orígenes,consumidores y frecuencias de la forma existente'),
 ('vflatd','Cerrar propiedad/construcción del manejador','Decidir qué invariantes pueden componerse con cada transformación','ResolverVMM32 yplantilla sin modificar sus protecciones'),
 ('object19','Cerrar contratos necesarios de épocas del búfer','Decidir si puede modificarse una receta concreta sin alterar sus observadores','Seguir referencias/alias y generador para esos cinco candidatos'),
 ('arith09c3','Alcanzar y decidir las variantes de09C3','Integrar únicamente con referencias/límites comprobados y frecuencia real','Identificarfunción,entradas,llamadores y carga legítima'),
 ('arith2194','RelegarC7 y decidir uso decompacta','C7rechazada como rendimiento con evidencia actual;compacta sólo por tamaño','No repetirPIT sin contexto nuevo'),
 ('stock','Decidirconstructor porOS','DeterminaradmisiónFE y requisitosMe/SE','Auditarreferencias y alcance,conservarseparaciónestructural/dinámica'),
 ('me','Identificarrecurso exacto delerror2','Corregirdependenciareal oregistrarbloqueodemostrado','TrazarenfocadadeAPI/instalador;sin políticas alteradas'),
 ('integration','Primeraúnicavariante elegible','DecidirsuperaciónA/B trascontratoscompletos','Unatransformación,misma12fases,píxeles,PF,tiempo,apagado'),
 ('report','Responderlas10preguntasR10e','Entregardecisiones yconsumo,sinduplicarcatálogo','InformeES,manifiestos,checkpoints,pendientes')]
now=datetime.datetime.now(datetime.timezone.utc).isoformat();q={'revision':'R10e','started_UTC':now,'source_checkpoint':str(D/'CURRENT-STATE.json'),'scope':'Admission-focused, no expansion beyond195 prototypes; at most1WindowsVM','resource_policy':{'operational_reserve_bytes':25_000_000_000,'no_large_below_bytes':35_000_000_000,'max_session_growth_bytes':5_000_000_000,'new_installation_media':False,'historical_installations_regenerated':False},'tasks':[{'id':k,'decision_to_enable':decision,'new_information_needed':info,'next_test':test,'state':'queued','results':[],'closed_obligations':[],'remaining':[]} for k,decision,info,test in tasks],'checkpoints':[]}
(O/'queue.json').write_text(json.dumps(q,indent=2,ensure_ascii=False),encoding='utf-8')
print('Initialized R10e with25GB reserve;R10d remains read-only.',flush=True)
