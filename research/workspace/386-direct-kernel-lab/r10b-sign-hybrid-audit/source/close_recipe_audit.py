"""Publish bounded conclusions and a portable documentation/source evidence bundle."""
from pathlib import Path
import json,hashlib,re,zipfile,datetime
O=Path(__file__).resolve().parent.parent
def load(name):return json.loads((O/name).read_text(encoding='utf-8'))
checks=load('finalization-checks.json')
assert checks['passed'] and len(checks['steps'])==10
preservation=load('preservation-verification-final.json')
assert preservation['passed'] and len(preservation['files'])==14
freq=load('recipe-superopt/retired-recipe-frequencies.json')
epochs=load('generated-copy-epoch-classification.json')
ret=load('recipe-superopt/retirement-summary.json')
analysis=load('recipe-superopt/generated-retired-analysis.json')
for lang in ['ES','EN']:
    es=lang=='ES';p=O/f'SUPEROPT-{lang}.md';text=p.read_text(encoding='utf-8')
    old=('Se observaron lecturas por copia desde el objeto 19, incluidos bytes de código generado. No se observó solapamiento entre origen y destino dentro de la misma base lineal; ello no cierra los posibles alias físicos ni autoriza a cambiar los bytes observados. Las copias grandes conservan una muestra inicial y límites completos: una muestra parcial no certifica toda su carga.' if es else 'Copy reads from object 19 include generated-code bytes. No source/destination overlap within the same linear base was observed; this does not close physical aliases or authorize changing observed bytes. Large copies retain a payload prefix and complete bounds: a partial sample is not a full-payload certificate.')
    new=('Se observaron 4.635 copias desde el objeto mutable 19, realizadas en 0327:3065 y 0327:306A. Sus direcciones se solapan con zonas que también alojan código generado, pero no basta con compartir dirección: 1.098 muestras eran ceros y 580 coincidían con la muestra de la última generación precedente. La función semántica de ambos consumidores sigue sin certificarse. No se observó solapamiento origen/destino dentro de una misma base lineal. Estos resultados no cierran alias físicos ni autorizan a modificar bytes observados. Una muestra parcial tampoco certifica toda una copia grande.' if es else 'There were 4,635 copies from mutable object 19, at 0327:3065 and 0327:306A. Their addresses overlap ranges also used for generated code, but sharing an address is insufficient: 1,098 samples were zero and 580 matched the latest preceding generation snapshot prefix. The semantic roles of both consumers remain uncertified. No source/destination overlap within one linear base was observed. These findings do not close physical aliases or authorize changing observed bytes. A partial sample is not a full large-copy certificate.')
    text=text.replace(old,new)
    # Prose-only corrections; never rewrite instruction bytes, URLs or JSON evidence.
    replacements={'recetas386':'recetas del 386','DIBENG386':'DIBENG 386','pasó49':'pasó 49','con8/8':'con 8/8','catalogaron32':'catalogaron 32','el386':'el 386','el486':'el 486','al486':'al 486','de32':'de 32','de16':'de 16','de15':'de 15','de8':'de 8','de7':'de 7','de1000':'de 1000','agotó209':'agotó 209','receta38':'receta 38','receta0':'receta 0','recetas2,':'recetas 2,','tabla35B7':'tabla 35B7','palabras365F':'palabras 365F','segmento5':'segmento 5','objeto19':'objeto 19','normalmente0934':'normalmente 0934','a5:E7':'a 5:E7','puente5:E5':'puente 5:E5','observaron0825':'observaron 0825','y0829':'y 0829','de8/16/24':'de 8/16/24','y9 ciclos':'y 9 ciclos','bajo1MB':'bajo 1 MB','error2':'error 2','en0939':'en 0939','suman16':'suman 16','encima de1MB':'encima de 1 MB','del80386':'del 80386','registro4':'registro: 4','ADD2':'ADD: 2','LODS5':'LODS: 5','memoria2':'memoria: 2','STOS4':'STOS: 4','es1 para':'es 1 para','y0 para':'y 0 para','con16 muestras':'con 16 muestras','de46175':'de 46175','a40448':'a 40448','unos192':'unos 192','aproximadamente6':'aproximadamente 6','seis archivos1394':'seis archivos 1394','revalidaron63':'revalidaron 63','y0 reutilizados':'y 0 reutilizados','nativa486':'nativa del 486','generación386':'generación del 386','Profile |':'CPU profile |','Complete32-pixel':'Complete 32-pixel','Recipe38':'Recipe 38','independent386':'independent 386','original386':'original 386','covers32':'covers 32','passed49':'passed 49','with8/8':'with 8/8','segment5':'segment 5','these32':'these 32','Table35B7':'Table 35B7','words365F':'words 365F','Recipes2,':'Recipes 2,','were0825':'were 0825','and0829':'and 0829','the486':'the 486','recipe0':'recipe 0','Bridge5:E5':'Bridge 5:E5','object19':'object 19','normally0934':'normally 0934','to5:E7':'to 5:E7','exhausted209':'exhausted 209','plus8/16/24':'plus 8/16/24','the7-byte/9-':'the 7-byte/9-','affine32-bit':'affine 32-bit','Recipe38':'Recipe 38','exact15-byte':'exact 15-byte','extra486':'extra 486','real32-pixel':'real 32-pixel','from32 to27':'from 32 to 27','their32':'their 32','below1MB':'below 1 MB','error2':'error 2','Both0939':'Both 0939','add16':'add 16','above1MB':'above 1 MB','The80386':'The 80386','MOV4':'MOV: 4','are1':'are 1','and0':'and 0','the86Box':'the 86Box','interpreter,16':'interpreter, 16','of1000':'of 1000','from46175 to40448':'from 46175 to 40448','about192':'about 192','approximately6':'approximately 6','covers63':'covers 63','six1394BUS':'six 1394BUS','files. Three':'files. Three','recertified,0':'recertified, 0','native486':'native 486'}
    fragments=re.split(r'(`[^`]*`|\]\([^)]*\))',text)
    for n in range(0,len(fragments),2):
        for a,b in replacements.items():fragments[n]=fragments[n].replace(a,b)
    text=''.join(fragments)
    # Dedicated same-run counts avoid conflating earlier pre-op fetches with execution completions.
    heading='## Frecuencia de generación y ejecución en una misma prueba' if es else '## Generation and execution frequencies in the same trial'
    para=('Estos conteos proceden de una sola ejecución firmada de FE/Am386. Se incluyen únicamente copias completas cuyos bytes coinciden con el objeto emitido. La entrada completada es el primer opcode de la receta; no significa que toda la receta ni toda la función haya terminado. Los saltos de vuelta pueden ejecutar una receta muchas veces después de generarla una sola vez.\n\n' if es else 'These counts come from one signed FE/Am386 run. Only complete copies whose bytes match the emitted object are included. A completed entry is the recipe’s first opcode, not proof that the whole recipe or function completed. Backedges can execute a recipe many times after generating it once.\n\n')
    table='| Recipe | Generation copies | Objects containing recipe | Completed entry opcodes |\n|---|---:|---:|---:|\n'
    for r in freq['rows']:
        if r['confirmed_generation_copies'] or r['completed_recipe_entry_opcodes']:table+=f"| {r['recipe']} | {r['confirmed_generation_copies']} | {r['generated_objects_with_fragment']} | {r['completed_recipe_entry_opcodes']} |\n"
    text+='\n'+heading+'\n\n'+para+table+'\n[JSON](recipe-superopt/retired-recipe-frequencies.json), [CSV](recipe-superopt/retired-recipe-frequencies.csv), [copy-epoch classification](generated-copy-epoch-classification.json).\n'
    p.write_text(text,encoding='utf-8')
    main=O/f'REPORT-{lang}.md';oldmain=main.read_text(encoding='utf-8');backup=O/f'REPORT-{lang}.pre-template-audit.md'
    if not backup.exists():backup.write_text(oldmain,encoding='utf-8')
    marker='<!-- latest-dibeng-audit -->'
    if marker in oldmain:oldmain=oldmain.split('<!-- end-latest-dibeng-audit -->',1)[1].lstrip()
    lead=(f'{marker}\nActualización del 4 de diciembre de 2026: comparación gráfica corregida aprobada, auditoría de plantillas y familia independiente de recetas del 386. La superoptimización sigue en prototipos privados; no se modificaron las ISO R6e ni los discos estrictos.\n\n' if es else f'{marker}\nDecember 4, 2026 update: corrected graphics comparison passed; template audit and independent 386-recipe family documented. Superoptimization remains in private prototypes; R6e ISOs and strict disks were not changed.\n\n')
    lead+=f'[Superoptimization](SUPEROPT-{lang}.md) · [Templates and recovery](TEMPLATES-{lang}.md) · [Fastload and faults](FASTLOAD-{lang}.md) · [Memory investigation](MEMORY-{lang}.md)\n<!-- end-latest-dibeng-audit -->\n\n'
    main.write_text(lead+oldmain,encoding='utf-8')
    for stem in ['FASTLOAD','TEMPLATES','MEMORY']:
        path=O/f'{stem}-{lang}.md';s=path.read_text(encoding='utf-8');note=(f'Actualización: véase [la auditoría final de recetas](SUPEROPT-{lang}.md) para la comparación corregida, los conteos de ejecución y los límites actuales de integración. La auditoría NE con procedencia corregida está en [este informe](NE-fastload-project-audit-classified.json).\n\n' if es else f'Update: see [the final recipe audit](SUPEROPT-{lang}.md) for the corrected comparison, execution counts and current integration limits. The provenance-corrected NE audit is [here](NE-fastload-project-audit-classified.json).\n\n')
        note+=('El texto siguiente conserva etapas históricas de la investigación; las notas de pruebas pendientes de esas etapas no sustituyen el estado final enlazado. La igualdad posterior a fixups se refiere a la longitud común original de los segmentos comparados, no a todos los auxiliares añadidos.\n\n' if es else 'The narrative below retains earlier investigation stages; their pending-test notes do not supersede the linked final status. Post-fixup equality refers to the common original-length segment payloads, not every appended helper byte.\n\n')
        if not s.startswith('Actualización: véase') and not s.startswith('Update: see'):path.write_text(note+s,encoding='utf-8')
state={'updated':'2026-12-04','latest_request':'Independent superoptimization family of original DIBENG 386 recipes, after corrected graphics comparison; complete generated blocks, SSA/Z3/exact-length synthesis, real generation versus completed execution counts, code-read/copy observers and 609-byte revalidation.','research_status':'Documented prototypes and measurements; not integrated in Windows or ISOs.','systems':{'98fe':'Runtime graphics, generated-block profiles, structural audits and private prototypes.','98se':'Structural source/fixup/template checks; no installed disk exists. No fabricated runtime validation.','me':'Structural source/fixup/template checks; no new generated-workload runtime validation in this family.'},'corrected_graphics':{'format_pairs':49,'CPUs':['Am386 DX-40','Cx486DLC'],'original_and_repaired_equal':True,'phases_per_trial':8,'API_errors':0,'finite_workload_not_exhaustive':True},'recipe_family':{'compatible_386':32,'native_BSWAP_partners':10,'recipe_fixup_overlaps':0,'existing_generation_time_WINFLAGS_selector_preserved':True,'full_catalog':'recipe-superopt/family-catalog-context.json','same_run_frequencies':'recipe-superopt/retired-recipe-frequencies.json'},'post_opcode_counts':ret,'private_prototypes':{'objects':analysis['prototype_objects'],'gross_bytes_across_successive_generations':analysis['gross_prototype_bytes_recovered'],'bytes_certified_reusable':0,'not_simultaneously_freed_memory':True,'integration_approved':False},'386_whole_kernel_model_measurement':{'pixels':32,'original_bytes':32,'prototype_bytes':27,'cycles_saved_approximately':192,'physical_hardware_or_installed_Windows_gain':False,'normal_results':'recipe-superopt/whole-kernel-timing-r2/386/results.json','private_Ring0_PF_recovery':'recipe-superopt/whole-kernel-fault-r3/386/results.json'},'space_revalidation':{'regions':63,'bytes':609,'modules':'1394BUS.SYS and ACPI.SYS; not DIBENG','globally_recertified':0,'reused':0},'copy_observer_epoch_scope':{'records_from_mutable_object19':epochs['copy_records'],'matching_snapshot_prefixes':epochs['latest_snapshot_matching_prefixes'],'address_overlap_alone_is_not_code_read_proof':True,'semantic_roles_closed':False,'report':'generated-copy-epoch-classification.json'},'remaining_integration_gates':['All direct/indirect generator entries and code/data observation epochs','Independent 386 table/length contract; preserve native 486 BSWAP routes','Generation/compaction overhead and Windows runtime benefit','Real Windows fault recovery, Ring3/COW, aliasing/concurrency and stability'],'reference_integrity':'preservation-verification-final.json','ISOs_changed':False,'strict_disks_changed':False,'tests_hidden':True,'new_QEMU_artifacts':False,'reports':{'Spanish':'SUPEROPT-ES.md','English':'SUPEROPT-EN.md'}}
(O/'CURRENT-STATE.json').write_text(json.dumps(state,indent=2,ensure_ascii=False),encoding='utf-8')
# Check local Markdown targets, retaining online links as references rather than fetching here.
broken=[]
for path in O.glob('*.md'):
    if '.pre-template-audit.' in path.name:continue
    for href in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
        href=href.split('#',1)[0].strip('<>')
        if not href or re.match(r'^[a-z]+://',href,re.I):continue
        # Existing reports can use absolute Windows targets; new relative links must resolve too.
        target=Path(href) if Path(href).is_absolute() else path.parent/href
        if not target.exists():broken.append({'report':path.name,'target':href})
(O/'documentation-link-check.json').write_text(json.dumps({'passed':not broken,'broken':broken},indent=2),encoding='utf-8')
print('Updated bilingual reports, current state, and local links;',len(broken),'unresolved links',flush=True)
# Whitelist documentation/source evidence; no guest disks, OS executables, ROM images or tokens.
files=set(O.glob('*.md'))
names=['CURRENT-STATE.json','finalization-checks.json','documentation-link-check.json','preservation-verification-final.json','template-constructor-rebuild-verification.json','recipe-runtime-comparison.json','recipe-CPU-selection-proof.json','matrix-harness-correction.json','all-segment-copy-observers.json','generated-copy-epoch-classification.json','generated-self-copy-overlaps.json','reserved-609-revalidation.json','reserved-609-metadata-revalidation.json','template-aware-resource-allocation.json','NE-template-runtime-analysis.json','NE-fastload-project-audit-classified.json','gangload-comparison.json','template-byte-veto-regressions.json','protected-template-registry.json','code-byte-observer-registry.json','space-read-reference-regressions.json','instrumentation-reclassification-current.json','memory-differential-analysis.json']
files.update(O/n for n in names if (O/n).exists());files.update((O/'source').glob('*.py'))
for folder in ['template-maps','space-map-template-aware','recipe-superopt']:
    for p in (O/folder).rglob('*'):
        if p.is_file() and (p.suffix.lower() in ['.json','.csv','.smt2','.md','.asm'] or p.name.endswith('.jsonl.gz')):files.add(p)
for p in O.glob('all-copy-observers-*.json'):files.add(p)
def contains_credential(value):
    if isinstance(value,dict):
        return any((re.search(r'(^|_)(token|password|api_key|secret|authorization)$',str(k),re.I) and isinstance(v,str) and v) or contains_credential(v) for k,v in value.items())
    if isinstance(value,list):return any(contains_credential(v) for v in value)
    return False
excluded_control_files=[]
for p in list(files):
    if re.search(r'(auth|token|request|response)',p.name,re.I) or (p.suffix=='.json' and contains_credential(json.loads(p.read_text(encoding='utf-8')))):
        files.remove(p);excluded_control_files.append(str(p.relative_to(O)))
manifest=[]
for p in sorted(files):manifest.append({'path':str(p.relative_to(O)).replace('\\','/'),'size':p.stat().st_size,'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest()})
(O/'documentation-bundle-manifest.json').write_text(json.dumps({'files':manifest,'excluded':['ISO images','guest disks','OS executables/DLLs','emulator executables','ROM binaries','RAM dumps','authentication tokens'],'excluded_control_file_names':excluded_control_files,'references_are_preserved_not_rebuilt_into_ISOs':True},indent=2),encoding='utf-8');files.add(O/'documentation-bundle-manifest.json')
archive=O/'DIBENG-recipe-audit-20261204.zip'
if archive.exists():
    i=1
    while (O/f'DIBENG-recipe-audit-20261204-{i}.zip').exists():i+=1
    archive=O/f'DIBENG-recipe-audit-20261204-{i}.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in sorted(files):z.write(p,p.relative_to(O))
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
print('Documentation bundle:',archive,'files',len(files),'bytes',archive.stat().st_size,flush=True)
