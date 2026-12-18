"""Rooted predecessor evidence for the six exact Me loops; not an alias proof."""
from lab import *
import pefile,capstone,collections
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True
rs=json.loads((P/'r4/build.json').read_text());qs=json.loads((BASE/'helper-reintegration-queue.json').read_text())['pending_CMPXCHG'];out=[]
for name in ['ks.sys','nic1394.sys']:
    r=next(r for r in rs if r['system']=='me' and r['file']==name);raw=Path(r['source']).read_bytes();p=pefile.PE(data=raw)
    bounds=S.L.pe_boundaries({'format':'PE','path':r['source'],'sha256':r['source_sha256']},raw)
    pred=collections.defaultdict(set);instructions={}
    for a in bounds:
        i=next(md.disasm(p.get_data(a,15),a),None)
        if not i:continue
        instructions[a]=i
        if i.group(capstone.CS_GRP_RET) or i.mnemonic in ['iret','iretd','ud2']:continue
        targets=[]
        if i.mnemonic not in ['jmp','ljmp']:targets.append(a+i.size)
        if i.group(capstone.CS_GRP_JUMP) or i.group(capstone.CS_GRP_CALL):
            if i.operands and i.operands[0].type==capstone.x86.X86_OP_IMM:targets.append(i.operands[0].imm)
        for b in targets:
            if b in bounds:pred[b].add(a)
    exports={s.address:s.name.decode() if s.name else '#'+str(s.ordinal) for s in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])}
    roots={**exports,p.OPTIONAL_HEADER.AddressOfEntryPoint:'PE_DriverEntry'}
    for q in qs:
        if q['module']!=name or not q['same_size_candidate']:continue
        a=q['source_start'];todo=[a];seen=set();parent={}
        while todo and len(seen)<100000:
            node=todo.pop()
            if node in seen:continue
            seen.add(node)
            for prior in pred[node]:
                if prior not in seen:todo.append(prior);parent.setdefault(prior,node)
        paths=[]
        for root,label in roots.items():
            if root not in seen:continue
            node=root;chain=[];guard=set()
            while node!=a and node in parent and node not in guard and len(chain)<1000:
                guard.add(node);chain.append(hex(node));node=parent[node]
            paths.append({'root':label,'RVA':hex(root),'chain_to_site':chain+[hex(node)],'complete_to_site':node==a})
        out.append({'id':q['id'],'direct_predecessor_nodes':len(seen),'export_or_entry_roots':paths,'non_exported_indirect_callback_entries':'Not closed. A nearest preceding export is not treated as an owning function.','actual_NMI_route_found':False})
save('driver-writer-paths.json',{'sites':out,'scope':'PE entry/export/direct branch and call predecessor evidence only. It does not identify all aliases or every indirect callback writer; no NMI handler is inferred from an ordinary callback.','no_media_modified':True})
print([(x['id'],[p['root'] for p in x['export_or_entry_roots']]) for x in out])
