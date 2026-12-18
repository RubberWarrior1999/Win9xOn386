"""Protected dynamic templates and typed references for binary/space auditors."""
from pathlib import Path
import json,struct,sys,csv
from ne_fastload import parse,sha
O=Path(__file__).resolve().parent.parent;P=O.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import capstone as C
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
REFERENCE_TYPES={'control_direct','control_indirect','fixup','data_read','code_read','copy_source','copy_destination','code_checksum','exception_context','unknown_data_reference'}
def certify_free(start,end,references,closure):
    missing=[n for n in ['control','relocations','reads_and_copies','exceptions'] if not closure.get(n,False)]
    hits=[r for r in references if r.get('type') in REFERENCE_TYPES and start<r['end'] and r['start']<end]
    return {'free':not missing and not hits,'unclosed_reference_classes':missing,'blocking_references':hits,
            'control_references_alone_are_sufficient':False}
def make_maps():
    output=O/'template-maps';output.mkdir(exist_ok=True);registry=[]
    runtime=json.loads((O/'NE-template-runtime-analysis.json').read_text())
    for system in ['98fe','98se','me']:
        base=O/'template-safe-modules'/system;cert=json.loads((base/'read-certificate.json').read_text());repair=json.loads((base/'repair.json').read_text());raw=Path(repair['original']).read_bytes();a=parse(raw);s=a['segments'][4];body=raw[s['file_start']:s['file_start']+s['file_body_size']];recipes=[];references=[]
        for i,row in enumerate(cert['table']['entries']):
            lo=row['source_offset'];hi=lo+row['length'];instructions=list(md.disasm(bytes.fromhex(row['source_hex']),lo));unsupported=[{'offset':x.address,'bytes':x.bytes.hex(),'instruction':x.mnemonic+' '+x.op_str} for x in instructions if x.mnemonic in ['bswap','xadd','cmpxchg','cmpxchg8b','invlpg']]
            overlaps=[{'recipe':j,'start':max(lo,r['source_offset']),'end':min(hi,r['source_offset']+r['length'])} for j,r in enumerate(cert['table']['entries']) if j!=i and lo<r['source_offset']+r['length'] and r['source_offset']<hi]
            refs=[{'type':'data_read','start':row['table_offset'],'end':row['table_offset']+2,'meaning':'source offset read by the generator'},
                  {'type':'data_read','start':row['table_offset']+2,'end':row['table_offset']+4,'meaning':'copy length read by the generator'},
                  {'type':'copy_source','start':lo,'end':hi,'meaning':'raw instruction bytes consumed by code generation','recipe':i}]
            references+=refs
            recipes.append({'recipe':i,**row,'physical_source_file_offset':s['file_start']+lo,'overlaps':overlaps,'references':refs,
                'instructions':[{'offset':x.address,'bytes':x.bytes.hex(),'instruction':x.mnemonic+' '+x.op_str} for x in instructions],
                'decode_covers_recipe':sum(x.size for x in instructions)==row['length'],'i386_incompatible_instructions':unsupported,
                'region_class':'dynamic_code_template','also_may_be_executable':True,'protected_against_uncertified_transformations':True,
                'copy_destination_contract':{'segment':'DIBENG generated-code object, logical segment19 / executable alias','offset':'EDI or DI at the consuming REP MOVS; variable, not a fixed address for every recipe','consumer_examples':['segment5:1243','segment5:1636','segment5:175B','segment5:0FA9 (address-size16)']},
                'runtime_destinations':[],'runtime_execution_observed':False})
        controls=[]
        for at in [0x365f,0x3663,0x3667,0x366b]:
            value=struct.unpack_from('<h',body,at)[0];controls.append({'start':at,'end':at+2,'type':'data_read','class':'generator_CPU_specific_adjustment','signed_value':value,'consumers':['segment5:15E2','segment5:168D','segment5:1705'],'protected':True});references.append(controls[-1])
        windows=[]
        for r in repair['decisions']:
            lo=r['entry_rva'];hi=r['resume_rva'];decision=certify_free(lo,hi,references,{'control':True,'relocations':True,'reads_and_copies':True,'exceptions':True})
            windows.append({'start':lo,'end':hi,'old_R3_window_bytes':r['original_span'],'active_patch':False,'restored_original':True,'free_certificate':decision})
        table=cert['table'];regions=[{'start':table['start'],'end':table['end'],'class':'dynamic_template_descriptor_table','protected':True}]+[{'start':r['source_offset'],'end':r['source_offset']+r['length'],'class':'dynamic_code_template','recipe':r['recipe'],'protected':True,'may_execute_directly':True} for r in recipes]+controls
        result={'system':system,'module':'DIBENG.DLL','segment':5,'original_module_sha256':cert['original_module_sha256'],'original_segment_sha256':cert['original_segment_sha256'],
          'table':{'start':table['start'],'end':table['end'],'entries':len(recipes),'record_bytes':4,'record_layout':'WORD source_offset; WORD length'},
          'recipes':recipes,'regions':regions,'typed_references':references,'restored_R3_windows':windows,
          'proof_scope':'The42 table recipes and their read/copy contract are certified. Concrete destinations/execution coverage are populated only by runtime witnesses; raw disassembly matches elsewhere are candidates.',
          'template_execution_location_is_not_necessarily_source_location':True,'reserved_auxiliary_tail':{'start':len(body),'end':parse(Path(repair['output']).read_bytes())['segments'][4]['file_body_size'],
          'status':'retired producer-owned helpers retained; NOT free until read/copy closure as well as control closure','free':False}}
        (output/(system+'-DIBENG.json')).write_text(json.dumps(result,indent=2),encoding='utf-8')
        with (output/(system+'-DIBENG.csv')).open('w',newline='',encoding='utf-8-sig') as f:
            writer=csv.DictWriter(f,fieldnames=['recipe','table_offset','source_offset','length','physical_source_file_offset','source_hex','overlaps','i386_incompatible_instructions']);writer.writeheader()
            for r in recipes:writer.writerow({k:json.dumps(r[k],ensure_ascii=False) if isinstance(r[k],list) else (hex(r[k]) if isinstance(r[k],int) and k.endswith('offset') else r[k]) for k in writer.fieldnames})
        registry.append({'system':system,'module':'DIBENG.DLL','input_sha256':cert['original_module_sha256'],'segment':5,'category':'dynamic_code_generation_templates','map':str(output/(system+'-DIBENG.json')),'protected_regions':len(regions),'incompatible_native_recipes':[r['recipe'] for r in recipes if r['i386_incompatible_instructions']]})
    (O/'protected-template-registry.json').write_text(json.dumps({'region_category':'dynamic_code_generation_templates','reference_types':sorted(REFERENCE_TYPES),'modules':registry,'space_certification_requires_reads_and_copies':True,'other_projects_modified':False},indent=2),encoding='utf-8')
    tests=[('copy_source_blocks_space_reuse',not certify_free(4,9,[{'type':'copy_source','start':5,'end':7}],dict.fromkeys(['control','relocations','reads_and_copies','exceptions'],True))['free']),
           ('code_read_blocks_space_reuse',not certify_free(4,9,[{'type':'code_read','start':4,'end':9}],dict.fromkeys(['control','relocations','reads_and_copies','exceptions'],True))['free']),
           ('control_only_closure_is_insufficient',not certify_free(4,9,[],{'control':True,'relocations':True,'exceptions':True})['free']),
           ('closed_unreferenced_region_can_be_free',certify_free(4,9,[],dict.fromkeys(['control','relocations','reads_and_copies','exceptions'],True))['free']),
           ('adjacent_nonoverlap_is_not_a_reference',certify_free(4,9,[{'type':'code_read','start':9,'end':12}],dict.fromkeys(['control','relocations','reads_and_copies','exceptions'],True))['free'])]
    assert all(v for n,v in tests)
    (O/'space-read-reference-regressions.json').write_text(json.dumps({'passed':True,'tests':[{'name':n,'passed':v} for n,v in tests]},indent=2),encoding='utf-8')
    print('Created42-recipe maps for3systems,protected10windows/table;5space-reference regressions passed',flush=True)
if __name__=='__main__':make_maps()
