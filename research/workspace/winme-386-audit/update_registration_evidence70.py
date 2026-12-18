"""Record actual guest checkpoints without inferring desktop success."""
from pathlib import Path
import json
root=Path(__file__).resolve().parent;r=root/'reports/install-386-v2/boot-failure'
results=json.loads((r/'registration-repair70/registration-results.json').read_text())
latest={x['target']:x for x in results}
com={k:v for k,v in latest.items()if k.upper().endswith('.DLL')}
allcom=len(com)==6 and all(x['stage']==3 and x['result']=='0x0'for x in com.values())
xml=latest.get('JAVA:XMLDSO4',{});da=latest.get('JAVA:DAJAVA',{});done=latest.get('COMPLETE',{})
completed=done.get('stage')==9 and done.get('result')=='0x0'
p=r/'last-boot-validation.json';j=json.loads(p.read_text())
j.update(pid=int((root/'vm70/Me - 386 - boot diagnosis/pid.txt').read_text()),registration_latest=list(latest.values()),all_six_com_registrations_s_ok=allcom,java_xml_verified_in_guest=xml.get('stage')==12 and xml.get('result')=='0x0',java_directanimation_verified_in_guest=da.get('stage')==12 and da.get('result')=='0x0',registration_repair_complete=completed,windows98_paused=True,registration_shell_sha256='2431e244f57f650e94b358f34697621af056c415305d60cfc80d5bfb49a3c87e',desktop_verified=False,installation_complete=False)
stage='Reparación de componentes completada; Explorer y escritorio pendientes de comprobar.'if completed else 'Seis registros COM correctos; Java XMLDSO4 verificado; DirectAnimation ejecutándose.'if allcom and xml.get('stage')==12 else 'Reparación temporal ejecutándose; consultar REGFIX.BIN.'
j['current_setup_stage']=stage;p.write_text(json.dumps(j,indent=2))
p=r/'diagnostico-arranque-386.md';s=p.read_text();a=s.index('Estado al ');e=s.index('\n\n',a)
s=s[:a]+'Estado al 5 de octubre de 2026: Windows 98 permanece pausado. '+stage+' PID '+str(j['pid'])+'. Escritorio y reinicio normal aún sin verificar.'+s[e:]
title='## Resultado real del reparador con búsqueda de dependencias corregida'
if title not in s:
 s+='\n\n'+title+'\n\nEl primer intento registró cinco DLL con S_OK y falló al cargar MSDASQL con error 1157. MSDATL2.DLL estaba junto a MSDASQL; no faltaba físicamente. El ayudante se cambió a LoadLibraryExA con ruta absoluta, HANDLE nulo y LOAD_WITH_ALTERED_SEARCH_PATH (8), cuya exportación se verificó en el KERNEL32 instalado. Quince pruebas de flujo incluyen estos tres argumentos. Se conserva el disco anterior en disk-before-registration-search-path-fix.img y se verifican por lectura exacta los archivos modificados.\n\nReferencia: https://learn.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibraryexa\n'
s+='\n\nÚltimos checkpoints: '+json.dumps(list(latest.values()),ensure_ascii=False)+'.\n'
p.write_text(s);print(stage)
