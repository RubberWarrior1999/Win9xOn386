"""Separate actual Windows Me evidence from a synthetic adversarial NMI writer."""
from lab import *
import pefile,capstone,collections,struct
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True
records=json.loads((P/'r4/build.json').read_text())
queue=json.loads((BASE/'helper-reintegration-queue.json').read_text())['pending_CMPXCHG']
out=[]
for name in ['ks.sys','nic1394.sys']:
    rec=next(r for r in records if r['system']=='me' and r['file']==name)
    raw=Path(rec['source']).read_bytes();assert sha(rec['source'])==rec['source_sha256']
    p=pefile.PE(data=raw);base=p.OPTIONAL_HEADER.ImageBase
    row={'format':'PE','path':rec['source'],'sha256':rec['source_sha256'],'name':name,'system':'me'}
    strong=S.L.pe_boundaries(row,raw)
    imports={i.address:(d.dll.decode(),i.name.decode() if i.name else '#'+str(i.ordinal)) for d in p.DIRECTORY_ENTRY_IMPORT for i in d.imports}
    important=[];privileged=[];vxd=[]
    for at in sorted(strong):
        ins=next(md.disasm(p.get_data(at,15),at),None)
        if not ins:continue
        if ins.mnemonic in ['call','jmp'] and ins.operands and ins.operands[0].type==capstone.x86.X86_OP_MEM:
            op=ins.operands[0].mem
            if not op.base and not op.index and op.disp in imports:
                dll,api=imports[op.disp]
                if any(x in api.lower() for x in ['nmi','register','initialize','synchronize','callback','dpc','timer','workitem']):
                    important.append({'RVA':hex(at),'API':dll+'!'+api,'bytes':bytes(ins.bytes).hex()})
        if ins.mnemonic in ['lidt','sidt','out','outsb','outsd','cli','sti'] or ins.mnemonic=='int' and ins.op_str in ['2','0x2']:
            privileged.append({'RVA':hex(at),'instruction':ins.mnemonic+' '+ins.op_str})
        if p.get_data(at,2)==b'\xcd\x20':vxd.append(hex(at))
    sites=[]
    for q in queue:
        if q['module']!=name or not q['same_size_candidate']:continue
        s=next(s for s in rec['sites'] if s['head']==q['source_start'])
        after=[{'RVA':hex(i.address),'instruction':i.mnemonic+' '+i.op_str,'bytes':bytes(i.bytes).hex()} for i in md.disasm(p.get_data(s['resume'],64),s['resume'])]
        sites.append({'id':q['id'],'head_RVA':hex(s['head']),'resume_RVA':hex(s['resume']),'rooted_direct_flow_boundary':s['head'] in strong,'original_loop':s['original_loop'],'continuation':after,'writer_from_raw_NMI_identified':False,'NMI_exclusion_proved_for_all_installed_VxDs':False,'alias_and_callback_closure':'open; pointer-based target/operand structures require allocation, publication and every callback writer to be resolved'})
    out.append({'module':name,'source':rec['source'],'sha256':rec['source_sha256'],'rooted_boundaries':len(strong),'NMI_named_imports':[api for dll,api in imports.values() if 'nmi' in api.lower()],'VMM_INT20_calls_at_rooted_boundaries':vxd,'registration_and_deferred_execution_import_calls':important,'privileged_or_NMI_instructions':privileged,'sites':sites})

ntkern=P/'full-audit/stock/me/WIN_20/ntkern.vxd';raw=ntkern.read_bytes()
names=['KeRegisterNmiCallback','KeDeregisterNmiCallback','InterlockedCompareExchange','KeInitializeDpc','KeSynchronizeExecution']
result={'modules':out,'NTKERN_name_inventory':{'path':str(ntkern),'sha256':sha(ntkern),'format_signature':raw[struct.unpack_from('<I',raw,60)[0]:][:2].decode('ascii'),'name_byte_occurrences':{n:raw.count(n.encode()) for n in names},'scope':'Name-string evidence only, not proof that an ordinal, forwarded, dynamic or private NMI interface is absent.'},
 'actual_NMI_writer_found':False,
 'generic_counterexamples_are_reachable_Windows_Me_traces':False,
 'DDK_contract':{'source':'https://www.pcjs.org/documents/books/mspl13/win/w3ddkvxd/','scope':'Historical Microsoft VMM DDK contract, not a disassembly proof of Windows Me implementation','raw_NMI':'May touch its own locked local VxD data; may not call VMM services or manipulate arbitrary VM/foreign memory. Therefore invoking ordinary WDM/NDIS callbacks from raw NMI is not a supported route.','deferred_NMI_event':'Distinct from the raw NMI interrupt; registration of an event is not evidence that the event executes inside a CLI-protected critical interval.'},
 'classification':{'generic_adversarial_model':'Injected writes to target and/or operand at an arbitrary instruction boundary demonstrate the missing environmental assumption. They do not identify a stock Windows Me writer.','supported_Windows_Me_driver_contract':'No NMI registration import or rooted INT20 registration was found in these two PE modules. Their observed interfaces are WDM/NDIS, DPC/timer/work-item/interrupt synchronization. No actual raw-NMI writer of the six structures was identified.','still_open':'All installed VxD raw-NMI chains, private/dynamic hooks, debugger callbacks, object aliases, third-party drivers, DMA and fault-recovery contracts are not exhaustively closed. Absence of a named import is not absence of all possible writers.'},
 'acceptance':'Remove the claim that a real Windows Me NMI writer has been demonstrated. Keep six candidates pending other contracts; neither CLI alone nor a retry alone proves atomicity.',
 'no_driver_or_ISO_modified':True}
save('NMI-reachability.json',result)
print([(m['module'],len(m['registration_and_deferred_execution_import_calls']),len(m['sites']),m['NMI_named_imports'],m['VMM_INT20_calls_at_rooted_boundaries']) for m in out])
