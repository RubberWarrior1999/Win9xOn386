"""Fresh byte/reference audit of the63 previously scoped padding intervals."""
from pathlib import Path
import json,sys,hashlib,struct,collections
O=Path(__file__).resolve().parent.parent;R=O.parent.parent
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
import pefile,capstone as C
from capstone.x86 import *
allocation=json.loads((O/'template-aware-resource-allocation.json').read_text());groups=collections.defaultdict(list)
for r in allocation['regions']:groups[r['source_certificate']].append(r)
modules=[]
for filename,regions in groups.items():
    cert=json.loads(Path(filename).read_text());latest=cert['latest_zero_growth_initializer'];path=Path(latest['file']);raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest();assert digest==latest['sha256']==regions[0]['module_sha256']
    pe=pefile.PE(data=raw);base=pe.OPTIONAL_HEADER.ImageBase;image=pe.get_memory_mapped_image();md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True;md.skipdata=True
    instructions=[]
    for s in pe.sections:
        if s.Characteristics&0x20000000:instructions.extend(i for i in md.disasm(s.get_data(),s.VirtualAddress) if i.id)
    targets=set();reads=[];indirect=[]
    for i in instructions:
        if (i.group(C.CS_GRP_JUMP) or i.group(C.CS_GRP_CALL)) and i.operands and i.operands[0].type==X86_OP_IMM:targets.add(i.operands[0].imm)
        for op in i.operands:
            if op.type!=X86_OP_MEM or i.mnemonic=='lea' or not op.access&C.CS_AC_READ:continue
            if not op.mem.base and not op.mem.index:reads.append((i.address,op.mem.disp-base,op.size))
            else:indirect.append(i.address)
    exports=[e.address for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if not e.forwarder] if hasattr(pe,'DIRECTORY_ENTRY_EXPORT') else []
    fixups=[e.rva for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]) for e in block.entries if e.type]
    results=[]
    for r in regions:
        lo,hi=r['start'],r['end'];body=image[lo:hi];assert len(body)==hi-lo
        literal=[]
        for value in range(lo,hi):
            for kind,v in [('RVA',value),('VA',base+value)]:
                pattern=struct.pack('<I',v);at=raw.find(pattern)
                while at>=0:literal.append({'file_offset':at,'kind':kind,'value':v});at=raw.find(pattern,at+1)
        direct=[p for p in targets if lo<=p<hi];export=[p for p in exports if lo<=p<hi];reloc=[p for p in fixups if lo<=p<hi];code_reads=[{'instruction_RVA':p,'target_RVA':v,'width':n} for p,v,n in reads if lo<v+n and v<hi]
        declared=any(x['start']==lo and x['end']==hi for x in latest['unoccupied_patch_padding'])
        results.append({'id':r['id'],'start':lo,'end':hi,'bytes':body.hex(),'sha256':hashlib.sha256(body).hexdigest(),'matches_producer_unoccupied_interval':declared,'direct_targets':direct,'exports':export,'base_fixups':reloc,'literal_pointer_matches_all_byte_alignments':literal,'absolute_code_read_matches':code_reads,'original_module_hash_verified':True,'no_detected_reference_conflict':not(direct or export or reloc or literal or code_reads),'read_copy_global_closure':False,'reusable_globally':False,'reason':'The producer-owned interval and known references were rechecked. Computed code reads/copies outside that finite producer scope remain unclosed; absence of literal pointers is not proof of their absence.'})
    modules.append({'system':cert['system'],'module':cert['module'],'path':str(path),'sha256':digest,'legacy_scope':regions[0]['certification_scope'],'executable_sections_linear_disassembly_is_candidates_only':True,'decoded_instructions':len(instructions),'indirect_memory_read_sites_not_closed':len(set(indirect)),'regions':results})
summary={'modules':len(modules),'regions':sum(len(x['regions']) for x in modules),'bytes':sum(r['end']-r['start'] for x in modules for r in x['regions']),'reference_conflicts_found':sum(not r['no_detected_reference_conflict'] for x in modules for r in x['regions']),'globally_recertified_bytes':0,'bytes_reused':0}
assert summary['regions']==63 and summary['bytes']==609
(O/'reserved-609-revalidation.json').write_text(json.dumps({'summary':summary,'modules':modules,'old_certificates_modified':False,'current_allocation_quarantine_retained':True},indent=2),encoding='utf-8')
print('Revalidated63 regions/609 bytes:',summary,flush=True)
