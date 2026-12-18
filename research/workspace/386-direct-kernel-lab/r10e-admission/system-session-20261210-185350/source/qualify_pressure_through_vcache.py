"""New composition: replace only the previously explicit provider cut."""
from pathlib import Path
import sys,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];sys.path.insert(0,str(S/'source'))
from vcache_composition_fixture import Provider
assert json.loads((S/'VCACHE-pressure-provider-machine-controls.json').read_text())['passed']==40
parent=S/'source/qualify_pressure_worker_deeper.py';s=parent.read_text();prefix=s[:s.index('scenarios=')];body=s[s.index('scenarios='):s.index('out=dict(')]
old=' originals={UC_X86_REG_ESI:';assert body.count(old)==1
body=body.replace(old," cache=Provider(u,scenario)\n"+old)
old="""   provider_calls+=1
   value=0 if scenario=='provider_zero' else 0x59f000 if scenario=='provider_below_range' else 0x6a0000 if scenario=='provider_above_range' else 0x5a0000+provider_calls*4096
   events.append(dict(cut='VCache048B:0012',synthetic_return=hex(value)))
   uc.reg_write(UC_X86_REG_EAX,value);uc.reg_write(UC_X86_REG_ECX,0x12345678);uc.reg_write(UC_X86_REG_EDX,0x87654321)
   uc.reg_write(UC_X86_REG_EIP,a+6)"""
new="""   provider_calls+=1;cache.dispatch(uc,a+6)
   events.append(dict(cut='VxD dispatcher',actual_provider='VCACHE048B:0012'))"""
assert body.count(old)==1;body=body.replace(old,new)
old=' rows.append(dict(scenario=scenario,request_count=count';assert body.count(old)==1
new=' rows.append(dict(cache_state=cache.summary(),final_GPR_FLAGS={str(k):u.reg_read(k) for k in [UC_X86_REG_EAX,UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP,UC_X86_REG_EFLAGS]},scenario=scenario,request_count=count'
body=body.replace(old,new);variants=[]
for variant in [0,1]:
 ns=dict(__file__=str(parent),__name__='deeper_actual_cache_provider',Provider=Provider)
 exec(compile(prefix,'same-deeper-VMM-fixture','exec'),ns)
 if variant:ns['code'][0xe363:0xe36a]=bytes.fromhex('85ff8d7fff742f')
 exec(compile(body,'VMM-pressure-through-actual-VCACHE','exec'),ns);variants.append(ns['rows'])
assert len(variants[0])==len(variants[1])==14
for a,b in zip(*variants):assert a==b,(a,b)
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),pairs=14,all_final_states_equal=True,original_and_alternative_controls=variants,
 actual_original_bodies=['VMM E35B','VMM10228','VMM C22D simple PTE branch','VCACHE1267','VCACHE15BB fast route','VCACHE14A8'],
 removed_cut='Whole VCACHE provider is no longer a scalar return stub; native busy/FLAGS/cache-total bookkeeping executes',
 remaining_cuts=['VxD dispatcher represented by a near-call contract, not actual INT20 gateway','Cache selector1577 response is synthetic',
 'Fallback12D4 is fail-closed in this composition; covered separately by explicit controls, not a real callback implementation',
 'BF13 bookkeeping remains an ABI stub; initialization and PTE branch inputs still fixture-supplied'],
 no_actual_Windows_reclaim_or_concurrency_proof=True,admitted=False,Windows_or_ISO_modified=False,
 parent_fixture_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),
 provider_fixture_SHA256=hashlib.sha256((S/'source/vcache_composition_fixture.py').read_bytes()).hexdigest())
(S/'VMM-pressure-through-VCACHE-controls.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(pairs=14,actual_provider_bookkeeping=True,admitted=False)))
