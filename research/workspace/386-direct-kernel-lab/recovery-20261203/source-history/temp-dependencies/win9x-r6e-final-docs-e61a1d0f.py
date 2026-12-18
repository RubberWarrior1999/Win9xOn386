from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp');O=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab\r6')
changes={
 'README-EN.md':[
 ('No full R6d fresh installation','No full R6e fresh installation'),
 ('R6d composes the complete R6 check with a further full changed-folder check.','R6e composes the complete R6 check with full verification of the subsequent ACPI, compact-import and strict-GLU changed folders.'),
 ('R6 and R6d ISO-build.json','The final R6e ISO-build.json'),
 ('R6d ISO filenames explicitly say experimental.','R6e ISO filenames explicitly say experimental.')],
 'README-ES.md':[
 ('No se afirma una instalación nueva completa R6d','No se afirma una instalación nueva completa R6e'),
 ('La comprobación R6d compone el resultado completo R6 con la extracción completa de sus carpetas modificadas.','La comprobación R6e compone el resultado completo R6 con la extracción completa de las carpetas modificadas posteriores de ACPI, importaciones compactas y GLU estricto.'),
 ('Las ISO R5/R6 se conservan; las nuevas R6d se llaman experimental.','Las ISO R5/R6 se conservan; las nuevas R6e se llaman experimental.')]
}
for name,pairs in changes.items():
 p=O/name;s=p.read_text(encoding='utf-8')
 for old,new in pairs:
  assert old in s,(name,old);s=s.replace(old,new)
 p.write_text(s,encoding='utf-8')
s=(T/'win9x-r6e-bundle.py').read_text().replace('Windows-9x-386-R6e-research-and-docs.zip','Windows-9x-386-R6e-research-and-docs-final.zip').replace("shutil.copy2(T/'win9x-r6e-bundle.py',O/'source/win9x-r6e-bundle.py')","shutil.copy2(T/'win9x-r6e-bundle-final.py',O/'source/win9x-r6e-bundle-final.py')")
(T/'win9x-r6e-bundle-final.py').write_text(s)
print('Final bilingual revision labels corrected; previous archive retained.')
