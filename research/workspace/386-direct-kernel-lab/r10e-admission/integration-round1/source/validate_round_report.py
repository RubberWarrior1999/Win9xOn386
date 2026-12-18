"""Consistency checks for the progress handoff, not optimization admission."""
from pathlib import Path
import sys,re,ast,json
E=Path(__file__).resolve().parents[2];I=E/'integration-round1';sys.path.insert(0,str(E/'source'))
from common import *
state=read('integration-round1/CURRENT-STATE.json');assert state['active_VM']is None and not state['R10e_complete']and state['Windows_optimizations_integrated']==0 and not state['ISO_modified']
assert len(read('integration-round1/14-answers.json')['answers'])==14
links=[]
for lang in ['ES','EN']:
 text=(I/f'ROUND-REPORT-{lang}.md').read_text(encoding='utf-8')
 assert len(re.findall(r'^## \d+\.',text,re.M))==14
 for target in re.findall(r'\]\(([^)]+)\)',text):
  p=Path(target);assert p.is_file(),target;links.append(target)
sources=list((I/'source').glob('*.py'))
for p in sources:ast.parse(p.read_text(encoding='utf-8-sig'),filename=str(p))
assert read('reference-preservation.json')['passed']
for tag in ['fe-r10e-dx1','me-explorer-3']:
 assert read(f'windows/{tag}/results.json')['native_shutdown_verified']
 cp=read(f'windows/{tag}/disk-checkpoint.json');assert cp['reconstruction_byte_for_byte_verified']
 assert sha(E/'windows'/tag/'disk-checkpoint.zlibdelta')==cp['pack_sha256']
assert not read('integration-round1/Me-exact-folder-validation.json')['full_Explorer_validation_complete']
manifest={str(p.relative_to(I)):sha(p)for p in sorted((I/'source').iterdir())if p.is_file()}
for name in ['ROUND-REPORT-ES.md','ROUND-REPORT-EN.md','14-answers.json','CURRENT-STATE.json','FINAL-STORAGE.json']:manifest[name]=sha(I/name)
write('integration-round1/round-evidence-manifest.json',{'UTC':now(),'files':manifest,'scope':'Small reports and source hashes only; no large files duplicated'})
out={'UTC':now(),'report_languages':2,'numbered_answers_per_language':14,'existing_file_links':len(links),'Python_sources_parsed':len(sources),'protected_reference_check_passed':True,'current_checkpoint_packs_verified':2,'current_images_native_shutdown_verified':2,'full_Explorer_claim_correctly_false':True,'R10e_not_falsely_closed':True,'Windows_modification_count':0}
write('integration-round1/report-validation.json',out);print(json.dumps(out,indent=2))
