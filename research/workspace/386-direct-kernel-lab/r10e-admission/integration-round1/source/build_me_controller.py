"""Same qualified Me graphics workload; new information is generator binding."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
I=E/'integration-round1';s=(E/'source/run_me_graphics.py').read_text()
s='from pathlib import Path\nimport sys\nsys.path.insert(0,str(Path(__file__).resolve().parents[2]/"source"))\n'+s
s=s.replace("O/'emulator-api/app/86Box-win9x-profiler.exe'","O/'integration-round1/emulator-me-bind/app/86Box-win9x-profiler.exe'")
s=s.replace('Verify registered native Cirrus driver after reboot,8bpp and finite pixel campaign.','Bind Me-specific kernel anchors, DIBENG object identity, generated-code retirement and fault recovery in the existing qualified workload.')
needle="  rpc('w9p on')\n for tick in range(900):";assert needle in s
extra='''
  from ne_fastload import parse
  module=parse(Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes())
  rpc(f"w9g config {module['fastload_start']} {module['fastload_length'] if module['fastload_enabled'] else 0}")
  for sg in module['segments']:
   if sg['file_start']:rpc(f"w9g segment {sg['index']} {sg['file_start']} {sg['file_body_size']} {sg['fixup_bytes']}")
  rpc('ml on')
'''
s=s.replace(needle,"  rpc('w9p on')\n"+extra+'\n for tick in range(900):',1)
s=s.replace("rpc('w9p reset');rpc('w9p on');assert rpc('w9p stats')['enabled'];rpc(f'w9ram phase", "rpc(f'w9j phase {phase}');rpc('w9p reset');rpc('w9p on');assert rpc('w9p stats')['enabled'];rpc(f'w9ram phase",1)
needle='b=Back();loc=';assert needle in s
extra='''
def dump_generator():
 import gzip,collections
 write(f'windows/{tag}/Me-loader-binding-live.json',rpc('ml stats'))
 for command,name in [('w9g metadata','gangload-snapshots.json'),('w9t metadata','template-metadata.json'),('w9j metadata','recipe-profile.json'),('w9j coverage','copy-coverage.json'),('w9e metadata','buffer-contracts.json'),('w9h metadata','full-PF-scope.json')]:
  write(f'windows/{tag}/'+name,rpc(command))
 generated=rpc('w9u metadata');write(f'windows/{tag}/generated-objects.json',generated)
 # Compressed, content-addressed bytes: no duplicate object binaries or RAM dump.
 index={};pack=case/'generated-object-bytes.zlibpack';count=0
 with pack.open('xb')as packed:
  for row in generated['objects']:
   content=bytearray()
   for at in range(0,row['length'],8192):content.extend(bytes.fromhex(rpc(f"w9u read {row['index']} {at} {min(8192,row['length']-at)}")['data']))
   digest=hashlib.sha256(content).hexdigest()
   if digest not in index:
    compressed=zlib.compress(content,9);index[digest]={'pack_offset':packed.tell(),'compressed_bytes':len(compressed),'bytes':len(content)};packed.write(compressed);assert zlib.decompress(compressed)==content
   write(f"windows/{tag}/objects/retirement-{row['index']:04}.json",rpc(f"w9u retirement {row['index']}"))
   write(f"windows/{tag}/objects/frequency-{row['index']:04}.json",rpc(f"w9u frequencies {row['index']}"))
   row['content_sha256']=digest;count+=1
 write(f'windows/{tag}/generated-objects.json',generated);write(f'windows/{tag}/generated-object-index.json',{'hashes':index,'pack_sha256':sha(pack),'objects':count,'compression_verified':True})
 for command,field,name,batch in [('w9j copies','records','recipe-copies.jsonl.gz',32),('w9h events','records','full-generated-PF.jsonl.gz',16)]:
  scope=read(f'windows/{tag}/'+('recipe-profile.json'if command.startswith('w9j')else'full-PF-scope.json'));n=scope['records'];out=case/name;written=0
  with gzip.open(out,'wt',encoding='utf-8')as packed:
   for at in range(0,n,batch):
    for row in rpc(f'{command} {at} {batch}')[field]:packed.write(json.dumps(row)+'\\n');written+=1
  with gzip.open(out,'rt',encoding='utf-8')as check:assert sum(1 for line in check)==n==written
 write(f'windows/{tag}/generator-dump-complete.json',{'UID':uid.hex(),'compressed_streams_verified':True,'objects':count,'ISO_modified':False})

'''
s=s.replace(needle,extra+needle,1)
s=s.replace('    native_shutdown(13)',"    try:dump_generator()\n    except Exception as ex:write(f'windows/{tag}/generator-dump-error.json',{'type':type(ex).__name__,'error':str(ex),'not_a_Windows_failure':True})\n    native_shutdown(13)",1)
dest=I/'source/run_me_binding.py';dest.write_text(s,encoding='utf-8');compile(s,str(dest),'exec');print('Me binding controller generated',flush=True)
