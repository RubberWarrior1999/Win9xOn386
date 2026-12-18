from pathlib import Path
import collections,importlib.util,json,struct,types
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r3'
ns={'__file__':str(P/'r2/source/win9x-test-pe-r2.py'),'__name__':'test_definitions'}
exec(Path(ns['__file__']).read_text().split('reports=[];failed=[];total=0')[0],ns)
lab=ns['lab'];Runner=ns['Runner'];profiles=ns['profiles'];reports=[];failures=[];total=0
class Image:
 def __init__(self,data,base):self.data=data;self.OPTIONAL_HEADER=types.SimpleNamespace(ImageBase=base);self.DIRECTORY_ENTRY_BASERELOC=[]
 def get_memory_mapped_image(self):return self.data

def test(system,name,p,q,sites):
 global total
 count=0
 for base in [0x1000000,0x10000000]:
  if isinstance(p,bytes):a=Runner(Image(p,base),base);b=Runner(Image(q,base),base)
  else:a=Runner(p,base);b=Runner(q,base)
  for site in sites:
   site=dict(site);site['change_kind']='kernel-CLI-atomic-compound'if site.get('compound')else'BSWAP'
   vals=[0,1,2,3,0x7fffffff,0x80000003,0xffffffff,0x12345678]if site.get('compound')else[0x202000,0x303000,0x201000,0x12345678]
   for profile in profiles:
    for value in vals:
     for flags in [0x2,0xed7]:
      x=a.run(site,value,flags,profile,False);y=b.run(site,value,flags,profile,not site.get('unconditional_relocation',False))
      assert x==y,(system,name,hex(site['entry_rva']),profile[0],x,y)
      for address in a.writes|b.writes:
       if 0x70000000<=address<ns['SP']:continue
       assert a.u.mem_read(address,1)==b.u.mem_read(address,1),(system,name,hex(site['entry_rva']),hex(address))
      count+=1
 total+=count;return count

for r in json.loads((O/'PE/build.json').read_text()):
 try:
  p=lab.pefile.PE(r['source']);q=lab.pefile.PE(r['output']);assert q.verify_checksum()
  for s,c in zip(r['sites'],r['new_changes']):s['compound']=c['kind']=='kernel-CLI-compound-XCHG'
  n=test(r['system'],r['file'],p,q,r['sites']);reports.append({'system':r['system'],'file':r['file'],'format':'PE','comparisons':n,'sha256':lab.sha(Path(r['output']).read_bytes())});print('R3 PE passed',r['system'],r['file'],n,flush=True)
 except Exception as e:failures.append({'system':r['system'],'file':r['file'],'error':repr(e)});print('FAILED',r['file'],repr(e),flush=True)
for r in json.loads((O/'native/build.json').read_text()):
 try:
  raw=Path(r['source']).read_bytes();new=Path(r['output']).read_bytes();count=0
  for seg in r['segments']:
   if r['format']=='NE32':
    before=raw[seg['original_offset']:seg['original_offset']+seg['original_size']];after=new[seg['new_offset']:seg['new_offset']+seg['new_size']]
   else:
    h=struct.unpack_from('<I',raw,60)[0];ob=lab.LEObject(raw,h,seg['object']-1);nb=lab.LEObject(new,h,seg['object']-1);before=ob.read(0,ob.size);after=nb.read(0,nb.size)
   count+=test(r['system'],r['file'],before,after,seg['sites'])
  reports.append({'system':r['system'],'file':r['file'],'format':r['format'],'comparisons':count,'sha256':lab.sha(new)});print('R3 native passed',r['system'],r['file'],count,flush=True)
 except Exception as e:failures.append({'system':r['system'],'file':r['file'],'error':repr(e)});print('FAILED',r['file'],repr(e),flush=True)
result={'comparisons':total,'files':reports,'failures':failures,'CPU_profiles':[p[0]for p in profiles],
        'scope':'Actual changed code and selectors re-read from output files in Unicorn; two load bases, complete GPRs/EFLAGS and written live memory. Ordinary fault-mapped RAM fixtures, not real hardware/MMIO or a complete Windows installation.'}
(O/'tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({'comparisons':total,'failures':failures}),flush=True)
if failures:raise SystemExit(1)
