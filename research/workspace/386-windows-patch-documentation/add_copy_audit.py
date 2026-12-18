"""Persist bilingual CAB compatibility evidence after the SE copy failure."""
from pathlib import Path
import json,hashlib,shutil
D=Path(__file__).resolve().parent;H=D.parent;O=H/'386-cpu-identification-audit/iso-update';A=O/'microsoft-validation'
def main(directory=D):
 directory=Path(directory);r=json.loads((A/'copy-compatibility-audit.json').read_text());assert r['all_extracted_targets_exact']
 for src,dest in [('copy-compatibility-audit.json','copy-compatibility-audit.json'),('historical-FDI-audit.json','Microsoft-FDI-extraction-tests.json'),('legacy-guest-results.json','DOS-386-extraction-tests.json'),('legacy-guest-AUDIT.txt','DOS-386-extraction-log.txt')]:shutil.copyfile(A/src,directory/dest)
 sources=[O/n for n in ['microsoft_fdi.py','audit_microsoft_fdi.py','inspect_legacy_extract.py','prepare_legacy_cab_vm.py','fix_legacy_test_boot.py','read_legacy_cab_results.py','sample_legacy_test_cpu.py','verify_current_iso_cab_audit.py','build_layout_preserving_cabs.py']]
 (directory/'copy-audit-source-sha256.json').write_text(json.dumps([{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sources],indent=2))
 en='''## Copy compatibility audit — 6 October 2026

After SE Setup stopped at 79% with a missing SYSDM.CPL, both current FE/Me ISOs were audited. Their SYSDM members are complete files in one CAB. The existing CFFILE entry is redirected to the replacement stream; no extra file entry is appended and the member is not renamed. This differs from SE's split-file v1 packaging.

Microsoft's host Cabinet.dll FDICopy passed **12 extraction runs**: original/patched × single file/full target folder for FE SYSDM, Me SYSDM and Me VMM32. The patched folder runs compared **573 file instances**, including **570 unchanged members**. All requested files matched the expected hashes exactly. A host expand.exe test returned 0x80070032 for both originals and patched CABs; it was not treated as a patch failure. [Microsoft FDI API](https://learn.microsoft.com/en-us/windows/win32/api/fdi/nf-fdi-fdicopy).

An isolated 86Box 7.0 DOS guest with AMD 80386DX 40 MHz then ran the original FE EXTRACT.EXE 1.00.603.0 (08/14/97) and Me EXTRACT.EXE 1.00.0610.0 (03/31/99). **All six original/patched extraction cases completed without an error marker**, and the full extracted hashes matched. This includes both automatic-family SYSDM files and Me's AC-patched media VMM32. Both ISO9660 and Joliet CAB payloads in the actual current ISOs were independently compared with the tested CABs; all six namespace checks passed. Whole ISO hashes are unchanged.

The audit did not reproduce the missing-SYSDM failure in FE or Me. Their current SYSDM binary patches remain suitable on the tested paths: FE changes two JE instructions/four bytes; Me changes one JE/two bytes. They use the existing GetWinFlags family result to select 80386 or 80486, and do not insert a fixed Identifier. The existing CPU-name tests remain 16 per system, including baseline and CPUID branch checks. No new CPU instructions were introduced by this audit.

This is direct legacy extraction validation, **not a fresh complete Setup installation**. Host FDI also extracts SE's failed v1 CAB members successfully, so extraction alone cannot prove that every Setup copy path will succeed or establish the precise SE failure cause. A full installation of each ISO remains the final confirmation.

No production ISO or installed FE/Me/SE disk was changed during this audit. An exploratory recompression generated an unused FE CAB candidate; a safety check rejected the simplistic Me variant because its target folder continues into the next CAB. That candidate was not integrated. The isolated test needed two boot attempts: its initial HDD boot dispatch was corrected before the successful DOS run. The diagnostic process was stopped after its DONE marker; existing Windows guests were left running.

Evidence: [audit summary](copy-compatibility-audit.json), [12 host FDI runs](Microsoft-FDI-extraction-tests.json), [six DOS/386 cases](DOS-386-extraction-tests.json), [DOS log](DOS-386-extraction-log.txt), and [source hashes](copy-audit-source-sha256.json).
'''
 es='''## Auditoría de compatibilidad de copia — 6 de octubre de 2026

Tras detenerse Setup de SE al 79% por faltar SYSDM.CPL, se auditaron las ISO actuales de FE y Me. Sus miembros SYSDM son archivos completos dentro de un CAB. Se redirige la entrada CFFILE existente al flujo sustituto; no se añade otra entrada ni se cambia el nombre del miembro. Esto difiere del empaquetado v1 de SE con un archivo dividido.

FDICopy de Cabinet.dll de Microsoft en el anfitrión superó **12 ejecuciones de extracción**: original/parcheado × archivo individual/carpeta completa para SYSDM de FE, SYSDM de Me y VMM32 de Me. Las carpetas parcheadas verificaron **573 instancias de archivos**, incluidos **570 miembros sin cambios**. Todos los archivos solicitados coincidieron exactamente con los hashes esperados. expand.exe del anfitrión devolvió 0x80070032 tanto con los originales como con los CAB parcheados; no se interpretó como un fallo del parche. [API FDI de Microsoft](https://learn.microsoft.com/en-us/windows/win32/api/fdi/nf-fdi-fdicopy).

Después se ejecutaron los EXTRACT.EXE originales de FE 1.00.603.0 (08/14/97) y de Me 1.00.0610.0 (03/31/99) en un invitado DOS aislado de 86Box 7.0 con AMD 80386DX de 40 MHz. **Terminaron los seis casos de extracción original/parcheada sin marcador de error**, y coincidieron los hashes completos. Incluyen ambos SYSDM de identificación automática y el VMM32 de medios de Me con comprobación AC. Se compararon por separado los CAB de ISO9660 y Joliet de las ISO actuales con los CAB probados: superadas las seis comprobaciones de espacio de nombres. No cambiaron los hashes de las ISO completas.

La auditoría no reprodujo el fallo de SYSDM ausente en FE ni en Me. Sus parches binarios actuales siguen siendo válidos en las rutas comprobadas: FE cambia dos JE/cuatro bytes; Me cambia un JE/dos bytes. Reutilizan la familia devuelta por GetWinFlags para seleccionar 80386 u 80486 y no insertan un Identifier fijo. Se conservan las 16 pruebas de nombre por sistema, incluidos casos originales y comprobaciones de saltos con CPUID. Esta auditoría no introdujo nuevas instrucciones de CPU.

Esto valida directamente la extracción antigua, **no una instalación nueva completa de Setup**. FDI del anfitrión también extrae los miembros CAB v1 de SE que fallaron en Setup: la extracción por sí sola no demuestra que todas las rutas de copia de Setup funcionen ni identifica la causa exacta de SE. La confirmación final sigue siendo una instalación completa de cada ISO.

No se modificó ninguna ISO de uso ni ningún disco instalado de FE/Me/SE durante esta auditoría. Una recompresión exploratoria generó un candidato CAB de FE sin utilizar; una comprobación de seguridad rechazó la variante simple de Me porque su carpeta continúa en el CAB siguiente. No se integró el candidato. La prueba aislada necesitó dos intentos de arranque: se corrigió el despacho inicial de arranque del disco antes de la ejecución DOS correcta. Se detuvo el proceso de diagnóstico después del marcador DONE; los invitados Windows existentes siguieron ejecutándose.

Evidencias: [resumen](copy-compatibility-audit.json), [12 ejecuciones FDI del anfitrión](Microsoft-FDI-extraction-tests.json), [seis casos DOS/386](DOS-386-extraction-tests.json), [registro DOS](DOS-386-extraction-log.txt) y [hashes fuente](copy-audit-source-sha256.json).
'''
 for base in ('Windows-98-386','Windows-Me-386'):
  for lang,section in [('EN',en),('ES',es)]:
   p=directory/(base+'-'+lang+'.md');text=p.read_text(encoding='utf-8');marker='\n## Copy compatibility audit —' if lang=='EN' else '\n## Auditoría de compatibilidad de copia —';text=text.split(marker)[0];p.write_text(text.rstrip()+'\n\n'+section,encoding='utf-8')
 p=directory/'README.md';text=p.read_text(encoding='utf-8');marker='\n## Auditoría de copia / Copy audit';text=text.split(marker)[0];text+='\n## Auditoría de copia / Copy audit — 2026-10-06\n\nFE/Me: 12 pruebas FDI y seis extracciones con EXTRACT.EXE original en un 386, todas correctas. 570 miembros sin cambios comparados; ISO actuales conservadas. Falta la instalación completa nueva. / FE/Me: 12 host FDI runs and six original EXTRACT.EXE cases on a 386 passed. 570 unchanged members compared; current ISOs retained. New full installations remain unverified.\n\n[copy-compatibility-audit.json](copy-compatibility-audit.json)\n';p.write_text(text,encoding='utf-8')
 print('Bilingual FE/Me copy compatibility audit saved.')
if __name__=='__main__':main()
