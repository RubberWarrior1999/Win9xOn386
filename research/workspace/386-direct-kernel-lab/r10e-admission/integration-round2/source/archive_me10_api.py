"""Lossless immutable API history archive; never touches disks, ISOs or active exports."""
from pathlib import Path
import sys,json,zlib,hashlib,re,os,datetime,shutil
E=Path(__file__).resolve().parents[2];case=(E/'windows/me-apps-10').resolve();assert case.is_relative_to(E.resolve())
UID='422b1d819165bca5d22f0be982f1cd73';index=case/'API-HISTORY-ARCHIVE.json'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
def save(d):
 tmp=index.with_suffix('.tmp');tmp.write_text(json.dumps(d,indent=2),encoding='utf-8');os.replace(tmp,index)
def safe(name):
 assert re.fullmatch(r'API-request-[0-9a-f]{16}\.json',name);leaf=case/name;assert not leaf.is_symlink();p=leaf.resolve();assert p==leaf and p.parent==case and p.name==name;return p
mode=sys.argv[1];state=json.loads(index.read_text())if index.exists()else{'UID':UID,'created_UTC':now(),'records':[]};assert state['UID']==UID
if mode=='pack':
 keep={'API-request-1b58387a1b30c5d6.json','API-request-cf693eda41658d37.json'}
 files=[p for p in case.glob('API-request-*.json')if re.fullmatch(r'API-request-[0-9a-f]{16}\.json',p.name)]
 newest={p.name for p in sorted(files,key=lambda p:p.stat().st_mtime_ns)[-2:]};keep|=newest
 for p in files:
  if p.name in keep or any(v['original_name']==p.name for v in state['records']):continue
  p=safe(p.name);ident=p.stem.removeprefix('API-request-');assert(case/('API-request-processed-'+ident+'.json')).exists()
  st=p.stat();assert st.st_nlink==1;raw=p.read_bytes();obj=json.loads(raw);assert obj['UID']==UID and isinstance(obj['records'],list)
  packed=case/(p.name+'.zlib');assert not packed.exists();compressed=zlib.compress(raw,9)
  assert shutil.disk_usage(case).free>=25_000_000_000+len(raw)+1_000_000
  with packed.open('xb')as f:f.write(compressed);f.flush();os.fsync(f.fileno())
  assert zlib.decompress(packed.read_bytes())==raw and p.stat().st_mtime_ns==st.st_mtime_ns and p.read_bytes()==raw
  row={'original_name':p.name,'original_bytes':len(raw),'original_SHA256':sha(raw),'original_mtime_ns':st.st_mtime_ns,'original_atime_ns':st.st_atime_ns,'archive_name':packed.name,'compressed_bytes':len(compressed),'archive_SHA256':sha(compressed),'UID':UID,'API_metadata':obj['metadata'],'compression_byte_exact_verified':True,'plain_removed':False};state['records'].append(row);save(state)
  assert p.resolve().parent==case and p.read_bytes()==zlib.decompress(packed.read_bytes());p.unlink();row['plain_removed']=True;save(state)
 state.update(last_pack_UTC=now(),kept_current_plain=sorted(keep));save(state)
elif mode=='verify':
 for row in state['records']:
  p=safe(row['original_name']);packed=case/row['archive_name'];b=packed.read_bytes();assert sha(b)==row['archive_SHA256'];raw=zlib.decompress(b);assert len(raw)==row['original_bytes'] and sha(raw)==row['original_SHA256'];assert json.loads(raw)['UID']==UID
  if p.exists():assert p.read_bytes()==raw
 state['last_full_verification_UTC']=now();save(state)
elif mode=='restore':
 name=sys.argv[2];p=safe(name);row=next(v for v in state['records']if v['original_name']==name);packed=case/row['archive_name'];b=packed.read_bytes();assert sha(b)==row['archive_SHA256'];raw=zlib.decompress(b);assert sha(raw)==row['original_SHA256']
 if p.exists():assert p.read_bytes()==raw
 else:
  assert shutil.disk_usage(case).free>=25_000_000_000+len(raw)+1_000_000
  with p.open('xb')as f:f.write(raw);f.flush();os.fsync(f.fileno())
  assert p.read_bytes()==raw;os.utime(p,ns=(row['original_atime_ns'],row['original_mtime_ns']))
 print('Restored byte-exact evidence:',name)
else:raise ValueError('pack | verify | restore API-request-ID.json')
print(json.dumps({'archived_files':len(state['records']),'original_bytes':sum(v['original_bytes']for v in state['records']),'compressed_bytes':sum(v['compressed_bytes']for v in state['records']),'logical_bytes_saved':sum(v['original_bytes']-v['compressed_bytes']for v in state['records']),'mode':mode,'ISO_disks_sources_untouched':True}))
