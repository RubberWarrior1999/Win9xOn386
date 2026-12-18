from pathlib import Path
import json
root=Path(__file__).resolve().parent;out=root/'reports/install-386-v2/boot-failure'
path=out/'last-boot-validation.json';j=json.loads(path.read_text())
j.update({'pid':18112,'tcpip_bswap_protection_error_resolved_in_test':True,'tcpip_xadd_exception06_resolved_in_test':True,'tcpip_semantic_tests':12000,'normal_boot_automatic':True,'safe_mode_gui_verified':True,'scandisk_completed':True,'current_setup_stage':'Setting up Hardware: configuring hardware and Plug and Play devices','installation_complete':False,'desktop_verified':False,'vm_left_running':True,'cpu_trace_stopped':True,'tcpip_patch_sha256':'8f63dccd0a57aed5301c6b6924cdf850cc6d1c5ddfa4322c0c6510c55e9279fe','original_disk_sha256':'8f2fd01beb21295f399e65ae48e38994f1c5affd7c24557f241caf378a8b8a27','tcpip_boot_trace':'after-tcpip-all-normal70/boot-trace.json'})
path.write_text(json.dumps(j,indent=2))
print('TCPIP diagnosis and successful normal-boot continuation recorded; installation still running.')
