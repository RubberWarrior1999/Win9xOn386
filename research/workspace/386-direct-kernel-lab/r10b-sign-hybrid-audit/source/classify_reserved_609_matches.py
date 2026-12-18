from pathlib import Path
import json,sys,struct
O=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(O.parent.parent/'xp486-cpuid/tools/python'))
import pefile,capstone as C
p=O/'reserved-609-revalidation.json';report=json.loads(p.read_text());classified=0;pending=0
for module in report['modules']:
    if not any(r['literal_pointer_matches_all_byte_alignments'] for r in module['regions']):continue
    raw=Path(module['path']).read_bytes();pe=pefile.PE(data=raw);base=pe.OPTIONAL_HEADER.ImageBase
    reloc={pe.get_offset_from_rva(e.rva) for b in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]) for e in b.entries if e.type==3}
    md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True;md.skipdata=True;instructions=[]
    for section in pe.sections:
        if section.Characteristics&0x20000000:instructions.extend(i for i in md.disasm(section.get_data(),section.VirtualAddress) if i.id)
    for r in module['regions']:
        for match in r['literal_pointer_matches_all_byte_alignments']:
            at=match['file_offset'];rva=pe.get_rva_from_offset(at);value=match['value']
            if at in reloc and match['kind']=='RVA' and not r['start']<=value-base<r['end']:
                match.update(classification='HIGHLOW-relocated VA, not an RVA into padding',actual_target_RVA=value-base,actual_target_hex=hex(value-base),confirmed_padding_reference=False);classified+=1
            else:
                instruction=next((i for i in instructions if i.address<=rva<i.address+i.size),None)
                if instruction and instruction.group(C.CS_GRP_JUMP) and rva!=instruction.address+instruction.encoding.imm_offset:
                    match.update(classification='Coincidence spanning jump opcode and displacement; not a pointer field',instruction_RVA=instruction.address,instruction=instruction.mnemonic+' '+instruction.op_str,actual_control_target=instruction.operands[0].imm,confirmed_padding_reference=False);classified+=1
                else:match['classification']='unclosed literal semantics';pending+=1
        r['no_detected_reference_conflict']=not(r['direct_targets'] or r['exports'] or r['base_fixups'] or r['absolute_code_read_matches'] or any(x.get('confirmed_padding_reference',True) for x in r['literal_pointer_matches_all_byte_alignments']))
report['summary'].update(regions_with_initial_numeric_matches=report['summary'].pop('reference_conflicts_found',report['summary'].get('regions_with_initial_numeric_matches',0)),classified_numeric_occurrences=classified,unclosed_numeric_occurrences=pending,confirmed_reference_conflicts=sum(not r['no_detected_reference_conflict'] for m in report['modules'] for r in m['regions']))
report['cross_module_budget_note']='All609 bytes belong to1394BUS.SYS and ACPI.SYS across three systems, not to DIBENG. They cannot be pooled into a DIBENG budget.'
report['numeric_matches_are_not_automatically_pointer_references']=True
p.write_text(json.dumps(report,indent=2),encoding='utf-8')
print('609-byte numeric-reference classification',report['summary'],flush=True)
