"""Extend the prior composed contract through actual E35B/10228/C22D bytes."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210'
assert json.loads((S/'VMM-pressure-worker-deeper-controls.json').read_text())['passed']==14
source=(N/'source/qualify_pagecommit_actual_pagelock.py').read_text();changes=[]
def replace(a,b):
 global source
 assert source.count(a)==1,(a,source.count(a));source=source.replace(a,b);changes.append(dict(original=a,replacement=b))
replace('N=Path(__file__).resolve().parents[1];P=N.parent.parent','N=Path('+repr(str(N))+');P=N.parent.parent')
replace("     u.reg_write(UC_X86_REG_EBP,bp)","""     u.mem_map(0xff800000,0x2000)
     put(bases[1]+0x6684,2);put(bases[1]+0x6698,20);put(bases[1]+0x6b2c,0);put(bases[1]+0x6690,0)
     put(bases[1]+0x6694,0x100);put(bases[1]+0x7250,0x5a0);put(bases[1]+0x724c,0x13579bdf);put(bases[1]+0x66a0,8)
     deep_events=[]
     u.reg_write(UC_X86_REG_EBP,bp)""")
replace("""      if at==bases[1]+0xe35b:
       sp=uc.reg_read(UC_X86_REG_ESP);assert get(sp+4)==1
       value=int(pressure=='reclaim-success');reclaims.append(value)
       uc.reg_write(UC_X86_REG_EAX,value);uc.reg_write(UC_X86_REG_EIP,get(sp));uc.reg_write(UC_X86_REG_ESP,sp+8)
      elif at in [bases[7]+0x160e,bases[7]+0x1694]:stops.append(at-bases[7]);uc.emu_stop()""",
"""      if at==bases[1]+0xe35b:
       sp=uc.reg_read(UC_X86_REG_ESP);assert get(sp+4)==1;reclaims.append('actual E35B executed')
      elif at==bases[1]+0x1024f:
       value=0x5a1000 if pressure=='reclaim-success' else 0
       deep_events.append(dict(cut='VCache048B:0012',synthetic_return=hex(value)))
       uc.reg_write(UC_X86_REG_EAX,value);uc.reg_write(UC_X86_REG_EIP,at+6)
      elif at==bases[1]+0xbf13:
       sp=uc.reg_read(UC_X86_REG_ESP);assert [get(sp+4),get(sp+8)]==[0x13579bdf,2]
       deep_events.append(dict(cut='BF13',arguments=[get(sp+4),get(sp+8)]))
       uc.reg_write(UC_X86_REG_EAX,0xabcdef01);uc.reg_write(UC_X86_REG_EIP,get(sp));uc.reg_write(UC_X86_REG_ESP,sp+12)
      elif at==bases[1]+0xc22d:
       sp=uc.reg_read(UC_X86_REG_ESP);assert [get(sp+4),get(sp+8)]==[0xff801684,8] and get(0xff801684)==0
       deep_events.append(dict(real_C22D_branch='PTE&0A00h !=0200h',target=hex(get(sp+4))))
      elif at in [bases[7]+0x160e,bases[7]+0x1694]:stops.append(at-bases[7]);uc.emu_stop()""")
replace('u.emu_start(bases[7]+0x15c2,0,count=300)','u.emu_start(bases[7]+0x15c2,0,count=1000)')
replace("     rows.append(dict(mask=hex(mask)","""     expected_cache_counter=0xffffffff if reclaim and pressure=='reclaim-failure' else 2
     assert get(bases[1]+0x6684)==expected_cache_counter
     assert get(bases[1]+0x6698)==20-int(reclaim and success)
     assert get(0xff801684)==(8 if reclaim and success else 0)
     rows.append(dict(deep_events=deep_events,cache_counter_6684=hex(get(bases[1]+0x6684)),
                      cache_available_6698=get(bases[1]+0x6698),cache_PTE_word=hex(get(0xff801684)),mask=hex(mask)""")
replace("q=N/'VMM-PageCommit-actual-PageLock-controls.json'","""out.update(
 removed_cut='E35B and10228 now execute original stock bodies; C22D executes its non-managed-PTE branch.',
 remaining_cuts=['VCache048B:0012 return is synthetic; BF13 deeper bookkeeping remains an ABI-preserving stub.',
 'Only C22D PTE&0A00h!=0200h path. No claim that actual VCache pages satisfy it.',
 'Frame-in result, initialization and recursive aperture supplied explicitly; ordinary Unicorn RAM.',
 'No actual Windows residency, page repair, COW, IRQ/NMI or nested-fault recovery proof.'],
 derivation_parent=str(N/'source/qualify_pagecommit_actual_pagelock.py'),
 original_48_controls_preserved=True)
q=S/'VMM-PageCommit-through-cache-worker-controls.json'""")
ns=dict(__file__=__file__,__name__='deeper_pressure_composition',S=S)
exec(compile(source,'new-deeper-PageCommit-composition','exec'),ns)
(S/'VMM-PageCommit-deeper-derivation.json').open('x').write(json.dumps(dict(parent_SHA256=hashlib.sha256((N/'source/qualify_pagecommit_actual_pagelock.py').read_bytes()).hexdigest(),
 effective_source_SHA256=hashlib.sha256(source.encode()).hexdigest(),changes=changes,Windows_or_ISO_modified=False),indent=2))
