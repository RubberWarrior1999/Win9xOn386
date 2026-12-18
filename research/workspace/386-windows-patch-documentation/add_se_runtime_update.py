"""Publish SE runtime evidence separately from earlier CPU/installer counts."""
from pathlib import Path
import json,hashlib,shutil
D=Path(__file__).resolve().parent;R=D.parent/'win98se-386-audit';O=R/'reports/se-msxml-load-error'
def main(directory=D):
 if not(O/'status.json').exists():return
 body=(O/'README.md').read_text(encoding='utf-8');split=body.index('# Windows 98 SE: reparación')
 reports={'EN':body[:split].strip(),'ES':body[split:].strip()}
 for lang in ['EN','ES']:
  p=directory/f'Windows-98-SE-386-{lang}.md';text=p.read_text(encoding='utf-8');marker='<!-- SE_RUNTIME_UPDATE -->'
  if marker in text:text=text[:text.index(marker)].rstrip()
  text+='\n\n'+marker+'\n\n'+reports[lang]+'\n'
  (p).write_text(text,encoding='utf-8')
 evidence={'status.json':'SE-runtime-status.json','runtime-patch/msxml-atomics-patch.json':'SE-MSXML-patch.json','runtime-patch/msjava-patch.json':'SE-MSJAVA-patch.json','runtime-patch/msjava-source-and-flow.json':'SE-MSJAVA-source-flow.json','registration-probe/patched-first-results.json':'SE-MSXML-guest-S_OK.json','xml-java-repair/probe-build.json':'SE-registration-helper-build.json','xml-java-repair/original-guest-results.json':'SE-original-registration-results.json','java-setup-tasks.json':'SE-Java-distribution-commands.json','iejava/package-inspection.json':'SE-IEJAVA-package-inspection.json'}
 for original,public in evidence.items():shutil.copyfile(O/original,directory/public)
 for original,public in {'xml-java-repair/package-restore.json':'SE-Java-package-restore.json','xml-java-repair/guest-before-package-restore.json':'SE-registration-before-package-restore.json'}.items():
  if (O/original).exists():shutil.copyfile(O/original,directory/public)
 complete=R/'reports/se-runtime-complete-audit'
 for original,public in {'runtime-patch-manifest.json':'SE-data-runtime-patches.json','original-data-patches-applied.json':'SE-data-runtime-applied.json','native-source-audit.json':'SE-native-source-audit.json'}.items():shutil.copyfile(complete/original,directory/public)
 scripts=['inspect_se_iejava_package.py','inspect_se_java_runtime.py','check_se_msjava_patch.py','patch_se_msjava_exchange.py','patch_se_msxml_atomics.py','build_se_xml_java_repair.py','install_se_msxml_registration.py','apply_se_installed_msxml.py','apply_se_installed_msjava.py','read_se_original_repair.py','read_se_java_tasks.py','update_se_xml_java_report.py']
 scripts+=['audit_se_runtime_set.py','audit_se_native_sources.py','build_se_data_runtime_patches.py','apply_se_data_runtime_patches.py','apply_se_complete_runtime.py']
 scripts+=['inspect_se_java_package_files.py','restore_se_java_packages.py']
 scripts+=['inventory_se_media_runtime.py','build_se_runtime_cabinets.py','verify_se_runtime_cabinets.py','build_se_complete_iso.py','prepare_se_media_extract_test.py','read_se_media_extract_test.py']
 scripts+=['count_se_complete_patch_sites.py','finalize_se_complete_iso.py']
 media=R/'reports/se-runtime-media'
 for original,public in {'iso-build-v3.json':'SE-complete-ISO-v3.json','cabinet-build.json':'SE-complete-CAB-build.json','host-FDI-verification.json':'SE-complete-host-FDI.json','DOS-extraction-results.json':'SE-complete-DOS-extraction.json'}.items():
  if (media/original).exists():shutil.copyfile(media/original,directory/public)
 for original,public in {'instruction-counts.json':'SE-complete-instruction-counts.json','recovery-INF-finalization.json':'SE-recovery-INF-finalization.json'}.items():
  if (media/original).exists():shutil.copyfile(media/original,directory/public)
 source=[{'path':str(R/name),'sha256':hashlib.sha256((R/name).read_bytes()).hexdigest()}for name in scripts]
 source.append({'path':str(R.parent/'winme-386-audit/patch_msjava_exchange70.py'),'sha256':hashlib.sha256((R.parent/'winme-386-audit/patch_msjava_exchange70.py').read_bytes()).hexdigest()})
 source.append({'path':str(R.parent/'winme-386-audit/build_registration_probe70.py'),'sha256':hashlib.sha256((R.parent/'winme-386-audit/build_registration_probe70.py').read_bytes()).hexdigest()})
 (directory/'SE-runtime-source-sha256.json').write_text(json.dumps(source,indent=2))
 p=directory/'README.md';text=p.read_text(encoding='utf-8');marker='<!-- SE_RUNTIME_INDEX -->'
 if marker in text:text=text[:text.index(marker)].rstrip()
 text+='\n\n'+marker+'\n\n## SE: reparación de componentes / Component repair\n\nSe aplicaron nueve DLL al disco original: 25 instancias incompatibles (24 CMPXCHG y un XADD). Pasaron 1.304 pruebas ABI de MSXML, 8.256 de MSJAVA, 22.528 de otras siete DLL y 46 casos del programa de registro. Hay un registro real de MSXML S_OK en una copia de diagnóstico; la recuperación conjunta y la finalización de Setup original siguen pendientes. Falta terminar la auditoría nativa e integrar estas correcciones en la ISO. / Nine DLLs were applied to the original disk: 25 incompatible instances (24 CMPXCHG and one XADD). Passed 1,304 MSXML ABI cases, 8,256 MSJAVA cases, 22,528 cases for seven other DLLs and 46 registration-helper flow cases. A diagnostic clone has a real MSXML S_OK log; combined recovery and original Setup completion remain pending. Native auditing and ISO integration are unfinished.\n\n[Estado / Status](SE-runtime-status.json), [Additional DLL patches](SE-data-runtime-patches.json), [Verified application](SE-data-runtime-applied.json), [MSXML guest S_OK](SE-MSXML-guest-S_OK.json), [Registration helper](SE-registration-helper-build.json).\n'
 if (media/'iso-build-v3.json').exists():
  text=text.replace('Falta terminar la auditoría nativa e integrar estas correcciones en la ISO.','La ISO completa v3 ya contiene las correcciones; sigue pendiente terminar la auditoría nativa y probar Setup nuevo completo.')
  text=text.replace('Native auditing and ISO integration are unfinished.','The complete v3 ISO now contains the corrections; native auditing and a fresh full Setup remain unfinished.')
  text+='\n[ISO completa SE v3 / Complete SE v3 ISO](SE-complete-ISO-v3.json), [CAB extraction through Microsoft FDI](SE-complete-host-FDI.json).\n'
 p.write_text(text,encoding='utf-8')
 print('Added bilingual SE runtime chapter and non-personal evidence; excluded DLLs, disk images and private logs.')
if __name__=='__main__':main()
