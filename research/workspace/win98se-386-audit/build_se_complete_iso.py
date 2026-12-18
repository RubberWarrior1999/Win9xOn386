"""Build complete SE media with patched original CAB members and recovery kit."""
from pathlib import Path
import sys,json,hashlib,io,struct,re
R=Path(__file__).resolve().parent;H=R.parent;O=R/'reports/se-runtime-media';F=O/'recovery-kit';F.mkdir(exist_ok=True)
sys.path.insert(0,str(H/'xp486-cpuid/tools/python'));import pycdlib
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
source=H/'Windows 98 Second Edition.iso';dest=H/'Windows 98 SE - 386 complete patch v3.iso'
assert sha(source)==json.loads((R/'iso-manifest.json').read_text())['sha256'] and not dest.exists()
verification=json.loads((O/'host-FDI-verification.json').read_text());assert verification['all_members_exact']and verification['unique_patched_members']==10
cabinet=json.loads((O/'cabinet-build.json').read_text());replacements={'/WIN98/'+c['cab']:Path(c['patched_cab'])for c in cabinet['cabinets']}
replacements['/WIN98/W98SETUP.BIN']=R/'cpu-detection/patched/W98SETUP.BIN'
helper=R/'reports/se-msxml-load-error/xml-java-repair/REGFIX.EXE'
assert sha(helper)==json.loads((helper.parent/'probe-build.json').read_text())['sha256']
packages=helper.parent/'original-java-packages'
for name in ['XMLDSO4.CAB','DAJAVA.CAB','IEJAVA.CAB']:
 p=next(p for p in packages.iterdir()if p.name.upper()==name);(F/name).write_bytes(p.read_bytes())
(F/'REGFIX.EXE').write_bytes(helper.read_bytes())
inf='''[Version]
Signature="$CHICAGO$"

[DefaultInstall]
CopyFiles=RecoveryProgram,XmlSource,SystemSources
AddReg=RecoveryRunOnce

[SourceDisksNames]
1="Windows 98 SE 386 recovery",,,""

[SourceDisksFiles]
REGFIX.EXE=1
XMLDSO4.CAB=1
DAJAVA.CAB=1
IEJAVA.CAB=1

[DestinationDirs]
RecoveryProgram=10
XmlSource=10,Java\\classes
SystemSources=11

[RecoveryProgram]
REGFIX.EXE

[XmlSource]
XMLDSO4.CAB,,,32

[SystemSources]
DAJAVA.CAB,,,32
IEJAVA.CAB,,,32

[RecoveryRunOnce]
HKLM,"Software\\Microsoft\\Windows\\CurrentVersion\\RunOnce","SE386Components",0,"%10%\\REGFIX.EXE"
'''
(F/'REPAIR.INF').write_bytes(inf.replace('\n','\r\n').encode('ascii'))
en='''Windows 98 SE: complete 80386 compatibility media, revision 3

Install from this CD's WIN98 directory with SETUP /NM /IS. The embedded
startup floppy does this automatically and displays blank, editable name
and organization fields. No product key or owner defaults are supplied.

The original installer CPU mask and SYSDM automatic CPU naming corrections
are included. Actual original CAB members are patched: SYSDM.CPL, MSXML.DLL,
MSJAVA.DLL, ODBC32.DLL, SHLWAPI.DLL, MSADO15.DLL, MSADCE.DLL, MSDATL2.DLL,
OLEDB32.DLL and SQLOLEDB.DLL. Original member tables, sizes, folder indices,
split-file markers and CAB links are retained. No loose DLL override is
required. The runtime set handles 24 CMPXCHG instances and one XADD instance.

The corrected installed test disk reached the desktop and all twelve COM
registration calls returned S_OK. End-to-end Java package recovery and a
complete fresh Setup from this revision are not yet verified. Native NTKERN
dispatch auditing is still incomplete. This is experimental 386 support.

For an interrupted SE installation at C:\\WINDOWS, FIX386 contains the tested
REGFIX.EXE registration helper and three original Java CAB sources. After
installing the patched binaries, right-click FIX386\\REPAIR.INF and choose
Install, then reboot. It copies the three CABs and schedules the helper in
RunOnce. This optional INF deployment is not yet guest-tested. The helper
records twelve DLL registrations and Java namespace checks in C:\\REGFIX.BIN.
It was designed for an empty WIN.INI [windows] run entry; do not use this
recovery kit on a customized installation with an existing run value, or
with Windows installed outside C:\\WINDOWS. Fresh Setup uses the corrected
CAB binaries directly; the recovery kit is not automatically installed.
'''
es='''Windows 98 SE: medios completos de compatibilidad con 80386, revision 3

Instalar desde WIN98 con SETUP /NM /IS. El disquete de arranque incorporado
lo inicia automaticamente y muestra nombre y organizacion vacios y editables.
No se incluye clave de producto ni datos personales predeterminados.

Incluye el cambio de mascara del instalador y la identificacion automatica
de CPU en SYSDM. Los miembros originales de los CAB contienen los parches:
SYSDM.CPL, MSXML.DLL, MSJAVA.DLL, ODBC32.DLL, SHLWAPI.DLL, MSADO15.DLL,
MSADCE.DLL, MSDATL2.DLL, OLEDB32.DLL y SQLOLEDB.DLL. Se conservan tablas,
tamanos, indices de carpetas, marcas de archivos divididos y enlaces entre
CAB. No depende de DLL sueltas. Corrige 24 instancias CMPXCHG y una XADD.

El disco de prueba corregido llego al escritorio y las doce llamadas de
registro COM devolvieron S_OK. Falta verificar la recuperacion Java completa
y una instalacion nueva completa desde esta revision. Sigue pendiente la
auditoria de seleccion de CPU en NTKERN. El soporte del 386 es experimental.

Para una instalacion interrumpida de SE en C:\\WINDOWS, FIX386 contiene el
REGFIX.EXE probado y tres CAB Java originales. Tras instalar los binarios
parcheados, usar clic derecho sobre FIX386\\REPAIR.INF, elegir Instalar y
reiniciar. Copia los CAB y programa el helper en RunOnce. Este despliegue
opcional mediante INF aun no se ha probado en el invitado. REGFIX registra
las doce DLL y comprueba los namespaces Java en C:\\REGFIX.BIN. Fue preparado
para run vacio en [windows] de WIN.INI; no usar este kit en una instalacion
personalizada que ya tenga un valor run ni fuera de C:\\WINDOWS. Setup nuevo
usa directamente los CAB corregidos; el kit no se instala automaticamente.
'''
(F/'READMEEN.TXT').write_bytes(en.replace('\n','\r\n').encode('ascii'))
(F/'READMEES.TXT').write_bytes(es.replace('\n','\r\n').encode('ascii'))
additions={'/FIX386/'+n:F/n for n in ['REGFIX.EXE','REPAIR.INF','XMLDSO4.CAB','DAJAVA.CAB','IEJAVA.CAB','READMEEN.TXT','READMEES.TXT']}
assert len(additions)==7
for p in additions.values():assert not re.search(rb'[A-Z0-9]{5}(?:-[A-Z0-9]{5}){4}',p.read_bytes())
bootpath=H/'386-cpu-identification-audit/setup-identity/Windows-98se-386-interactive-startup.img'
bootbytes=bootpath.read_bytes();assert len(bootbytes)==1474560 and b'386 Test'not in bootbytes and b'Org="Lab"'not in bootbytes
c=pycdlib.PyCdlib();c.open(str(source));entry=c.eltorito_boot_catalog.initial_entry;assert entry.boot_media_type==2 and entry.inode.linked_records==[(entry,False)]
entry.inode.data_length=len(bootbytes)
jpaths={}
for parent,_,files in c.walk(joliet_path='/'):
 for name in files:jpaths[(parent.rstrip('/')+'/'+name).upper()]=parent.rstrip('/')+'/'+name
for path,payload in replacements.items():
 c.rm_file(iso_path=path);c.add_file(str(payload),iso_path=path,joliet_path=jpaths[path])
c.add_directory(iso_path='/FIX386',joliet_path='/FIX386')
for path,payload in additions.items():c.add_file(str(payload),iso_path=path,joliet_path=path)
c.write(str(dest));c.close()
a=pycdlib.PyCdlib();a.open(str(source));z=pycdlib.PyCdlib();z.open(str(dest));zb=z.eltorito_boot_catalog.initial_entry
with dest.open('r+b')as f:f.seek(zb.load_rba*2048);f.write(bootbytes)
trees=[]
with source.open('rb')as af,dest.open('rb')as zf:
 for namespace in ['iso_path','joliet_path']:
  count=0
  for parent,dirs,files in a.walk(**{namespace:'/'}):
   for name in files:
    path=parent.rstrip('/')+'/'+name;old=a.get_record(**{namespace:path});new=z.get_record(**{namespace:path})
    af.seek(old.extent_location()*2048);zf.seek(new.extent_location()*2048)
    expected=replacements.get(path.upper());assert zf.read(new.data_length)==(expected.read_bytes()if expected else af.read(old.data_length)),path
    count+=1
  for path,payload in additions.items():
   rec=z.get_record(**{namespace:path});zf.seek(rec.extent_location()*2048);assert zf.read(rec.data_length)==payload.read_bytes()
  trees.append({'namespace':namespace,'original_files_compared':count,'patched_existing_files':len(replacements),'recovery_files_added':len(additions)})
 zf.seek(zb.load_rba*2048);assert zf.read(len(bootbytes))==bootbytes
ab=a.eltorito_boot_catalog.initial_entry
assert (ab.boot_indicator,ab.boot_media_type,ab.load_segment,ab.system_type,ab.sector_count)==(zb.boot_indicator,zb.boot_media_type,zb.load_segment,zb.system_type,zb.sector_count)
a.close();z.close();assert sha(source)==json.loads((R/'iso-manifest.json').read_text())['sha256']
report={'revision':3,'source_iso':str(source),'source_sha256':sha(source),'output_iso':str(dest),'output_sha256':sha(dest),'output_bytes':dest.stat().st_size,'source_and_previous_ISOs_preserved':True,'runtime_DLLs':9,'SYSDM_CPL_in_original_CAB_chain':True,'W98SETUP_CPU_gate_included':True,'replacement_CABs':len(cabinet['cabinets']),'original_CFFILE_tables_preserved':True,'runtime_incompatible_instances':{'CMPXCHG':24,'XADD':1},'boot_name_and_organization_blank':True,'boot_product_key_absent':True,'boot_image_sha256':sha(bootpath),'recovery_kit_included':True,'recovery_kit_automatically_installed':False,'recovery_INF_guest_verified':False,'trees':trees,'host_FDI_members_exact':True,'DOS_EXTRACT_on_386_verified':False,'new_full_Setup_installation_tested':False,'Java_end_to_end_recovery_verified':False,'NTKERN_CPU_dispatch_audit_complete':False}
(O/'iso-build-v3.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
