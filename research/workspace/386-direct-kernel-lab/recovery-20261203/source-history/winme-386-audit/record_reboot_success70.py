from pathlib import Path
from datetime import datetime
import json

root = Path(__file__).resolve().parent
r = root / 'reports/install-386-v2/boot-failure'
p = r / 'last-boot-validation.json'
j = json.loads(p.read_text(encoding='utf-8'))
j.update(
    last_observation_host_time=datetime.now().isoformat(),
    installation_complete=True,
    subsequent_normal_reboot_verified=True,
    normal_desktop_observed_count=2,
    current_setup_stage='Normal desktop verified on first patched boot and again following observed desktop-to-Me-splash-to-Explorer-to-desktop transition. Guest left running; no MSOERT2 dialog observed in either patched desktop session.',
    patched_session_msoert2_error_dialog_observed=False,
    desktop_stability_watch_seconds=120,
    desktop_stability_watch_samples=128,
    desktop_stability_watch_candidate_records=2,
    desktop_stability_watch_note='Read-only scan found two KERNEL32 candidate access-violation records already present at first sample, with no MSOERT2 candidate. Candidate records alone do not prove an unhandled error.',
    restart_watch_seconds=180,
    restart_watch_samples=210,
    restart_watch_candidate_records=2,
    restart_watch_note='Two candidate RAM records (808018BF and BFF73F51); neither is MSOERT2. The memory pattern scan does not establish whether these records are genuine or unhandled exceptions. Final desktop remained visible without an error dialog.',
    cpu_configuration_rechecked='am386dx / 40000000 Hz / dynarec 0 / asus386 / mem_size 32768 / fpu 387',
    testing_limits='Normal desktop and reboot verified; application and hardware-driver compatibility has not been comprehensively tested. MSOERT2 emulator root cause remains a hypothesis.',
    vm_left_running=True,
)
p.write_text(json.dumps(j, indent=2), encoding='utf-8')
p = r / 'runtime-patch/msoert2-page-boundary-patch.json'
k = json.loads(p.read_text(encoding='utf-8'))
k['real_boot_validation'] = 'Normal desktop visually verified on first patched boot and again after observed restart transition; no MSOERT2 error dialog observed. Root cause not proven.'
p.write_text(json.dumps(k, indent=2), encoding='utf-8')
p = r / 'diagnostico-arranque-386.md'
s = p.read_text(encoding='utf-8')
a = s.index('Estado al ')
e = s.index('\n\n', a)
s = s[:a] + 'Estado al 5 de octubre de 2026: Windows Me llegó al escritorio normal y volvió a él después de un reinicio observado. Se verificaron visualmente iconos, barra de tareas y Propiedades del sistema (Me 4.90.3000, 32 MB). La configuración sigue siendo Am386DX de 40 MHz. Seis registros COM y los dos paquetes Java están reparados y verificados. No reapareció el aviso MSOERT2 en las dos sesiones con el parche. Me queda ejecutándose; Windows 98 FE, cuyo escritorio se verificó antes, está cerrado para priorizar Me. PID 16272. Compatibilidad de todas las aplicaciones y periféricos todavía sin probar.' + s[e:]
s = s.replace('Un reinicio normal adicional todavía no está verificado.', 'Después se observó la transición del escritorio a la pantalla de Me, la carga de Explorer y un segundo escritorio completo. El reinicio queda verificado; no se observó un aviso MSOERT2 en ninguna de las dos sesiones parcheadas.')
s += '\n\nLa observación inicial de 120 segundos tomó 128 muestras de RAM. Encontró dos registros candidatos de acceso inválido en KERNEL32, ambos ya presentes en la primera muestra, sin un registro candidato MSOERT2. Esto no equivale a garantizar ausencia de cualquier excepción interna. Las verificaciones concluyentes son el escritorio visible, Propiedades del sistema y el retorno al escritorio tras el reinicio.\n'
p.write_text(s, encoding='utf-8')
print('Normal desktop and observed restart verified. Me left running on Am386DX 40 MHz / 32 MB.')
