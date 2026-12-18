"""Record that identity defaults belonged to test floppies, and ship clean ones."""
from pathlib import Path
import json,hashlib,shutil,zipfile
D=Path(__file__).resolve().parent;H=D.parent;O=H/'386-cpu-identification-audit/setup-identity'
def main(directory=D):
 directory=Path(directory);audit=json.loads((O/'identity-audit.json').read_text());boots=json.loads((O/'interactive-boot-media.json').read_text())
 assert all(not any(r['literal_prefill_matches']) and not any(f['in_Setup_directory'] for f in r['answer_files']) for r in audit['ISOs'])
 assert len(boots)==3 and all(x['name_blank'] and x['organization_blank'] and x['NameAndOrg_Display']==1 and not x['product_key_present'] for x in boots)
 shutil.copyfile(O/'identity-audit.json',directory/'setup-identity-audit.json');shutil.copyfile(O/'interactive-boot-media.json',directory/'interactive-boot-media.json')
 sources=[H/'win98fe-386-audit/prepare_vm.py',H/'win98se-386-audit/configure_se_batch.py',H/'winme-386-audit/prepare_install_test.py',H/'winme-386-audit/prepare_clean_retry.py',H/'386-cpu-identification-audit/audit_setup_identity.py',H/'386-cpu-identification-audit/prepare_interactive_setup_boots.py']
 records=[{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sources];(directory/'setup-identity-source-sha256.json').write_text(json.dumps(records,indent=2))
 # Keep historical hashes, and explicitly mark present-day workflow revisions.
 for name in ['source-evidence-sha256.json','detection-source-evidence-sha256.json','SE-source-evidence-sha256.json']:
  p=directory/name;rows=json.loads(p.read_text())
  for r in rows:
   path=Path(r['path']);path=path if path.is_absolute() else H/path
   if path.resolve() in [x.resolve() for x in sources]:
    new=hashlib.sha256(path.read_bytes()).hexdigest()
    if r['sha256']!=new:r.setdefault('historical_sha256_before_identity_workflow_change',r['sha256']);r['sha256']=new;r['current_workflow_change']='2026-10-06: blank Name/Org and visible identity page for future setup.'
  p.write_text(json.dumps(rows,indent=2),encoding='utf-8')
 en='''## User name and organization — 6 October 2026

The current FE, SE v1/v2 and Me ISOs do not contain the test literals `386 Test` or `Org="Lab"` in ASCII or UTF-16LE. They have no MSBATCH.INF in the Setup source directory. The original sample at TOOLS/SYSREC/MSBATCH.INF on FE/SE is a recovery example outside that directory. SE's built-in El Torito floppy contains no MSBATCH and its AUTOEXEC does not reference one.

The defaults came from the external VM startup floppies: their MSBATCH.INF supplied Name="386 Test", Org="Lab" and Display=0. This was a test automation choice, not part of SYSDM or the ISO patch.

Three separate replacement startup images now use Name="", Org="", Display=1 and Express=0. They contain no supplied product key or computer-name prefill. Use the matching replacement floppy with the current ISO for a new installation. Its AUTOEXEC copies the blank answer file to C:\\MSBATCH.INF before starting Setup with /NM /IS /IE. Source preparation scripts were also updated to permit user input rather than insert the test owner/organization. [Microsoft Resource Kit](https://www.bitsavers.org/pdf/microsoft/resource_kits/Windows_95_Resource_Kit_1995.pdf) documents that Name/Org supply values and Display=0 skips the User Information page.

Original mounted floppies and already installed guest identity data were not changed. An installation that has already read the old answer file can retain those earlier values. The new images were checked by reading back their FAT files; live wizard presentation has not yet been tested. No CPU patch or ISO payload was changed.

Evidence: [ISO/old-floppy audit](setup-identity-audit.json), [three new startup images and hashes](interactive-boot-media.json), [source revisions](setup-identity-source-sha256.json). The separate startup ZIP contains the three corrected images; the documentation ZIP includes no Windows binaries or product keys.
'''
 es='''## Nombre y organización del usuario — 6 de octubre de 2026

Las ISO actuales de FE, SE v1/v2 y Me no contienen los valores de prueba `386 Test` ni `Org="Lab"` en ASCII o UTF-16LE. No tienen MSBATCH.INF en el directorio fuente de Setup. La muestra original TOOLS/SYSREC/MSBATCH.INF de FE/SE es un ejemplo de recuperación fuera de ese directorio. El disquete El Torito incorporado en SE no contiene MSBATCH ni lo referencia desde AUTOEXEC.

Los valores venían de los disquetes externos de las máquinas virtuales: su MSBATCH.INF indicaba Name="386 Test", Org="Lab" y Display=0. Era una decisión de automatización de las pruebas, ajena a SYSDM y al parche de la ISO.

Hay tres imágenes de inicio sustitutas con Name="", Org="", Display=1 y Express=0. No incluyen clave de producto ni nombre de equipo predefinidos. Para una instalación nueva, usa el disquete sustituto correspondiente junto a la ISO actual. Su AUTOEXEC copia el archivo de respuestas vacío a C:\\MSBATCH.INF antes de ejecutar Setup con /NM /IS /IE. También se actualizaron los scripts de preparación para permitir la entrada del usuario en lugar de insertar el propietario y la organización de prueba. El [Resource Kit de Microsoft](https://www.bitsavers.org/pdf/microsoft/resource_kits/Windows_95_Resource_Kit_1995.pdf) documenta que Name/Org proporcionan esos valores y Display=0 omite la página User Information.

No se modificaron los disquetes originales montados ni los datos de identidad de invitados ya instalados. Una instalación que ya leyó el archivo anterior puede conservar aquellos valores. Se comprobaron las nuevas imágenes leyendo de nuevo sus archivos FAT; aún no se ha probado en vivo la presentación del formulario. No cambió ningún parche de CPU ni contenido de las ISO.

Evidencias: [auditoría de ISO/disquetes antiguos](setup-identity-audit.json), [tres imágenes nuevas y hashes](interactive-boot-media.json), [revisiones fuente](setup-identity-source-sha256.json). El ZIP de inicio independiente incluye los tres disquetes corregidos; el ZIP documental no incluye binarios Windows ni claves.
'''
 for base in ['Windows-98-386','Windows-98-SE-386','Windows-Me-386']:
  for lang,section in [('EN',en),('ES',es)]:
   p=directory/(base+'-'+lang+'.md');text=p.read_text(encoding='utf-8');marker='\n## User name and organization —' if lang=='EN' else '\n## Nombre y organización del usuario —';text=text.split(marker)[0];p.write_text(text.rstrip()+'\n\n'+section,encoding='utf-8')
 p=directory/'README.md';text=p.read_text(encoding='utf-8');marker='\n## Identidad en Setup / Setup identity';text=text.split(marker)[0];text+='\n## Identidad en Setup / Setup identity — 2026-10-06\n\nLos nombres de prueba estaban en los disquetes externos, no en las ISO. Tres imágenes de inicio nuevas dejan nombre/organización vacíos y muestran la página. / Test names came from external startup floppies, not the ISOs. Three new startup images leave identity fields blank and display the page.\n\n[interactive-boot-media.json](interactive-boot-media.json)\n';p.write_text(text,encoding='utf-8')
 archive=H/'Windows-386-interactive-startup-disks.zip'
 with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
  for r in boots:
   p=Path(r['output_boot_image']);assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'];z.write(p,arcname=p.name)
  z.writestr('README.txt','Use the matching startup floppy with the current patched ISO for a fresh installation. Name and organization are blank and editable; product key must be entered by the user. Existing installed owner values are not changed.\nUsa el disquete correspondiente con la ISO parcheada actual para una instalacion nueva. Nombre y organizacion vacios y editables; el usuario introduce la clave. No cambia el propietario de sistemas ya instalados.\n')
 with zipfile.ZipFile(archive) as z:assert z.testzip() is None
 print('Saved bilingual identity correction and three clean startup images.')
if __name__=='__main__':main()
