from pathlib import Path
import sys,json,hashlib,struct,io,re
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch-v2'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pycdlib
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
assert json.loads((O/'guard-tests.json').read_text())['CPUID_486_uses_native'] and json.loads((O/'guard-tests.json').read_text())['no_CPUID_486_uses_native']
assert json.loads((O/'NE-guard-tests.json').read_text())['word_aligned_Win16_stack_checked']
checks=json.loads((O/'CAB-verification.json').read_text());assert {r['system']for r in checks}=={'98fe','98se','me'}and all(r['all_FDI_members_exact']for r in checks)
ne=json.loads((O/'NE-build.json').read_text());reports=[]
for system,label,sub,basename in [('98fe','Windows 98 FE','WIN98','Windows 98 FE - 386 automatic CPU detection.iso'),('98se','Windows 98 SE','WIN98','Windows 98 SE - 386 complete patch v3.iso'),('me','Windows Me','WIN9X','Windows Me - 386 automatic CPU detection.iso')]:
 source=R/'386-cpuid-dispatch/baseline'/basename;dest=R/(label+' - CPU family fallback v2.iso');assert not dest.exists()
 build=json.loads((O/'cabs'/system/'build.json').read_text());replacements={'/'+sub+'/'+c['cab']:Path(c['output'])for c in build['builds']}
 setup='W9XSETUP.BIN'if system=='me'else'W98SETUP.BIN';replacements['/'+sub+'/'+setup]=O/system/setup
 english='''CPU-family selection for Windows 98 FE / SE / Me (experimental)

CPUID is called only after a successful EFLAGS.ID availability test.
CPUID family 4 or above uses original instructions; family 3 uses the old
compatibility fallback. Without usable CPUID, EFLAGS.AC is toggled and
restored: an unmodifiable AC flag selects the 386 fallback; a modifiable AC
flag identifies a 486+ and selects native instructions. A 486 without CPUID
therefore does NOT use the 386 fallback. The probe aligns its temporary
stack before enabling AC. Registers and the original EFLAGS are restored.
Original processor naming is retained; no CPU name or identity is fixed.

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

Validation: actual assembled selectors are executed in Unicorn, explicitly
modeling old-CPU ID and AC bits and CPUID responses. Cases include 386,
486 without CPUID, 486 with CPUID, newer families, initial AC/ID states,
word-aligned Win16 stacks, two code-load addresses, registers, flags and
caller stack. Native blocks are compared with original instructions.
Rebuilt folder chains are extracted and compared with Microsoft FDI.
Full new installations and real 86Box boots remain untested.

El fallback es solo para 386. Un 486 usa las instrucciones originales,
tenga CPUID o no. Sin CPUID se distingue 386 de 486 mediante EFLAGS.AC,
restaurando el valor anterior. Se alinea temporalmente la pila durante
la prueba AC; no se ejecuta CPUID si no esta disponible. Se conservan
registros, banderas, deteccion real de CPU y campos de identidad vacios.
Falta probar una instalacion completa y arranques reales en 86Box.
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
 report={'system':system,'baseline':str(source),'baseline_sha256':sha(source),'output':str(dest),'output_sha256':sha(dest),'output_bytes':dest.stat().st_size,'replacement_files':len(replacements),'tree_checks':tree_checks,'embedded_startup_identity_blank':True,'runtime_family_selection':True,'family_4_plus_with_or_without_CPUID':'original instructions','family_3_no_CPUID_AC_immutable':'historical 386 fallback','no_CPUID_detection':'EFLAGS.AC toggle, with temporary stack alignment and complete flag restoration','full_fresh_Setup_and_guest_boot_tested':False,'Drive_original_preserved':True}
 reports.append(report);(O/'ISO-build.json').write_text(json.dumps(reports,indent=2));dest.with_suffix('.sha256.txt').write_text(report['output_sha256']+'  '+dest.name+'\n',encoding='ascii');print(json.dumps(report,indent=2),flush=True)
