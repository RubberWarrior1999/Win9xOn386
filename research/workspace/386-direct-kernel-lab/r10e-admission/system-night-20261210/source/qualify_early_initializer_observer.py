"""Synthetic record controls for the new read-only initializer observer."""
from pathlib import Path
import sys,json,copy,struct,datetime
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from early_initializer_observer import *
b=[0]*64;b[0]=0x137;b[4]=0x40;b[5]=ENTRY;b[7]=0x202;b[9]=1;b[11]=0x10000;b[20]=0xffffffff;b[21]=0x40;b[26]=0x12000;b[51:59]=struct.unpack('<8I',EXPECTED[:32]);b[59]=RETURN
a=list(b);a[5]=RETURN;a[26]+=4;a[22]=4
r={'index':0,'id':30,'unreadable':0,'before':b,'after':a,'esp':b[26],'cr3':b[11],'retpc':RETURN,'returned':1,'retval':4,'entry_ms':1,'return_ms':3}
tests=[]
x=classify(r);assert 'slow' in x['route'];tests.append('actual original prefix and stock slow return')
s=copy.deepcopy(r);s['retval']=M['pointers'][-1]['native_VA'];s['after'][22]=s['retval'];assert 'native pointers' in classify(s)['route'];tests.append('fast pointer return distinguished from native operation')
s=copy.deepcopy(r);s['returned']=0;assert not classify(s)['returned'];tests.append('pending return is inconclusive')
for name,change in [('wrong CR3',lambda q:q.update(cr3=0x20000)),('wrong return',lambda q:q.update(retpc=0)),('wrong code',lambda q:q['before'].__setitem__(51,0)),('wrong stack',lambda q:q.update(esp=4)),('changed return stack',lambda q:q['after'].__setitem__(26,0)),('unreadable',lambda q:q.update(unreadable=1))]:
 s=copy.deepcopy(r);change(s)
 try:classify(s)
 except AssertionError:tests.append(name+' rejected')
 else:raise AssertionError(name)
class Missing:
 def read(self,*_):raise ValueError('PTE absent')
x=capture(Missing(),0x10000,[r]);assert x['selection_observed'] and x['live_full_window']['not_Windows_failure'];tests.append('later absent init page does not erase captured observation')
x=capture(Missing(),0x10000,[]);assert not x['selection_observed'];tests.append('missing early event not invented')
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'passed':len(tests),'controls':tests,'native_observation_pending':True,'VM_started':False}
(N/'early-initializer-observer-qualification.json').write_text(json.dumps(out,indent=2));print(json.dumps({'passed':len(tests),'VM_started':False}))
