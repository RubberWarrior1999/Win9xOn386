"""Offline, read-only differential analysis of the signed memory experiments."""
from pathlib import Path
import json,gzip,struct,sys,collections
O=Path(__file__).resolve().parent.parent
P=O.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import capstone as C
FIELDS=json.loads((O/'emulator-context/layout.json').read_text())['fields']
DIS={m:C.Cs(C.CS_ARCH_X86,m) for m in [C.CS_MODE_16,C.CS_MODE_32]}
def ctx(a):return dict(zip(FIELDS,a))
def hx(x):return f'{x:08X}'
def instruction(d):
    raw=struct.pack('<8I',*[d[f'code_u32_{i}'] for i in range(8)])
    mode=C.CS_MODE_32 if d['cs_ar_high']&0x40 else C.CS_MODE_16
    ins=next(iter(DIS[mode].disasm(raw,d['pc'],count=1)),None)
    return f"{d['cs']:04X}:{d['pc']:08X} "+(f'{ins.bytes.hex()} {ins.mnemonic} {ins.op_str}' if ins else raw[:15].hex())
def prev_instruction(a):
    raw=struct.pack('<4I',*a[20:24]);mode=C.CS_MODE_32 if a[4]&0x40 else C.CS_MODE_16
    ins=next(iter(DIS[mode].disasm(raw,a[2],count=1)),None)
    return f'{a[0]:04X}:{a[2]:08X} '+(f'{ins.bytes.hex()} {ins.mnemonic} {ins.op_str}' if ins else raw.hex())
def loadlines(p):
    with gzip.open(p,'rt',encoding='utf-8') as f:return [json.loads(s) for s in f]
def save(n,v):(O/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
report={}
for tag in ['dlc-original','dlc-modified','am386-modified','am386-vga']:
    case=O/'memory-differential'/tag
    events=json.loads((case/'PF-events.json').read_text())['events']
    changes=loadlines(case/'PTE-changes.jsonl.gz')
    prep=json.loads((case/'preparation.json').read_text());layout=prep['DIBENG_layout']
    result=json.loads((case/'results.json').read_text())
    out={'outcome':result['outcome'],'completed_phases':result['completed_phases'],
         'total_copy_PFs':len(events),'resumed_same_context':sum(e['resumed_same_context'] for e in events),
         'unresumed_events':[],'segment5_layout':layout,'target_events':[]}
    for e in events:
        d=ctx(e['origin'])
        if not e['resumed_same_context']:
            out['unresumed_events'].append({'id':e['id'],'instruction':instruction(d),'CR2':hx(d['cr2']),'EAX':hx(d['eax']),'error':d['error']})
        if d['eax'] not in [0xdef0,0xe51c]:continue
        row={'id':e['id'],'instruction':instruction(d),'origin':d,'IDT14_gate':e['IDT14_gate'],
             'entry_instruction':instruction(ctx(e['entry'])) if e['entry_seen'] else None,
             'entry_frame':e['entry_frame'],'resumed_same_context':e['resumed_same_context'],
             'handler_instructions':e['handler_instructions'],
             'tables':{k:e[k] for k in ['entry_tables','resume_tables','other_tables','final_tables','adjacent_before','adjacent_after','adjacent_final']}}
        target=d['fault_PTE_address']
        history=[x for x in changes if x['cell']==target]
        row['PTE_history']=[{'kind':x['kind'],'old':hx(x['old']),'new':hx(x['new']),'role':x['role'],
          'PF_event':x['PF_event'],'serial':x['serial'],'previous_instruction':prev_instruction(x['previous']),
          'previous_registers':dict(zip(['eax','ecx','edx','ebx','esp','ebp','esi','edi'],x['previous'][12:20])),
          'previous_bases':dict(zip(['ds','es','ss','fs','gs'],x['previous'][7:12]))} for x in history]
        out['target_events'].append(row)
    cache=json.loads((case/'cache-owner-samples.json').read_text())
    if cache['captured']:
        f=Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes()
        matches=[]
        for off,a in zip([0,0x100,0x7020],cache['samples']):
            live=struct.pack('<16I',*a);expected=f[cache['file_start']+off:cache['file_start']+off+64]
            matches.append({'offset':off,'equal':live==expected,'equal_bytes':sum(x==y for x,y in zip(live,expected)),
                            'live':live.hex(),'file':expected.hex()})
        out['cache_fingerprint']={'predicted_base':hx(cache['predicted_base']),
          'predicted_end':hx(cache['predicted_base']+cache['file_length']),
          'length':cache['file_length'],'samples':matches}
    traces={}
    for name in ['handler-large-copy','handler-terminal-source']:
        scope=json.loads((case/(name+'-scope.json')).read_text()); records=loadlines(case/(name+'.jsonl.gz'))
        lines=[]
        for i,a in enumerate(records):
            d=ctx(a);lines.append(f'{i:04d} '+instruction(d)+' | '+ ' '.join(f'{k}={d[k]:08X}' for k in ['cr2','cr3','eax','ecx','edx','ebx','esp','ebp','esi','edi']))
        (case/(name+'-decoded.txt')).write_text('\n'.join(lines)+'\n',encoding='utf-8')
        traces[name]={'scope':scope,'first':lines[:12],'last':lines[-12:]}
    out['traces']=traces
    report[tag]=out
save('memory-differential-analysis.json',report)
for tag,d in report.items():
    print(tag,d['outcome'],'PF',d['total_copy_PFs'],'recovered',d['resumed_same_context'])
    for e in d['target_events']:
        x=e['origin'];print(' ',e['id'],e['instruction'],'CR2',hx(x['cr2']),'error',x['error'],'resumed',e['resumed_same_context'],'history',len(e['PTE_history']))
    if 'cache_fingerprint' in d:print(' cache',d['cache_fingerprint']['predicted_base'],[(s['offset'],s['equal'],s['equal_bytes']) for s in d['cache_fingerprint']['samples']])
