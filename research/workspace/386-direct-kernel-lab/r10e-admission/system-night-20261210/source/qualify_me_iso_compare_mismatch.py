"""New public-API coverage: failed comparison, not a replay of prior matching cases."""
from pathlib import Path
import json,hashlib,datetime
N=Path(__file__).resolve().parents[1]
parent=N/'source/qualify_me_iso_public_dispatch.py';text=parent.read_text();prefix=text[:text.index('rows=[];negative=[]')]
a='def run(variant,cap,name,value,protection,short_stack=False):';b='def run(variant,cap,name,value,protection,short_stack=False,cmp_override=None):'
assert prefix.count(a)==1;prefix=prefix.replace(a,b)
a='[TARGET,0x12345678,value] if name==names[2]';b='[TARGET,0x12345678,value if cmp_override is None else cmp_override] if name==names[2]'
assert prefix.count(a)==1;prefix=prefix.replace(a,b)
ns={'__file__':str(parent),'__name__':'Me_public_CAS_mismatch_control'};exec(compile(prefix,'same-public-API-harness-new-comparand-input','exec'),ns)
rows=[];negative=[];RO_native=[]
for cap in ns['caps']:
 for value in [0,0x7fffffff,0x80000000,0xffffffff]:
  comparand=value^0xffffffff
  for protection in ['RW','RO','absent']:
   old=ns['run'](0,cap,ns['names'][2],value,protection,cmp_override=comparand)
   stock=ns['run'](1,cap,ns['names'][2],value,protection,cmp_override=comparand)
   row=dict(capability=cap[0],target_value=hex(value),comparand=hex(comparand),protection=protection,active_ISO=old,stock=stock)
   if cap[0]=='386_wrong_WF':
    assert old['status']=='slow_entry' and stock['status']=='unsupported_native_on_386';negative.append(row);continue
   assert old['status']==stock['status'] and old['registers']==stock['registers'] and old['FLAGS']==stock['FLAGS'] and old['target']==stock['target']
   if old['faults']:
    assert len(old['faults'])==len(stock['faults'])==1
    assert all(old['faults'][0][k]==stock['faults'][0][k] for k in ['access','address','size','registers','FLAGS'])
    row['fault_PC_differs_between_current_helper_and_stock']=old['faults'][0]['EIP']!=stock['faults'][0]['EIP']
   if cap[0] in ['486_no_CPUID','family4_CPUID','family5_CPUID']:
    if protection=='RW':assert old['status']=='returned' and old['registers'][0]==value and old['target']==value.to_bytes(4,'little').hex()
    elif protection=='RO':
     assert old['status']=='memory_fault';RO_native.append(dict(capability=cap[0],target_value=hex(value),comparand=hex(comparand),write_permission_still_required_on_failed_comparison=True))
   rows.append(row)
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),parent_source_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),
 input_extension='All new cases use target XOR FFFFFFFFh as comparand, so comparison is unequal. Prior matching cases were not rerun.',
 paired_controls=len(rows),controls=rows,wrong_CPU_flag_negatives=negative,native_RO_failed_compare_controls=RO_native,
 local_result='Current ISO helper and stock native paths agree on registers/FLAGS/target and data-fault context except their different instruction PCs. Failed comparison still faults on native RO targets in this model.',
 model='Actual PE initializer/API/helper instructions in Unicorn; GetWinFlags and CPU capability cuts supplied explicitly. Slow gateway stops at its real entry.',
 remaining=['Native architectural CMPXCHG write-cycle/fault verification','Windows COW and recovery','Current CPU flags and private/indirect entries','Performance and stability regression'],
 no_new_VM_or_optimization=True,Windows_disks_ISOs_modified=False,admitted=False)
p=N/'Me-ISO-public-Interlocked-CAS-NEQ-controls.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps(dict(paired_controls=len(rows),wrong_flag_negatives=len(negative),native_RO_write_required_controls=len(RO_native))))
