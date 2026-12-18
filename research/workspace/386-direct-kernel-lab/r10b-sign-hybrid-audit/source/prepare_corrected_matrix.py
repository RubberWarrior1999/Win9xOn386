"""New harness revision: mirrored source origins31, never overwrite old trials."""
from pathlib import Path
import json
O=Path(__file__).resolve().parent.parent
parts='''import matrix_guest_progress as previous
initialize=previous.initialize
FORMATS=previous.FORMATS
def code(d,call,hdc,rec4):
    seq=previous.code(d,call,hdc,rec4)
    # Source pixels of a negative32 extent start at31, not at32. Both
    # positive destination extents remain32. Stack order is unchanged.
    marker=['push 0xcc0020','push -32','push -32','push 32','push 32']
    hits=0
    for i in range(len(seq)-len(marker)+1):
        if seq[i:i+len(marker)]==marker:
            seq[i+3:i+5]=['push 31','push 31'];hits+=1
    assert hits==1
    # Synchronize prior GDI work before directly writing newly selected bits.
    for label in ['mx_src_selected:','mx_dst_selected:']:
        i=seq.index(label);seq.insert(i+1,call('GdiFlush'))
    return seq
'''
(O/'source/matrix_guest_corrected.py').write_text(parts,encoding='utf-8')
s=(O/'source/build_matrix_guest.py').read_text().replace('import matrix_guest_parts as MATRIX','import matrix_guest_corrected as MATRIX').replace('guest-matrix','guest-matrix-corrected').replace('generated_matrix_builder.py','generated_matrix_corrected_builder.py')
exec(compile(s,'build-corrected-matrix','exec'),dict(__file__=__file__,__name__='__main__'))
s=(O/'source/prepare_memory_controls.py').read_text()
before="[('dlc-original','cx486dlc','cl_gd5422_migrated_isa',stock),('dlc-modified','cx486dlc','cl_gd5422_migrated_isa',r3),('am386-modified','am386dx','cl_gd5422_migrated_isa',r3),('am386-vga','am386dx','vga',r3)]"
after="[('original-am386','am386dx','cl_gd5422_migrated_isa',stock),('safe-am386','am386dx','cl_gd5422_migrated_isa',O/'build-template-safe-ne/native/98fe/dibeng.dll'),('original-dlc','cx486dlc','cl_gd5422_migrated_isa',stock),('safe-dlc','cx486dlc','cl_gd5422_migrated_isa',O/'build-template-safe-ne/native/98fe/dibeng.dll')]"
assert before in s
s=s.replace(before,after).replace("/'memory-differential'","/'recipe-corrected'").replace("'memory-differential/preparation.json'","'recipe-corrected/preparation.json'").replace("O/'guest-signed/BENCH.EXE'","O/'guest-matrix-corrected/BENCH.EXE'")
exec(compile(s,'prepare-corrected-matrix-controls','exec'),dict(__file__=__file__,__name__='__main__'))
c=(O/'source/recipe_progress.py').read_text().replace("/'recipe-progress'","/'recipe-corrected'")
(O/'source/recipe_corrected.py').write_text(c,encoding='utf-8')
from lab import z3
q=z3.Int('pixel_index');solver=z3.Solver();solver.add(q>=0,q<32,z3.Or(31-q<0,31-q>=32));assert solver.check()==z3.unsat
(O/'matrix-harness-correction.json').write_text(json.dumps({'old_source_origin':[32,32],'new_source_origin':[31,31],'source_extents':[-32,-32],'destination_origin':[0,0],'destination_extents':[32,32],'in_bounds_pixel_sequence_proof':str(solver.check()),'SMT_query':solver.sexpr(),'GdiFlush_before_direct_writes':True,'old_trials_retained':True,'new_folder':'recipe-corrected','origin_reference':'https://raw.githubusercontent.com/reactos/reactos/master/modules/rostests/apitests/gdi32/StretchBlt.c','GdiFlush_reference':'https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-createdibsection','earlier_matrix_data_not_promoted_as_functional_comparison':True},indent=2),encoding='utf-8')
print('Prepared corrected in-bounds matrix,4 new private controls; prior results retained',flush=True)
