"""Remove BF13 stub in the PageCommit/PageLock/cache-list composition."""
from pathlib import Path
import sys,json,hashlib
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210';sys.path.insert(0,str(S/'source'))
from vcache_list_fixture import ListProvider as Provider
assert json.loads((S/'VMM-pressure-actual-bitmap-controls.json').read_text())['pairs']==14
parent=N/'source/qualify_pagecommit_actual_pagelock.py';program=parent.read_text()
for filename in ['VMM-PageCommit-deeper-derivation.json','VMM-PageCommit-cache-list-derivation.json']:
 d=json.loads((S/filename).read_text())
 for change in d['changes']:
  assert program.count(change['original'])==1;program=program.replace(change['original'],change['replacement'])
 assert hashlib.sha256(program.encode()).hexdigest()==d['effective_source_SHA256']
changes=[]
def replace(a,b):
 global program
 assert program.count(a)==1,(a,program.count(a));program=program.replace(a,b);changes.append(dict(original=a,replacement=b))
replace('put(bases[1]+0x724c,0x13579bdf)','put(bases[1]+0x724c,0x3002000)')
replace("     deep_events=[];cache=Provider", "     u.mem_write(0x3002000,b'\\xff'*32)\n     deep_events=[];cache=Provider")
replace("""       sp=uc.reg_read(UC_X86_REG_ESP);assert [get(sp+4),get(sp+8)]==[0x13579bdf,2]
       deep_events.append(dict(cut='BF13',arguments=[get(sp+4),get(sp+8)]))
       uc.reg_write(UC_X86_REG_EAX,0xabcdef01);uc.reg_write(UC_X86_REG_EIP,get(sp));uc.reg_write(UC_X86_REG_ESP,sp+12)""",
"""       sp=uc.reg_read(UC_X86_REG_ESP);assert [get(sp+4),get(sp+8)]==[0x3002000,2]
       deep_events.append(dict(real_helper='BF13',arguments=[get(sp+4),get(sp+8)]))""")
replace('     expected_cache_counter=0xffffffff',"     assert get(0x3002000)==(0xfffffffd if reclaim and success else 0xffffffff)\n     assert bytes(u.mem_read(0x3002004,28))==b'\\xff'*28\n     expected_cache_counter=0xffffffff")
replace('rows.append(dict(cache_state=cache.summary()','rows.append(dict(bitmap_word=hex(get(0x3002000)),cache_state=cache.summary()')
replace("'BF13 bookkeeping remains an ABI stub; initial/frame-in/aperture data explicitly supplied.'","'BF13 executes original BTR; bitmap/cache-list/frame-in/aperture initialization remains explicit.'")
replace("q=S/'VMM-PageCommit-through-cache-list-controls.json'","q=S/'VMM-PageCommit-actual-bitmap-controls.json'")
ns=dict(__file__=__file__,__name__='PageCommit_actual_bitmap',S=S,Provider=Provider)
exec(compile(program,'PageCommit-through-native-list-and-bitmap-bytes','exec'),ns)
(S/'VMM-PageCommit-actual-bitmap-derivation.json').open('x').write(json.dumps(dict(changes=changes,
 effective_source_SHA256=hashlib.sha256(program.encode()).hexdigest(),BF13_stub_removed=True,Windows_or_ISO_modified=False),indent=2))
