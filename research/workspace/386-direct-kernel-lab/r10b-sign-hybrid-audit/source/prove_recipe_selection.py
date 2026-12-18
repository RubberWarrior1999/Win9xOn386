from pathlib import Path
import sys,json
O=Path(__file__).resolve().parent.parent;P=O.parent
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3 as Z
flags=Z.BitVec('WINFLAGS',16);old=Z.BitVec('old_EAX',32)
# MOV AX,__WINFLAGS preserves the upper half. AND EAX,4 clears it.
mov=Z.Concat(Z.Extract(31,16,old),flags);masked=mov & Z.BitVecVal(4,32)
choice=Z.If(masked==0,Z.BitVecVal(1,32),Z.BitVecVal(0,32))
checks=[]
for name,condition,expect in [('386_bit_set',flags&4!=0,0),('386_bit_clear',flags&4==0,1)]:
    s=Z.Solver();s.add(condition,choice!=expect);status=str(s.check());assert status=='unsat';checks.append({'precondition':name,'expected_choice':expect,'result':status,'query':s.to_smt2()})
maps=json.loads((O/'template-maps/98fe-DIBENG.json').read_text());pairs=[]
for row in maps['recipes']:
    if not row['i386_incompatible_instructions']:continue
    index=row['recipe'];prior=maps['recipes'][index-1];assert not prior['i386_incompatible_instructions']
    pairs.append({'compatible_386_recipe':index-1,'native_486_recipe':index,
      'compatible_offset':prior['source_offset'],'compatible_length':prior['length'],'compatible_hex':prior['source_hex'],
      'native_offset':row['source_offset'],'native_length':row['length'],'native_hex':row['source_hex'],
      'compatibility_scope':'Existing original recipes; not a newly synthesized instruction replacement. Flags inside different recipes are not asserted identical outside their full generator context.'})
out={'proofs':checks,'existing_alternative_pairs':pairs,'local_selector_proved_for_all_16bit_WINFLAGS_and_old_upper_register_bits':True,
 'observed_loaded_values':{'Am386':0x825,'Cx486DLC':0x829},'observed_import':'KERNEL ordinal178 (__WINFLAGS)',
 'selector_instruction_sites':{'segment5':[0x15c4,0x1621,0x166f,0x16e7,0x1746],'segment4':[0x8e5]},
 'selection_effect':'WF_CPU386 bit0004 set selects choice0; clear selects choice1. Adjacent descriptor addresses differ4bytes.',
 'auxiliary_signed_read_offsets':[0x365f,0x3663,0x3667,0x366b],
 'full_CFG_claim':False,'scope':'Local selection equivalence and original table pairing are proved. Runtime recipe coverage and complete destination/patching contracts are audited separately; no new template expansion is approved here.'}
(O/'recipe-CPU-selection-proof.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print('Two UNSAT selector proofs,ten existing386/native recipe pairs',flush=True)
