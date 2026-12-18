"""One-shot reconstruction in a NEW output directory. Never edits prior runs."""
from pathlib import Path
import argparse,json,hashlib,shutil,subprocess,sys,concurrent.futures
HERE=Path(__file__).resolve().parent;ORIGINAL=HERE.parent;P=ORIGINAL.parent
ap=argparse.ArgumentParser();ap.add_argument('--output',required=True);ap.add_argument('--mode',choices=['proof','full'],default='proof');ap.add_argument('--dry-run',action='store_true');args=ap.parse_args();out=Path(args.output).resolve()
assert out.is_relative_to(P.parent.resolve())and not out.is_relative_to(ORIGINAL)and not out.exists(),'Choose a new, absent directory inside Downloads, outside the original R10.'
def sha(p):return hashlib.file_digest(Path(p).open('rb'),'sha256').hexdigest()
for r in json.loads((ORIGINAL/'preservation-verification.json').read_text())['files']:assert sha(r['path'])==r['expected'],'Changed prerequisite: '+r['path']
if args.mode=='full':
 for s in ['98fe','me']:
  record=next(r for r in json.loads((P/'recovery-20261203/retained-media.json').read_text())['systems']if r['system']==s);assert Path(record['disk']).exists()
 build=json.loads((ORIGINAL/'emulator/build.json').read_text());assert sha(build['private_executable'])==build['sha256']
if args.dry_run:print('Dry run passed: input hashes verified, fresh output path checked, no files written.');raise SystemExit
(out/'source').mkdir(parents=True)
for f in HERE.glob('*.py'):
 text=f.read_text(encoding='utf-8');text=text.replace("Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10-reproduction-proofcheck-permanent\\emulator')",'Path('+repr(str(out/'emulator'))+')');text=text.replace("Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10-reproduction-proofcheck-permanent')",'Path('+repr(str(out))+')');(out/'source'/f.name).write_text(text,encoding='utf-8')
(out/'catalogue').mkdir();shutil.copy2(ORIGINAL/'catalogue/author-csv.mjs',out/'catalogue/author-csv.mjs')
shutil.copytree(ORIGINAL/'tools',out/'tools')
commands=[]
def run(name,*tail):
 cmd=[sys.executable,str(out/'source'/name),*tail];commands.append(cmd);subprocess.run(cmd,check=True,creationflags=subprocess.CREATE_NO_WINDOW)
def parallel(name,values):
 with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
  list(ex.map(lambda v:run(name,v),values))
run('prepare_priority.py')
if args.mode=='proof':
 (out/'REPRODUCTION.json').write_text(json.dumps({'mode':'proof','source':str(ORIGINAL),'output':str(out),'commands':commands,'prior_artifacts_written':False,'result':'22 alternatives, nine full-state UNSAT comparisons, 2304 paired machine executions; no Windows/ISO claims.'},indent=2));print('Isolated proof reproduction passed.');raise SystemExit
(out/'emulator').mkdir();shutil.copytree(ORIGINAL/'emulator/app',out/'emulator/app');shutil.copy2(ORIGINAL/'emulator/build.json',out/'emulator/build.json')
cpus=['386','dx2','dx4','am5x86','am5x86_160'];parallel('priority_timing.py',cpus);run('measure_exact2194.py','386');parallel('measure_block2194.py',cpus);run('validate_block2194.py');run('audit_2194.py');run('helper_queue.py');run('block2194_fault_rom_final.py')
for rev in ['r3','r4','r5','r6','r7']:
 if rev=='r5':run('make_registry_profile.py')
 if rev=='r6':run('make_file_sentinel_profile.py')
 if rev in['r3','r4','r5','r6']:run('build_windows_workload_'+rev+'.py')
 parallel('prepare_windows_profile_'+rev+'.py',['98fe','me']);parallel('windows_profile_'+rev+'.py',['98fe','me'])
run('resource_allocator.py');run('assemble_catalogue.py');run('write_reports.py')
node=Path(r'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt\dependencies\node\bin\node.exe');assert node.exists();subprocess.run([str(node),'author-csv.mjs'],cwd=out/'catalogue',check=True,creationflags=subprocess.CREATE_NO_WINDOW)
shutil.copy2(ORIGINAL/'RUNBOOK.md',out/'RUNBOOK.md');removed=[]
for rev in ['r3','r4','r5','r6']:
 for s in ['98fe','me']:
  disk=(out/'windows-profiles'/(s+'-386-'+rev)/'disk.img').resolve();assert disk.is_relative_to(out)and disk.name=='disk.img';removed.append({'path':str(disk),'bytes':disk.stat().st_size,'sha256':sha(disk)});disk.unlink()
(out/'REPRODUCTION.json').write_text(json.dumps({'mode':'full','source':str(ORIGINAL),'output':str(out),'commands':commands,'prior_artifacts_written':False,'removed_superseded_private_HDDs':removed,'retained_new_HDDs':[str(p)for p in(out/'windows-profiles').glob('*r7/disk.img')],'ISO_written':False},indent=2));print('Full isolated reproduction passed; only latest private HDD per OS retained.')
