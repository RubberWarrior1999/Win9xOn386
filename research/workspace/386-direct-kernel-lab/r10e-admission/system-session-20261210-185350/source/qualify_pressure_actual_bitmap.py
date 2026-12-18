"""Remove BF13 stub: actual fifteen-byte bit-reset helper executes."""
from pathlib import Path
import sys,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];sys.path.insert(0,str(S/'source'))
assert json.loads((S/'VCACHE-list-selector-machine-controls.json').read_text())['passed']==32
parent=S/'source/qualify_pressure_through_vcache.py';text=parent.read_text();text=text[:text.index(';variants=[]')]
text=text.replace('from vcache_composition_fixture import Provider','from vcache_list_fixture import ListProvider as Provider')
declarations=dict(__file__=str(parent),__name__='new_actual_bitmap_declarations');exec(compile(text,'same-pressure-builder-up-to-variant-loop','exec'),declarations)
prefix=declarations['prefix'];body=declarations['body'];Provider=declarations['Provider'];changes=[]
def replace(a,b):
 global body
 assert body.count(a)==1,(a,body.count(a));body=body.replace(a,b);changes.append(dict(original=a,replacement=b))
replace('put(base+0x724c,0x13579bdf)','put(base+0x724c,0x3002000)')
replace(' cache=Provider(u,scenario)'," u.mem_write(0x3002000,b'\\xff'*32)\n cache=Provider(u,scenario)")
replace("""   p=uc.reg_read(UC_X86_REG_ESP);args=[get(p+4),get(p+8)];assert args==[0x13579bdf,provider_calls+1]
   free_calls.append(args);events.append(dict(cut='BF13',arguments=args))
   uc.reg_write(UC_X86_REG_EAX,0xabcdef01);uc.reg_write(UC_X86_REG_EIP,get(p));uc.reg_write(UC_X86_REG_ESP,p+12)""",
"""   p=uc.reg_read(UC_X86_REG_ESP);args=[get(p+4),get(p+8)];assert args==[0x3002000,provider_calls+1]
   free_calls.append(args);events.append(dict(real_helper='BF13',arguments=args,bit_index=args[1]-1))""")
replace(' rows.append(dict(cache_state=cache.summary()',""" expected_bitmap=0xffffffff
 for i in range(successes):expected_bitmap &= ~(1<<(i+1))
 assert get(0x3002000)==expected_bitmap
 assert bytes(u.mem_read(0x3002004,28))==b'\\xff'*28
 rows.append(dict(bitmap_word=hex(get(0x3002000)),cache_state=cache.summary()""")
variants=[]
for variant in [0,1]:
 ns=dict(__file__=str(S/'source/qualify_pressure_worker_deeper.py'),__name__='pressure_actual_bitmap',Provider=Provider)
 exec(compile(prefix,'original-VMM-mapping-with-explicit-bitmap','exec'),ns)
 assert ns['le'].at(1,0xbf13,15).hex()=='8b4c24088b442404490fb308c20800'
 if variant:ns['code'][0xe363:0xe36a]=bytes.fromhex('85ff8d7fff742f')
 exec(compile(body,'pressure-through-original-cache-list-and-BTR','exec'),ns);variants.append(ns['rows'])
assert len(variants[0])==len(variants[1])==14
for a,b in zip(*variants):assert a==b,(a,b)
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),pairs=14,all_final_GPR_FLAGS_memory_events_equal=True,controls=variants,
 newly_executed_helper=dict(object=1,offset='0xbf13',bytes='8b4c24088b442404490fb308c20800',
  operation='ECX=argument2-1;EAX=argument1;BTR DWORD[EAX],ECX;RET8'),
 new_closure='Global1:724C supplies a bitmap pointer, not an opaque handle in this path; selected relative PFN maps to the reset bit.',
 explicit_bitmap=dict(base='0x3002000',bytes=32,initial='FF'*32,disjoint_from_frame_metadata_and_current_stack=True),
 removed_cuts=['Selector1577','BF13 bit-reset helper'],
 remaining_cuts=['VxD dispatcher abstract near-call','Cache-list/bitmap/frame-in/aperture initialization supplied',
 'Only cache fast path and C22D simple branch in this composition; fallback callback12D4 not executed',
 'No actual Windows page ownership, lifetime, COW or concurrency exclusion established'],
 derivation_changes=changes,admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-pressure-actual-bitmap-controls.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(pairs=14,BF13_stub_removed=True,admitted=False)))
