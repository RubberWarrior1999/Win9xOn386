from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp');s=(T/'win9x-multiply-plan.py').read_text()
s=s.replace("D=O/'plans'","D=O/'plans-v3'")
at=s.index('M={};K={}')
insertion='''
original_blocks=reader['blocks']
def trusted_blocks(row,b):
 bs=list(original_blocks(row,b))
 if row['format']=='PE':
  import pefile
  p=pefile.PE(data=b,fast_load=True);p.parse_data_directories(directories=[0]);nodes={}
  for block in bs:
   for a,size,mn,op in reader['mds'][32].disasm_lite(block['buffer'],block['base']):nodes[a]=(size,mn,op)
  seeds={p.OPTIONAL_HEADER.AddressOfEntryPoint};seeds.update(e.address for e in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])if not e.forwarder)
  reached=set();work=list(seeds)
  while work:
   a=work.pop()
   while a in nodes and a not in reached:
    reached.add(a);size,mn,op=nodes[a]
    if mn in ['ret','retf','iret','iretd','ud2','hlt','int','int3']:break
    if mn=='call'or mn.startswith(('j','loop')):
     try:target=int(op,0)
     except ValueError:target=None
     if target in nodes:work.append(target)
     if mn in ['jmp','ljmp']:break
    a+=size
  for block in bs:block['strong']=reached
 return bs
reader['blocks']=trusted_blocks
exec(compile((T/'win9x-status-liveness.py').read_text(),'strict-status-model','exec'),globals())
'''
s=s[:at]+insertion+s[at:]
# The shared status model includes potential memory/stack/privilege faults.
s=s.replace('read,kill=effects(i)','read,kill,known=model(i.mnemonic,i.op_str)')
s=s.replace("'basis':'Earlier all-successor proof for this exact boundary and changed status flags'","'basis':'Earlier normal-flow proof; strict local fault-aware proof required'")
a=s.index("  aa=alternatives(");z=s.index("  q['nominal_IMUL_formula_clocks']",a)
s=s[:a]+'''  established=site['boundary'].startswith('declared-entry')or site['address']in(blocks[site['block']]['strong']or set())
  q['boundary_established']=established
  if not established:q['decision']='Pending: execution boundary not established by entry/export/direct flow';plans.append(q);continue
  if site['relocation_overlap']:q['decision']='Rejected: original instruction overlaps loader relocation';plans.append(q);continue
  aa=alternatives(k,dst,src,width,mode);old_len=len(bytes.fromhex(site['bytes']));q['alternatives']=aa
'''+s[z:]
a=s.index("  established=site['boundary']",s.index("q['timing_qualification']"));z=s.index('  exact=[',a)
s=s[:a]+"  q['boundary_established']=established\n"+s[z:]
s=s.replace("(O/'planning-summary.json')","(O/'planning-summary-v3.json')")
exec(compile(s,'multiply-plan-v3','exec'),globals())
