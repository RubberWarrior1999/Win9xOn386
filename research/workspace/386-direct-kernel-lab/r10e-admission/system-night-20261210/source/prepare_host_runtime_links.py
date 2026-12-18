"""Additive host dependency preflight; never restarts a pending coordinator.
Hardlinks reuse existing local DLL data. No existing file is replaced/deleted.
The original shared lock prevents our queued launch during the short update.
"""
from pathlib import Path
import sys,json,hashlib,struct,os,datetime,importlib.util,subprocess,csv
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def machine(p):
 with p.open('rb') as f:
  f.seek(60);h=struct.unpack('<I',f.read(4))[0];f.seek(h);assert f.read(4)==b'PE\0\0';return struct.unpack('<H',f.read(2))[0]
manifest=json.loads((N/'FLAGS-PIT-preparation.json').read_text());exe=Path(manifest['pinned_exe']);dest=exe.parent.resolve()
source=(P/'r10d-session/emulator/app').resolve();assert source.is_relative_to(D) and dest.is_relative_to(E)
assert sha(exe)==manifest['pinned_exe_sha256']
files=sorted(source.glob('*.dll'));assert files and all(machine(p)==machine(exe) for p in files)
assert (source/'plugins/platforms/qoffscreen.dll').is_file()
preflight={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pinned_EXE_SHA256':sha(exe),
 'runtime_source':str(source),'destination':str(dest),'DLL_count':len(files),
 'logical_DLL_bytes':sum(p.stat().st_size for p in files),'new_payload_copy_bytes':0,
 'plugin_root':str(source/'plugins'),'prepare_only_no_VM_launch':True}
if sys.argv[1:]==['--inspect']:print(json.dumps(preflight));raise SystemExit(0)
assert sys.argv[1:]==['--prepare']
events=[json.loads(l) for l in (N/'FLAGS-PIT-queue.jsonl').read_text().splitlines() if l]
assert not any(e['kind']=='profile_starting' for e in events),'Do not change runtime dependencies halfway through a measured campaign'
guardpath=D/'Windows31-RealMode/tools/vm_guard.py';s=importlib.util.spec_from_file_location('original_host_dependency_guard',guardpath)
g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
with g.VMGuard():
 listing=subprocess.check_output(['tasklist','/fo','csv','/nh'],text=True,creationflags=subprocess.CREATE_NO_WINDOW)
 active=[r for r in csv.reader(listing.splitlines()) if len(r)>=2 and r[0].lower()==exe.name.lower()]
 assert not active,'Pinned executable already active; defer dependency update'
 rows=[]
 for src in files:
  target=dest/src.name;digest=sha(src)
  if target.exists():assert sha(target)==digest;kind='existing byte-identical file retained'
  else:os.link(src,target);kind='new NTFS hardlink, no payload copy'
  assert target.samefile(src) or sha(target)==digest
  rows.append({'name':src.name,'bytes':src.stat().st_size,'SHA256':digest,'action':kind})
 config=dest/'qt.conf';content='[Paths]\nPlugins = '+(source/'plugins').as_posix()+'\n'
 if config.exists():assert config.read_text()==content,'Preserve divergent existing Qt configuration'
 else:config.write_text(content,encoding='utf-8',newline='\n')
 plugins=[{'path':str(p.relative_to(source)),'SHA256':sha(p),'bytes':p.stat().st_size} for p in sorted((source/'plugins/platforms').glob('*.dll'))]
 assert sha(exe)==manifest['pinned_exe_sha256']
 preflight.update(dependencies=rows,platform_plugins=plugins,Qt_config_SHA256=sha(config),
  same_EXE_and_ROM_and_CPU_model=True,Windows_or_ISO_modified=False,
  coordinator_restarted_or_interrupted=False,foreign_VMs_untouched=True,
  no_previous_PIT_profile_started=True,
  rollback='Only the listed newly added hardlink names and this new qt.conf may be removed when no pinned emulator is active; source DLLs and executable must never be deleted. No rollback performed.')
 (N/'host-runtime-dependencies.json').write_text(json.dumps(preflight,indent=2),encoding='utf-8')
 print(json.dumps({'DLLs':len(rows),'logical_bytes_reused':preflight['logical_DLL_bytes'],'new_payload_copy_bytes':0,'VM_started':False,'coordinator_untouched':True}))
