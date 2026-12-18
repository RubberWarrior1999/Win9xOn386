from pathlib import Path
import hashlib,io,json,re,sys
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r3'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pycdlib
checks=json.loads((O/'CAB-verification.json').read_text());assert {x['system']for x in checks}=={'98fe','98se','me'}and all(x['all_FDI_members_exact']for x in checks)
assert not json.loads((O/'tests.json').read_text())['failures']
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest();reports=[]
notes='''Windows 98 FE / 98 SE / Me - experimental 386 ISA revision R3

386 selects compatible fallbacks. 486 and newer retain original instructions.
CPUID runs only when EFLAGS.ID confirms it is available. Without usable CPUID,
EFLAGS.AC distinguishes a 386 from a no-CPUID 486. Registers and flags survive
selection. CPU naming and interactive user/organization fields are retained.

Includes the previous v2 repairs, R1/R2 changes and the validated R3 additions:
BSWAP trampolines in PE, graphics NE32 and Me DISKVSD; fixed-value XCHG;
dead-return LOCK ADD; protected ACPI transformations; existing conditional
comparisons preserved. User-mode code receives no CLI. Kernel CLI restores
incoming IF, including IF=0. These variants assume one CPU and ordinary RAM.

KERNEL32 InterlockedExchange already uses XCHG in all three systems and was
tested unchanged. CompareExchange retains its required comparison.

The ISO starts from the previous v2 image. Changed CAB folder chains are
reconstructed with original names and continuation relationships and every
member is checked with Microsoft FDI. Every earlier ISO file is compared in
both ISO9660 and Joliet namespaces. The interactive El Torito startup image
is preserved byte-for-byte; no product key is embedded in that startup image.

Validation executes actual changed blocks/selectors in Unicorn. It does not
prove a complete new Windows installation or every hardware driver. Indirect
callbacks, embedded firmware/data and nested optional cabinets are not a claim
of exhaustive instruction conversion. Full guest installation/boot/workload
tests remain outstanding. See the bilingual host documentation and reports.

ES: el 386 usa el fallback; el 486 o superior conserva instrucciones nativas,
tambien sin CPUID. Se mantienen la deteccion y los campos de identidad libres.
Se conservan todas las reparaciones de v2. Los cambios nuevos estan probados
por bloques y los CAB se verifican archivo por archivo con Microsoft FDI.
Se conserva el disco de inicio interactivo. No se anade CLI en modo usuario.
En el nucleo se restaura IF, sin STI incondicional. Falta probar instalaciones
completas y cargas reales; esto sigue siendo un experimento.
'''.replace('\n','\r\n').encode('ascii')
(O/'ISA386.TXT').write_bytes(notes)
for system,label,sub in [('98fe','Windows 98 FE','WIN98'),('98se','Windows 98 SE','WIN98'),('me','Windows Me','WIN9X')]:
 source=R/(label+' - CPU family fallback v2.iso');dest=R/(label+' - 386 ISA R3.iso')
 assert dest.parent.resolve()==R.resolve()and dest!=source
 build=json.loads((O/'cabs'/system/'build.json').read_text());replacements={'/'+sub+'/'+x['cab']:Path(x['output'])for x in build['builds']}
 c=pycdlib.PyCdlib();c.open(str(source));jpaths={}
 for parent,_,names in c.walk(joliet_path='/'):
  for name in names:jpaths[(parent.rstrip('/')+'/'+name).upper()]=parent.rstrip('/')+'/'+name
 oldboot=c.eltorito_boot_catalog.initial_entry;assert oldboot.boot_media_type==2
 with source.open('rb')as f:f.seek(oldboot.load_rba*2048);boot=f.read(1474560)
 assert len(boot)==1474560 and b'386 Test'not in boot and b'Org="Lab"'not in boot
 assert not re.search(rb'[A-Z0-9]{5}(?:-[A-Z0-9]{5}){4}',boot)
 oldboot.inode.data_length=len(boot)
 replacements['/CPUID386.TXT']=O/'ISA386.TXT'
 for path,payload in replacements.items():
  c.rm_file(iso_path=path);c.add_file(str(payload),iso_path=path,joliet_path=jpaths[path])
 c.add_file(str(O/'ISA386.TXT'),iso_path='/ISA386.TXT',joliet_path='/ISA386.TXT')
 c.write(str(dest));c.close()
 z=pycdlib.PyCdlib();z.open(str(dest));zb=z.eltorito_boot_catalog.initial_entry
 with dest.open('r+b')as f:f.seek(zb.load_rba*2048);f.write(boot)
 a=pycdlib.PyCdlib();a.open(str(source));tree=[]
 with source.open('rb')as af,dest.open('rb')as zf:
  for namespace in ['iso_path','joliet_path']:
   count=0
   for parent,_,names in a.walk(**{namespace:'/'}):
    for name in names:
     path=parent.rstrip('/')+'/'+name;ar=a.get_record(**{namespace:path});zr=z.get_record(**{namespace:path})
     af.seek(ar.extent_location()*2048);zf.seek(zr.extent_location()*2048);payload=replacements.get(path.upper())
     expected=payload.read_bytes()if payload else af.read(ar.data_length)
     if ar.extent_location()==a.eltorito_boot_catalog.extent_location():
      expected=bytearray(expected);expected[40:44]=zb.load_rba.to_bytes(4,'little');expected=bytes(expected)
     assert zr.data_length==len(expected)and zf.read(zr.data_length)==expected,(system,namespace,path)
     count+=1
   rec=z.get_record(**{namespace:'/ISA386.TXT'});zf.seek(rec.extent_location()*2048);assert zf.read(rec.data_length)==notes
   tree.append({'namespace':namespace,'baseline_files_verified':count})
  zf.seek(zb.load_rba*2048);assert zf.read(len(boot))==boot
 a.close();z.close()
 report={'system':system,'source':str(source),'source_sha256':sha(source),'output':str(dest),'sha256':sha(dest),'bytes':dest.stat().st_size,
         'changed_cabinets':len(build['builds']),'earlier_media_preserved_except_merged_cabinets_and_note':True,
         'tree_checks':tree,'interactive_boot_image_exact':True,'identity_fields_not_hardcoded':True,
         'boot_catalog_only_initial_image_LBA_adjusted':True,
         'new_full_installation_or_guest_boot_tested':False}
 reports.append(report);(O/'ISO-build.json').write_text(json.dumps(reports,indent=2));dest.with_suffix('.sha256.txt').write_text(report['sha256']+'  '+dest.name+'\n')
 print(json.dumps(report,indent=2),flush=True)
