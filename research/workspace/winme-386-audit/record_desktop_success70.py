from pathlib import Path
import json
from datetime import datetime

root = Path(__file__).resolve().parent
r = root / 'reports/install-386-v2/boot-failure'
p = r / 'last-boot-validation.json'
j = json.loads(p.read_text())
j.update(
    pid=16272,
    last_observation_host_time=datetime.now().isoformat(),
    current_setup_stage='Normal Windows Me desktop visually verified: icons, taskbar, Start button and System Properties (Windows Me 4.90.3000, 32 MB). Stability and subsequent normal reboot validation pending.',
    desktop_verified=True,
    installation_complete=False,
    subsequent_normal_reboot_verified=False,
    windows98_vm_closed=True,
    windows98_vm_paused=False,
    windows98_paused=False,
    windows98_state_note='Windows 98 FE desktop visually verified earlier; guest now closed to prioritize Me.',
    windows98_desktop_verified=True,
    msxml_real_fault_retest_complete=True,
    msxml_real_fault_retest_pending_reason=None,
    pending_component_registration_checks=[],
    normal_boot_msoert2_reproduced=True,
    msoert2_patch_applied=True,
    msoert2_patch_sha256='56f82e0b988d227887ceb45642e882cd758c1a89bb00772e0eb73c2f2ef0f979',
    msoert2_semantic_and_rebase_tests=8624,
    msoert2_patched_first_desktop_verified=True,
    msoert2_emulator_root_cause_confirmed=False,
    registration_shell_repair_installed=False,
    registration_helper_retained_on_disk=True,
    startup_shell='Explorer.exe',
    startup_win_ini_run='',
    patch_integrity_after_desktop_verified=True,
)
j['explorer_fault']['context'] = 'Historical pre-patch DLL_PROCESS_DETACH fault; reproduced in Explorer and Rundll32. Semantics-preserving relocation now installed; first patched boot reached desktop.'
p.write_text(json.dumps(j, indent=2), encoding='utf-8')

p = r / 'runtime-patch/msoert2-page-boundary-patch.json'
k = json.loads(p.read_text())
k['real_boot_validation'] = 'First patched normal boot reached Windows Me desktop and System Properties; subsequent normal reboot pending.'
p.write_text(json.dumps(k, indent=2), encoding='utf-8')

p = r / 'diagnostico-arranque-386.md'
lines = []
for line in p.read_bytes().splitlines(keepends=True):
    try:
        lines.append(line.decode('utf-8'))
    except UnicodeDecodeError:
        lines.append(line.decode('cp1252'))
s = ''.join(lines).replace('\r\n', '\n')
a = s.index('Estado al ')
e = s.index('\n\n', a)
s = s[:a] + 'Estado al 5 de octubre de 2026: Windows Me llegó al escritorio normal en el Am386DX de 40 MHz con 32 MB. Se verificaron visualmente los iconos, la barra de tareas y Propiedades del sistema (Me 4.90.3000, 32 MB). Seis registros COM y los dos paquetes Java están reparados y verificados. El fallo de MSOERT2 se reprodujo en Explorer y Rundll32 antes de aplicar la reubicación descrita al final; el primer arranque con ella llegó al escritorio. Estabilidad y segundo arranque normal aún pendientes. Windows 98 FE también llegó al escritorio; su máquina está cerrada para priorizar Me. PID 16272.' + s[e:]
title = '## MSOERT2 y primer escritorio normal verificado'
if title not in s:
    s += '\n\n' + title + '\n\nEl fallo C0000005 en MSOERT2.DLL, RVA 4FFC, se reprodujo en Explorer y después en Rundll32 durante la primera sesión normal. La instrucción MOV de cinco bytes cruza un límite de página; el registro de excepción informa FFFFFFFF aunque el operando apunta a datos del propio módulo. Esto motivó una hipótesis de fallo al obtener los bytes de la instrucción; la causa interna del emulador todavía no se ha demostrado.\n\nSe trasladó el bloque de 26 bytes de RVA 4FEF a relleno ejecutable en E0A0, conservando ambas lecturas, comparaciones y destinos de salto. Se movieron las dos reubicaciones correspondientes y se conservan tamaño, imports y exports. Pasaron 8.624 comparaciones de registros, banderas y destinos de salto, incluyendo carga en una base distinta. Hay copia completa previa disk-before-msoert2-page-boundary.img y lectura posterior verificada. SHA-256: 56f82e0b988d227887ceb45642e882cd758c1a89bb00772e0eb73c2f2ef0f979.\n\nEl primer arranque con el parche llegó al escritorio y mostró Propiedades del sistema. El control de integridad confirmó los doce archivos comprobados. El arranque usa shell=Explorer.exe y WIN.INI run vacío; REGFIX.EXE se conserva en disco pero no se ejecuta automáticamente. Un reinicio normal adicional todavía no está verificado.\n'
p.write_text(s, encoding='utf-8')
print('First normal desktop verified; subsequent normal reboot pending.')
