from pathlib import Path
import sys,json,hashlib,struct,io,re
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pycdlib
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
assert json.loads((O/'guard-tests.json').read_text())['guard_tests']==3136
assert json.loads((O/'NE-guard-tests.json').read_text())['NE16_guard_tests']==268
checks=json.loads((O/'CAB-verification.json').read_text());assert {r['system']for r in checks}=={'98fe','98se','me'}and all(r['all_FDI_members_exact']for r in checks)
ne=json.loads((O/'NE-build.json').read_text());reports=[]
for system,label,sub,basename in [('98fe','Windows 98 FE','WIN98','Windows 98 FE - 386 automatic CPU detection.iso'),('98se','Windows 98 SE','WIN98','Windows 98 SE - 386 complete patch v3.iso'),('me','Windows Me','WIN9X','Windows Me - 386 automatic CPU detection.iso')]:
 source=O/'baseline'/basename;dest=R/(label+' - CPU family fallback v1.iso');assert not dest.exists()
 build=json.loads((O/'cabs'/system/'build.json').read_text());replacements={'/'+sub+'/'+c['cab']:Path(c['output'])for c in build['builds']}
 setup='W9XSETUP.BIN'if system=='me'else'W98SETUP.BIN';replacements['/'+sub+'/'+setup]=O/system/setup
 english='''CPU-family selection for Windows 98 FE / SE / Me (experimental)

CPUID is called only after a successful EFLAGS.ID availability test.
If CPUID or basic leaf 1 is unavailable, compatibility routines are used.
CPUID base family >=5 uses the original code path. Base family <=4 uses the
previous compatibility path. Extended family can only increase base family
15, which is already above this threshold. An i486 with CPUID still selects
the compatibility path, as requested. Original processor naming detection is
retained; no CPU name, owner, organization or key is hardcoded.

Selection is inside the loaded binaries, not just in the installation menu.
It is evaluated at the patched entries, so switching the emulated CPU does
not require reinstalling Windows. Native means original instruction behavior;
the selector itself adds overhead. Registers, EFLAGS and caller stack are
preserved before entering either path. The old-CPU fallback implementations
remain unchanged. Installers retain the original 286 rejection before any
386-only instruction. No 286 compatibility is provided.

Me includes gated versions of all fourteen historical runtime repair stages,
plus automatic CPU naming and real AC detection. The media VMM and NTKERN
are based on matching distribution components; no unrelated installed drivers
are embedded. SE retains its optional FIX386 Java recovery kit. Java source
CABs are unchanged. The real AC detection remains a common detection fix.

Validation: 3,136 actual 32-bit dispatch executions and 268 actual 16-bit
dispatch executions in Unicorn, with explicit old-CPU ID-bit/CPUID models,
two load addresses, and register/flag/stack checks. Rebuilt folder chains are
extracted and compared through Microsoft FDI. These are not full hardware or
86Box boot tests. A complete fresh installation and native-vs-fallback guest
boot remain pending for these revisions. Preserve working older images.

Arranque: usar SETUP /NM /IS. Familia >=5 usa las instrucciones originales;
familia <=4 o CPUID no disponible usa el fallback anterior. La seleccion se
ejecuta dentro de los binarios; cambiar la CPU no exige reinstalar. Se
conservan registros y banderas y se mantiene la deteccion real del nombre.
No hay nombres de usuario, organizacion ni claves predeterminadas. Los CAB
de Java y el kit de recuperacion de SE siguen disponibles. Estas revisiones
son experimentales: faltan arranques y una instalacion completa en 86Box.
'''
 raw=english.replace('\n','\r\n').encode('ascii');note=O/(system+'-CPUID386.TXT');note.write_bytes(raw)
 c=pycdlib.PyCdlib();c.open(str(source));jpaths={}
 for parent,_,files in c.walk(joliet_path='/'):
  for name in files:jpaths[(parent.rstrip('/')+'/'+name).upper()]=parent.rstrip('/')+'/'+name
 boot=c.eltorito_boot_catalog.initial_entry if c.eltorito_boot_catalog else None
 bootpath=R/'386-cpu-identification-audit/setup-identity'/('Windows-'+system+'-386-interactive-startup.img')
 bootbytes=bootpath.read_bytes();assert len(bootbytes)==1474560
 assert b'386 Test'not in bootbytes and b'Org="Lab"'not in bootbytes and not re.search(rb'[A-Z0-9]{5}(?:-[A-Z0-9]{5}){4}',bootbytes)
 if boot:
  assert boot.boot_media_type==2;boot.inode.data_length=1474560
 for path,payload in replacements.items():
  c.rm_file(iso_path=path);c.add_file(str(payload),iso_path=path,joliet_path=jpaths[path])
 c.add_file(str(note),iso_path='/CPUID386.TXT',joliet_path='/CPUID386.TXT')
 if not boot:
  c.add_file(str(bootpath),iso_path='/BOOT386.IMG',joliet_path='/BOOT386.IMG');c.add_eltorito('/BOOT386.IMG',bootcatfile='/BOOT.CAT',media_name='floppy',boot_load_size=2880)
 c.write(str(dest));c.close()
 z=pycdlib.PyCdlib();z.open(str(dest));zb=z.eltorito_boot_catalog.initial_entry
 with dest.open('r+b')as f:f.seek(zb.load_rba*2048);f.write(bootbytes)
 a=pycdlib.PyCdlib();a.open(str(source));tree_checks=[]
 with source.open('rb')as af,dest.open('rb')as zf:
  for ns in ['iso_path','joliet_path']:
   count=0
   for parent,_,names in a.walk(**{ns:'/'}):
    for name in names:
     p=parent.rstrip('/')+'/'+name;ar=a.get_record(**{ns:p});zr=z.get_record(**{ns:p});af.seek(ar.extent_location()*2048);zf.seek(zr.extent_location()*2048)
     expected=replacements.get(p.upper());assert zf.read(zr.data_length)==(expected.read_bytes()if expected else af.read(ar.data_length)),(system,p)
     count+=1
   zr=z.get_record(**{ns:'/CPUID386.TXT'});zf.seek(zr.extent_location()*2048);assert zf.read(zr.data_length)==raw
   tree_checks.append({'namespace':ns,'baseline_files_verified':count,'replacement_files':len(replacements)})
  zf.seek(zb.load_rba*2048);assert zf.read(1474560)==bootbytes
 a.close();z.close()
 report={'system':system,'baseline':str(source),'baseline_sha256':sha(source),'output':str(dest),'output_sha256':sha(dest),'output_bytes':dest.stat().st_size,'replacement_files':len(replacements),'tree_checks':tree_checks,'embedded_startup_identity_blank':True,'runtime_family_selection':True,'family_5_plus':'original instructions','family_4_or_lower_or_no_CPUID':'historical compatibility fallback','full_fresh_Setup_and_guest_boot_tested':False,'Drive_original_preserved':True}
 reports.append(report);(O/'ISO-build.json').write_text(json.dumps(reports,indent=2));dest.with_suffix('.sha256.txt').write_text(report['output_sha256']+'  '+dest.name+'\n',encoding='ascii');print(json.dumps(report,indent=2),flush=True)
