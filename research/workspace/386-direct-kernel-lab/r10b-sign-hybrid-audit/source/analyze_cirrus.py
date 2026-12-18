from lab import *
import struct
def load(rel):
    p=O/rel;return json.loads(p.read_text(encoding='utf-8')) if p.exists() else None
geometry=[]
for system,item in json.loads((O/'fastload-repair/patches.json').read_text()).items():
    p=Path(item['source']);b=p.read_bytes();h=struct.unpack_from('<I',b,60)[0];shift=struct.unpack_from('<H',b,h+0x32)[0];table=h+struct.unpack_from('<H',b,h+0x22)[0];sec,size,flags,alloc=struct.unpack_from('<4H',b,table+32);start,length=struct.unpack_from('<HH',b,h+0x38)
    geometry.append({'system':system,'source':str(p),'source_sha256':sha(p),'segment5_file_start':sec<<shift,'segment5_size':size,'segment5_flags':hex(flags),'fastload_flag':bool(b[h+0x37]&8),'fastload_start':start<<shift,'fastload_end':(start+length)<<shift,'segment5_in_fastload_range':(start<<shift)<=(sec<<shift) and (sec<<shift)+size<=((start+length)<<shift),'repair':item})
checks=[]
for tag in ['old','trace1','trace2']:
    j=load(f'instrumentation-controls/{tag}/results.json')
    if j:checks.append({k:v for k,v in j.items() if k!='faults'})
pairs=[]
for series in ['cirrus-pair','mode8-pair','mode8-r2-pair','mode8-r2-retry','fastload-controls']:
    folder=O/series
    if not folder.exists():continue
    for case in folder.iterdir():
        if not case.is_dir():continue
        result=load(str(case.relative_to(O)/'trace-results.json'))
        if not result:continue
        faults=result['faults']['faults'];last=load(str(case.relative_to(O)/'last-target-PF.json'));phases=load(str(case.relative_to(O)/'phase-frequencies.json'));display=load(str(case.relative_to(O)/'executed-display-code.json'))
        pairs.append({'case':str(case.relative_to(O)),'cpu':result['info']['cpu_family'],'ready':result['benchmark_ready'],'stop_reason':result.get('stop_reason','time_limit'),'guest_ms':result['elapsed_guest_ms'],'fault_unique_capacity':128,'unique_faults_retained':len(faults),'faults_dropped':result['faults']['dropped'],'first_UD':next((f for f in faults if f['vector']==6),None),'last_targeted_PF':last,'display_caps':load(str(case.relative_to(O)/'display-caps.json')),'qualified_executed_display_entries':[{k:t[k] for k in ['module','segment','offset','qualified_entries','sha256']} for t in display or [] if t['qualified_entries']],'phase_count':len(phases or []),'API_errors':[r['API_errors'] for r in phases or []]})
result={'instrumentation_controls':checks,'trials':pairs,'NE_geometry':geometry,
 'first_observed_CPU_exception_divergence':{'instruction_address':'06DD:118A in the captured real-mode startup','opcode_hex':'0F A6 CA','Am386':'#UD observed, CR3=0','Cx486DLC':'No matching #UD in the paired first-occurrence records','interpretation':'Early CPU-detection/probe candidate. Not demonstrated to be the first causal Cirrus-driver divergence; do not patch it as a performance site without diagnostic-purpose and code-owner closure.'},
 'common_failure':{'module':'KRNL386.EXE','segment':1,'offset':'0x14F9','instruction':'REP MOVSD','opcode_prefix_hex':'F3 66 A5','source_identification':'32-byte post-run instruction window matched stock FE KRNL386 segment1:14F9. It was not found in the Cirrus driver or DIBENG.','r2_final_context':'Same full GPRs, DS/ES/SS bases, CR2=801EAFF0 and PF error4 on Am386 and Cx486DLC. Count=E51C bytes exactly matches the R3-modified DIBENG segment5. Read not-present fault, not an unsupported arithmetic instruction.','hypothesis':'R3 appended the expanded segment5 outside the retained fast-load area while retaining its enabled header flag. Clear only fast-load metadata in private copies, then compare stock and fixed controls; do not infer success until trial files exist.'},
 'reference_ISOs_modified':False,'frequency_weighting':'Only successful workload phases on confirmed active 8bpp Cirrus, with non-overflowing qualified DIBENG counts, are eligible. Other counts are diagnostic only.','first_causal_driver_divergence_fully_proved':False}
save('Cirrus-findings.json',result)
print([(r['case'],r['ready'],r['phase_count'],r['display_caps']) for r in pairs],flush=True)
