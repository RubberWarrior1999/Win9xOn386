"""Reuse the closed Me working image; keep Me8 and Me9 as verified deltas."""
from pathlib import Path
import sys,types
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
from resources import require,sample
I=E/'integration-round1';oldtag,newtag=sys.argv[1:3];variant=sys.argv[3]if len(sys.argv)>3 else'dx';assert variant in['dx','ui-r2','ui-r3','ui-r4'];assert oldtag.startswith(('me-graphics-','me-explorer-'))and newtag.startswith('me-explorer-')
old=E/'windows'/oldtag;case=E/'windows'/newtag;assert not case.exists()
result=read(f'windows/{oldtag}/results.json');assert result.get('clean_guest_shutdown_verified')or result.get('native_shutdown_verified')
if oldtag.startswith('me-graphics-'):assert read(f'windows/{oldtag}/graphics-analysis.json')['graphics_pass']
else:assert read(f'windows/{oldtag}/native-analysis.json')['native_shutdown_verified']
guest='guest-explorer-'+variant;meta=read('integration-round1/'+guest+'/build.json');exe=I/guest/'R10EUX.EXE';assert sha(exe)==meta['exe_sha256']
# Reuse the same checked checkpoint/exclusive-handle implementation. Only the
# destination-tag guard is adapted; no image clone or historical restore occurs.
s=(E/'source/reuse_private.py').read_text();needle="and newtag.startswith(oldtag[:3])";assert needle in s;s=s.replace(needle,"and newtag.startswith('me-explorer-')",1)
args=sys.argv[:];sys.argv=['reuse-private',oldtag,newtag,'guest-expanded-pixels']
try:exec(compile(s,'same-verified-delta-and-exclusive-reuse','exec'),{'__name__':'private_explorer_reuse'})
finally:sys.argv=args
require('Me-Explorer-configure-existing-private-disk',2_000_000)
def ini_set(raw,section,key,value):
 lines=raw.decode('cp1252').replace('\r\n','\n').split('\n');out=[];inside=False;found_section=False;found_key=False
 for line in lines:
  if line.strip().startswith('['):
   if inside and not found_key:out.append(key+'='+value);found_key=True
   inside=line.strip().lower()=='['+section.lower()+']';found_section|=inside
  if inside and line.partition('=')[0].strip().lower()==key.lower():
   if not found_key:out.append(key+'='+value);found_key=True
  else:out.append(line)
 if inside and not found_key:out.append(key+'='+value)
 if not found_section:out+=['['+section+']',key+'='+value]
 return '\r\n'.join(out).encode('cp1252')
f=fat_class()(case/'disk.img',True);changes=[]
try:
 assert not f.read('R10EP3.DAT'if variant=='ui-r4'else'R10EP2.DAT'if variant.startswith('ui-')else'R10EPER.DAT'),'Do not overwrite a prior unique persistence test'
 if variant.startswith('ui-'):assert f.find('R10EU4'if variant=='ui-r4'else'R10EFOLD')is None,'Do not overwrite a pre-existing folder'
 for name,section,key,value in [('WINDOWS/SYSTEM.INI','boot','shell','Explorer.exe'),('WINDOWS/WIN.INI','windows','run',r'C:\R10EUX.EXE')]:
  before=f.read(name)or b'';after=ini_set(before,section,key,value);saved=case/(name.split('/')[-1]+'.before.zlib');saved.write_bytes(zlib.compress(before,9));assert zlib.decompress(saved.read_bytes())==before;f.write(name,after);assert f.read(name)==after;changes.append({'guest_path':name,'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':hashlib.sha256(after).hexdigest(),'section':section,'key':key,'value':value,'original_config_saved_zlib':str(saved)})
 f.write('R10EUX.EXE',exe.read_bytes());assert hashlib.sha256(f.read('R10EUX.EXE')).hexdigest()==meta['exe_sha256']
finally:f.close()
prep=read(f'windows/{newtag}/preparation.json');prep.update(run_id=meta['UID'],benchmark_sha256=meta['exe_sha256'],guest_variant='integration-round1/'+guest,diagnostic_variant=variant,purpose='Actual Explorer shell, native interfaces, native reboot and second-boot persistence, then native shutdown',private_config_changes=changes,Windows_binary_optimizations_applied=False,initial_HDD_sha256=sha(case/'disk.img'))
write(f'windows/{newtag}/preparation.json',prep);sample('Me-Explorer-private-prepared',True);print('Prepared native Explorer',newtag,meta['UID'],flush=True)
