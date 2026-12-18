"""Correct native AF validation before any native run; timed code is identical."""
from pathlib import Path
import json,hashlib,datetime
S=Path(__file__).resolve().parents[1];old=S/'source/generated_pressure_loop_pit.py';text=old.read_text()
assert hashlib.sha256(old.read_bytes()).hexdigest()==json.loads((S/'pressure-loop-PIT-preparation.json').read_text())['SHA256']
assert json.loads((S/'VMM-pressure-loop-AF-and-known-callers.json').read_text())['ordinary_defined_FLAGS_equal']
a="     assert snaps[0][8]==snaps[1][8]==(0x46 if '_ZERO_' in name else 6),(name,snaps)"
b="     assert (snaps[0][8]&0xffffffef)==(snaps[1][8]&0xffffffef)==(0x46 if '_ZERO_' in name else 6),(name,snaps)"
assert text.count(a)==1;text=text.replace(a,b)
a="snapshots.append({'case':name,'full_GPR_and_FLAGS_checked':True,'snapshots':snaps})"
b="snapshots.append({'case':name,'full_GPR_and_defined_FLAGS_checked':True,'undefined_AF_observed':[(x[8]>>4)&1 for x in snaps],'snapshots':snaps})"
assert text.count(a)==1;text=text.replace(a,b).replace('timing-pressure-loop-r1','timing-pressure-loop-r2')
marker=" (case/'memory-map.json').write_text"
oldprefix=old.read_text().split(marker)[0].replace('timing-pressure-loop-r1','timing-pressure-loop-CANONICAL')
newprefix=text.split(marker)[0].replace('timing-pressure-loop-r2','timing-pressure-loop-CANONICAL')
assert oldprefix==newprefix
p=S/'source/generated_pressure_loop_pit_r2.py';p.open('x').write(text);compile(text,str(p),'exec')
sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
controls=[]
for expected in [6,0x46]:
 for af0 in [0,1]:
  for af1 in [0,1]:
   aa=expected|af0*0x10;bb=expected|af1*0x10;assert aa&0xffffffef==bb&0xffffffef==expected
   controls.append(dict(expected=expected,old_AF=af0,new_AF=af1,accepted=True))
 for bit in [0,2,6,7,9,10,11]:
  wrong=expected^(1<<bit);assert wrong&0xffffffef!=expected
  controls.append(dict(expected=expected,defined_or_control_bit_changed=bit,accepted=False))
prior=json.loads((S/'pressure-loop-PIT-in-memory-qualification.json').read_text())
assert prior['functional_workload_passed'] and prior['generated_source_sha256']==sha(old)
qualification=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),generated_source_sha256=sha(p),
 functional_workload_passed=True,slots_completed=576,
 qualification_method='Reuse verified identical timed/untimed ROM-generation prefix; only host AF validation and output directory differ',
 parent_ROM_qualification=str(S/'pressure-loop-PIT-in-memory-qualification.json'),parent_ROM_qualification_SHA256=sha(S/'pressure-loop-PIT-in-memory-qualification.json'),
 canonical_generation_prefix_SHA256=hashlib.sha256(newprefix.encode()).hexdigest(),AF_validation_controls=controls,
 native_or_ROM_reexecution=False,timing_values_are_synthetic_and_not_measurements=True,VM_or_floppy_image_created=False)
(S/'pressure-loop-PIT-r2-AF-qualification.json').open('x').write(json.dumps(qualification,indent=2))
(S/'pressure-loop-PIT-preparation-r2.json').open('x').write(json.dumps(dict(UTC=qualification['UTC'],source=str(p),SHA256=sha(p),
 parent_source=str(old),parent_SHA256=sha(old),timed_and_untimed_generation_prefix_identical=True,
 reason='AF is undefined after TEST; preserve full observedAF in data but validate only defined/preserved bits. Known8 callers kill incomingAF.',
 native_timing_started=False,source_generation_not_replayed=True,AF_validation_controls=len(controls)),indent=2))
print(json.dumps(dict(validation_controls=len(controls),same_timed_bytes=True,native_started=False)))
