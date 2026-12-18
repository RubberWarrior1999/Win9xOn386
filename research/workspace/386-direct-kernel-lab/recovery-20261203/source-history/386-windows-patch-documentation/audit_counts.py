"""Read archived patch evidence; write documentation inventory only. No VM edits."""
from pathlib import Path
import sys, json, csv, hashlib
from collections import Counter
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile, capstone

dest=Path(__file__).resolve().parent
home=dest.parent
me=home/'winme-386-audit'
r=me/'reports/install-386-v2/boot-failure'
rt=r/'runtime-patch'
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
rows=[]; stages=[]; sources=set()

def manifest(name):
    p=rt/name;sources.add(p);return json.loads(p.read_text())

def add(stage,module,location,data,length,targets,provenance,script):
    ins=[];covered=0
    for q in md.disasm(data, int(location,16)):
        if covered>=length:break
        ins.append({'address':hex(q.address),'mnemonic':q.mnemonic,'operands':q.op_str,'bytes':q.bytes.hex(),'partial_overwrite':covered+q.size>length})
        covered+=q.size
    assert covered>=length,(stage,location,data.hex(),length)
    rows.append({'stage':stage,'module':module,'entry_location':location,'entry_overwrite_bytes':length,'entry_original_bytes':data[:length].hex(),'original_instruction_positions_intersecting_entry_write':len(ins),'instructions':ins,'unsupported_targets':targets,'provenance':provenance,'script':script})
    sources.add(me/script)

def pe_add(stage,module,source,rva,length,targets,script):
    sources.add(source);b=source.read_bytes();p=pefile.PE(data=b)
    at=p.get_offset_from_rva(rva)
    add(stage,module,hex(rva),b[at:at+length+16],length,targets,str(source.relative_to(home)),script)

j=manifest('cmpxchg-patch.json');src=rt/'VMM32-original-W3.VXD';sources.add(src)
add('VMM','VMM32.VXD / VMM',j['object_offset'],src.read_bytes()[int(j['container_function_offset'],16):][:32],5,{'CMPXCHG':1},'VMM object 18; object-relative offset','patch_runtime_cmpxchg70.py')
j=manifest('ntkern-atomics-patch.json');src=rt/'VMM32-386-W3.VXD';sources.add(src)
for p in j['patches']:
    kind='CMPXCHG' if p['name'] in ('exchange_spin','compare_exchange') else 'XADD'
    add('NTKERN helpers','VMM32.VXD / NTKERN',p['object_offset'],src.read_bytes()[int(p['file_offset'],16):][:32],5,{kind:1},'NTKERN object-relative offset','patch_ntkern_atomics70.py')
j=manifest('ntkern-inline-patch.json');src=rt/'VMM32-386-atomics-W3.VXD';sources.add(src)
for p in j['patches']:
    add('NTKERN inline','VMM32.VXD / NTKERN',p['object_offset'],src.read_bytes()[int(p['file_offset'],16):][:32],9,{'CMPXCHG':1},'NTKERN object-relative offset','patch_ntkern_inline70.py')

entries=[
 ('KERNEL32','KERNEL32.DLL','kernel32-dispatch-patch.json',r/'installed/WINDOWS/SYSTEM/KERNEL32.DLL','patch_kernel32_dispatch70.py'),
 ('SHLWAPI','SHLWAPI.DLL','shlwapi-compare-patch.json',r/'installed/WINDOWS/SYSTEM/SHLWAPI.DLL','patch_shlwapi_compare70.py'),
 ('MSXML','MSXML.DLL','msxml-atomics-patch.json',r/'rundll32-kernel32-live/modules/WINDOWS/SYSTEM/MSXML.DLL','patch_msxml_atomics70.py'),
 ('MSDART32','MSDART32.DLL','msdart-compare-patch.json',r/'regsvr32-msdart-live/installed/WINDOWS/SYSTEM/MSDART32.DLL','patch_msdart_compare70.py'),
 ('ODBC32','ODBC32.DLL','odbc-compare-patch.json',r/'regsvr32-odbc-live/installed/WINDOWS/SYSTEM/ODBC32.DLL','patch_odbc_compare70.py'),
 ('SQLOLEDB','SQLOLEDB.DLL','sqloledb-compare-patch.json',r/'regsvr32-sqloledb-live/installed/PROGRA~1/COMMON~1/SYSTEM/OLEDB~1/SQLOLEDB.DLL','patch_sqloledb_compare70.py'),
 ('MTXDM','MTXDM.DLL','mtxdm-compare-patch.json',r/'regsvr32-mtxdm-live/installed/WINDOWS/SYSTEM/MTXDM.DLL','patch_mtxdm_compare70.py'),
 ('MSJAVA','MSJAVA.DLL','msjava-patch.json',r/'java-stage70/installed/WINDOWS/SYSTEM/MSJAVA.DLL','patch_msjava_exchange70.py'),
 ('MSOERT2','MSOERT2.DLL','msoert2-page-boundary-patch.json',r/'java-stage70/installed/WINDOWS/SYSTEM/MSOERT2.DLL','patch_msoert2_page_boundary70.py'),
]
for stage,module,mname,source,script in entries:
    j=manifest(mname)
    if stage not in ('MSJAVA','MSOERT2'):
        expected=j.get('old_sha256',j.get('original_sha256'))
        if expected:assert hashlib.sha256(source.read_bytes()).hexdigest()==expected,(stage,'archived original hash mismatch')
    if stage=='KERNEL32':
        for p in j['patches']:pe_add(stage,module,source,int(p['rva'],16),2,{'CMPXCHG' if p['name']=='compare_exchange' else 'XADD':1},script)
    elif stage in ('SHLWAPI','SQLOLEDB'):
        pe_add(stage,module,source,int(j['helper_rva'],16),5,{'CMPXCHG':1},script)
    elif stage=='MSXML':
        for p in j['helpers']:pe_add(stage,module,source,int(p['entry_rva'],16),5,{'CMPXCHG' if 'Compare' in p['api'] else 'XADD':1},script)
    elif stage in ('MSDART32','MTXDM'):
        for p in j['sites']:pe_add(stage,module,source,int(p['rva'] if isinstance(p,dict) else p,16),6,{'CMPXCHG':1},script)
    elif stage=='ODBC32':
        b=source.read_bytes();pe=pefile.PE(data=b)
        for p in j['sites']:
            a=int(p,16);off=pe.get_offset_from_rva(a)
            ins=list(md.disasm(b[off:off+20],a));length=7 if a==0x2d322 else ins[0].size+ins[1].size
            pe_add(stage,module,source,a,length,{'CMPXCHG':1},script)
    elif stage=='MSJAVA':add(stage,module,j['rva'],bytes.fromhex(j['original']),18,{'CMPXCHG':1},mname+' original bytes',script)
    else:add(stage,module,j['site_rva'],bytes.fromhex(j['original_bytes']),26,{},mname+' original bytes',script)

for stage,mname,script,kind in [('TCPIP BSWAP','tcpip-bswap-patch.json','patch_tcpip_bswap70.py','BSWAP'),('TCPIP XADD','tcpip-xadd-patch.json','patch_tcpip_xadd70.py','XADD')]:
    j=manifest(mname)
    for p in j['patches']:
        data=bytes.fromhex(p['original'])
        add(stage,'TCPIP.SYS',p['rva'],data,len(data),{kind:1},mname+' original bytes',script)

order=['VMM','NTKERN helpers','NTKERN inline','KERNEL32','SHLWAPI','TCPIP BSWAP','TCPIP XADD','MSXML','MSDART32','ODBC32','SQLOLEDB','MTXDM','MSJAVA','MSOERT2']
rows.sort(key=lambda x:(order.index(x['stage']),int(x['entry_location'],16)))
artifacts={'VMM':'VMM32-386-inline-W3.VXD','NTKERN helpers':'VMM32-386-inline-W3.VXD','NTKERN inline':'VMM32-386-inline-W3.VXD','KERNEL32':'KERNEL32-386.DLL','SHLWAPI':'SHLWAPI-386.DLL','TCPIP BSWAP':'TCPIP-386-atomics.SYS','TCPIP XADD':'TCPIP-386-atomics.SYS','MSXML':'MSXML-386.DLL','MSDART32':'MSDART32-386.DLL','ODBC32':'ODBC32-386.DLL','SQLOLEDB':'SQLOLEDB-386.DLL','MTXDM':'MTXDM-386.DLL','MSJAVA':'MSJAVA-386.DLL','MSOERT2':'MSOERT2-page-boundary.DLL'}
for row in rows:
    file=rt/artifacts[row['stage']];sources.add(file);b=file.read_bytes();site=int(row['entry_location'],16)
    if row['stage']=='VMM':offset=int(manifest('cmpxchg-patch.json')['container_function_offset'],16)
    elif row['stage'].startswith('NTKERN'):
        m=manifest('ntkern-atomics-patch.json' if row['stage']=='NTKERN helpers' else 'ntkern-inline-patch.json')
        offset=int(next(p for p in m['patches'] if int(p['object_offset'],16)==site)['file_offset'],16)
    else:offset=pefile.PE(data=b).get_offset_from_rva(site)
    new=b[offset:offset+row['entry_overwrite_bytes']];old=bytes.fromhex(row['entry_original_bytes'])
    assert len(new)==len(old) and new!=old
    row['entry_final_bytes']=new.hex();changed=0
    for ins in row['instructions']:
        a=int(ins['address'],16)-site;z=min(a+len(bytes.fromhex(ins['bytes'])),len(old))
        ins['encoding_changed_in_entry_range']=old[a:z]!=new[a:z]
        changed+=ins['encoding_changed_in_entry_range']
    row['original_instruction_encodings_changed_at_entry']=changed
total_targets=Counter()
for stage in order:
    rs=[x for x in rows if x['stage']==stage];targets=Counter()
    for row in rs:targets.update(row['unsupported_targets'])
    total_targets.update(targets)
    stages.append({'stage':stage,'entry_patch_sites':len(rs),'entry_instruction_positions':sum(x['original_instruction_positions_intersecting_entry_write'] for x in rs),'original_instruction_encodings_changed_at_entry':sum(x['original_instruction_encodings_changed_at_entry'] for x in rs),'entry_write_bytes':sum(x['entry_overwrite_bytes'] for x in rs),'unsupported_instruction_instances':dict(targets)})

tests={'VMM':832,'NTKERN helpers':4160,'NTKERN inline':4160,'KERNEL32':0,'SHLWAPI':832,'TCPIP BSWAP':8400,'TCPIP XADD':3600,'MSXML':1304,'MSDART32':6656,'ODBC32':14336,'SQLOLEDB':832,'MTXDM':12288,'MSJAVA':8256,'MSOERT2':8624}
for stage in stages:stage['recorded_semantic_or_api_cases']=tests[stage['stage']]
totals={'runtime_entry_sites':len(rows),'runtime_entry_instruction_positions':sum(x['original_instruction_positions_intersecting_entry_write'] for x in rows),'runtime_unsupported_instruction_instances':dict(total_targets),'runtime_unsupported_total':sum(total_targets.values()),'installer_instruction_positions':1,'installer_changed_bytes':1,'entry_instruction_positions_including_installer':1+sum(x['original_instruction_positions_intersecting_entry_write'] for x in rows),'entry_sites_including_installer':1+len(rows),'recorded_runtime_semantic_or_api_cases':sum(tests.values()),'recorded_installer_cases':8}
totals['runtime_original_instruction_encodings_changed_at_entry']=sum(x['original_instruction_encodings_changed_at_entry'] for x in rows)
totals['original_instruction_encodings_changed_including_installer']=1+totals['runtime_original_instruction_encodings_changed_at_entry']
totals['unsupported_instruction_forms']={'CMPXCHG':5,'LOCK CMPXCHG':36,'XADD':4,'LOCK XADD':12,'BSWAP EAX':15}
assert sum(totals['unsupported_instruction_forms'].values())==totals['runtime_unsupported_total']
assert totals['runtime_unsupported_total']==72 and len(rows)==73
inventory={'definitions':{'entry_instruction_positions':'Original static instructions intersecting the entry byte ranges written by the patch scripts, including partially overwritten instructions. Counts relocated neighbors and prologues; excludes newly added stub instructions, header/relocation data, REGFIX, recovery MBR and repeated dynamic execution.','unsupported_instances':'Static original CMPXCHG/XADD/BSWAP instances replaced or bypassed. A bypassed opcode may remain physically in unreachable original bytes. LOCK is a prefix, not an additional instruction.','attempts':'Patch stages, fresh installation lineages, archived boot traces and helper revisions are separate measures. No exact total of all manual resets is claimed.'},'totals':totals,'stages':stages,'sites':rows}
inventory['definitions']['changed_original_encodings']='Original entry-region instruction positions for which at least one covered encoding byte differs between the archived original and final patch artifact. Two copied MSJAVA MOV instructions are excluded from this count; inserted stub instructions and bypassed target instructions located beyond the entry write are not added to this measure.'
(dest/'instruction-inventory.json').write_text(json.dumps(inventory,indent=2,ensure_ascii=False),encoding='utf-8')
with (dest/'instruction-sites.csv').open('w',newline='',encoding='utf-8-sig') as f:
    fields=['stage','module','entry_location','entry_overwrite_bytes','entry_original_bytes','entry_final_bytes','original_instruction_positions_intersecting_entry_write','original_instruction_encodings_changed_at_entry','unsupported_targets','original_assembly','script','provenance']
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
    for row in rows:
        item={k:row[k] for k in fields if k in row};item['unsupported_targets']=json.dumps(row['unsupported_targets']);item['original_assembly']='; '.join(q['mnemonic']+' '+q['operands'] for q in row['instructions']);w.writerow(item)

trace_dirs=sorted(p.parent.name for p in r.rglob('boot-trace.json'))
helpers={}
for base in [me,home/'win98fe-386-audit',home/'win98se-386-audit']:
    for p in base.rglob('REGFIX.EXE'):
        sha=hashlib.sha256(p.read_bytes()).hexdigest();helpers.setdefault(sha,[]).append(str(p.relative_to(home)))
attempts={'me_fresh_installation_lineages':['install-386-v1','install-386-v2'],'me_additional_setup_or_boot_test_vms':['boot-386','setup-386','setup-386-v1'],'me_runtime_patch_stages':14,'me_installer_patch_stages':1,'me_preserved_named_boot_trace_directories':trace_dirs,'me_distinct_preserved_registration_helper_sha256':helpers,'me_msoert2_prepatch_error_reproductions':2,'me_postpatch_desktop_observations':2,'win98fe_installer_patch_variants':1,'win98fe_verified_emulator_versions':['5.2 build 8000','7.0 build 10294'],'win98se_preliminary_patch_variants':1,'exact_all_manual_boot_attempts':'Not reconstructable: trace files were reused and some manual actions have no separate persistent record.'}
(dest/'attempt-ledger.json').write_text(json.dumps(attempts,indent=2),encoding='utf-8')

for p in [home/'win98fe-386-audit/patch_installer.py',home/'win98fe-386-audit/reports/installer-patch.json',home/'win98se-386-audit/patch_setup.py',home/'win98se-386-audit/reports/experimental-patch.json',me/'patch_me_installer.py',me/'reports/installer-patch.json',r/'last-boot-validation.json',r/'registration-shell-repair70/probe-build.json',r/'registration-repair70/registration-results.json',r/'java-verification70/verification.json',r/'patch-integrity70/integrity.json',me/'build_registration_probe70.py']:
    sources.add(p)
records=[]
for p in sorted(sources):
    assert p.exists(),p
    records.append({'path':str(p.relative_to(home)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(dest/'source-evidence-sha256.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
print(json.dumps({'totals':totals,'stages':stages,'preserved_boot_trace_sets':len(trace_dirs),'distinct_helper_versions':len(helpers)},indent=2))
