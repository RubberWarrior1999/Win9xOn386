"""Prepare one new local-cost bank, behind all previously pending campaigns."""
from pathlib import Path
import json,hashlib,datetime
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210'
parent=N/'source/generated_cpu_guard_cost_pit.py';s=parent.read_text()
assert hashlib.sha256(parent.read_bytes()).hexdigest()==json.loads((N/'CPU-guard-cost-PIT-preparation.json').read_text())['generated_source_SHA256']
def body(hexcode):
 b=bytearray.fromhex(hexcode);assert len(b)==7 and b[-2:]==b'\x74\x2f'
 terminal=bytes.fromhex('b8efcdab89c3');b+=terminal
 b+=b'\xcc'*(0x36-len(b));b+=terminal
 assert b[0x36:]==terminal and len(b)==60;return b.hex()
old=body('8bc74f85c0742f');new=body('85ff8d7fff742f');pairs=[]
for zero in [False,True]:
 for align in [0,3]:
  for kind,a,b in [('AA_original',old,old),('BB_alternative',new,new),('AB_loop',old,new)]:
   pairs.append((kind+('_ZERO' if zero else '_NONZERO')+'_align'+str(align),a,b,align))
changes=[]
def replace(a,b,count=1):
 global s
 assert s.count(a)==count,(a,s.count(a));s=s.replace(a,b);changes.append(dict(original=a,replacement=b,occurrences=count))
a=s.index('PAIRS=');b=s.index('\nTIMER=',a);changes.append(dict(original='PAIRS CPU guard bank',replacement='12 pressure loop A/A,B/B,A/B controls, zero/nonzero and align0/3'))
s=s[:a]+'PAIRS='+repr(pairs)+s[b:]
replace('INPUTS=[','BASE_INPUTS=[')
replace('\n for k,(name,old,new,alignment) in enumerate(PAIRS):','\n for k,(name,old,new,alignment) in enumerate(PAIRS):\n  INPUTS=BASE_INPUTS+(["mov edi,0"] if "_ZERO_" in name else [])',3)
replace("case=O/'timing-CPU-guard-r1'/cpu","case=O/'timing-pressure-loop-r1'/cpu")
replace('expected=(0x82003,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x89abcdef)',
        'expected=(0xffffffff if "_ZERO_" in name else 0x82002,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x89abcdef)')
replace("assert snaps[0][8]==snaps[1][8]==0x8d7,(name,snaps)","assert snaps[0][8]==snaps[1][8]==(0x46 if '_ZERO_' in name else 6),(name,snaps)")
replace("'isolated_guard_cost_not_API_or_Windows_speedup':True,'actual_ISO_source_guard':True,'fallback_exit_adapted_to_local_RET':True", "'pressure_loop_local_encoding_cost_not_whole_worker_or_Windows_admission':True,'original_VMM_loop_bytes':True,'common_terminal_adapted_to_local_RET':True")
replace('USE32 body, common near RET, identical caller resets flags0x8d7','USE32 loop fragment, same native short-JZ displacement2Fh, identical common terminal MOV/RET at+7/+36h, unexecuted INT3 gap, align0/3, zero/nonzero input, EAX reconverged; no provider or real memory-pressure timing')
# The text above occurs within a longer descriptor; retain a separate exact
# protocol addendum rather than silently treating its generic label as a proof.
p=S/'source/generated_pressure_loop_pit.py';p.open('x').write(s);compile(s,str(p),'exec')
r=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=str(p),SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),
 parent=str(parent),parent_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),changes=changes,cases=len(pairs),slots_per_CPU=len(pairs)*3*16,
 original_candidate_bytes='8bc74f85c0742f',alternative_candidate_bytes='85ff8d7fff742f',actual_Me_loop_alignment_mod16=3,
 common_fixture='Both paths MOV EAX,89ABCDEFh; RET. Unexecuted INT3 gap keeps originalJZ2Fh. No padding executes.',
 scope='Local instruction/branch encoding calibration; excludes INC,cache provider,reclaim/PTE work and Windows call frequency',
 no_VM_or_images_created=True,priority='After correctedMe12 and previously pending PIT banks only')
(S/'pressure-loop-PIT-preparation.json').open('x').write(json.dumps(r,indent=2));print(json.dumps(dict(cases=len(pairs),slots_per_CPU=r['slots_per_CPU'],VM_started=False)))
