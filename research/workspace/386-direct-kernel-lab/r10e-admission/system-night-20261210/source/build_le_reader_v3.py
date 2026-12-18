"""Versioned reader change grounded in native last-page proof, not EOF padding."""
from pathlib import Path
import hashlib,json
N=Path(__file__).resolve().parents[1];parent=N/'source/le_readonly_v2.py';s=parent.read_text()
proof=json.loads((N/'LE-native-last-page-proof.json').read_text());assert len(proof['systems'])==3
s='"""Revision3: obey native LE2Ch partial-page count; reject invalid pages. V1/V2 retained."""\n'+s
old='self.page_size=self.u(0x28);assert 0<self.page_size<=65536'
new=old+'\n  self.physical_page_count=self.u(0x14);self.last_physical_page_bytes=self.u(0x2c)\n  assert 0<=self.last_physical_page_bytes<=self.page_size'
assert s.count(old)==1;s=s.replace(old,new)
old='self.objects=[];self.buffers={}'
assert s.count(old)==1;s=s.replace(old,old+';self.page_provenance={}')
old="""    if kind==0:
     assert number>0;start=dp+(number-1)*self.page_size;chunk=b[start:start+n];assert len(chunk)==n
    elif kind in [2,3]:chunk=bytes(n)
    else:raise ValueError(('unsupported LE page type',kind,j,k))
    data.extend(chunk)"""
new="""    if kind==0:
     assert 0<number<=self.physical_page_count
     declared=self.last_physical_page_bytes if number==self.physical_page_count else self.page_size
     take=min(n,declared);start=dp+(number-1)*self.page_size
     chunk=b[start:start+take];assert len(chunk)==take
     # Native loader reads the declared prefix, then zero-fills object remainder.
     # Never import a nonresident/debug trailer into virtual BSS.
     chunk+=bytes(n-take)
    elif kind==3:chunk=bytes(n);take=0;start=None;declared=0
    elif kind==2:raise ValueError(('invalid LE page requires an unmapped/fault model, not zero-filled RAM',j,k))
    else:raise ValueError(('unsupported LE page type',kind,j,k))
    self.page_provenance[j+1,k]={'kind':kind,'physical_page':number,'virtual_bytes':n,'file_start':start,
      'declared_physical_bytes':declared,'file_backed_bytes':take,'zero_tail_bytes':n-take}
    data.extend(chunk)"""
assert s.count(old)==1;s=s.replace(old,new);compile(s,'LE-readonly-v3','exec')
out=N/'source/le_readonly_v3.py';assert not out.exists();out.write_text(s,encoding='utf-8')
r={'parent_source':str(parent),'parent_SHA256':hashlib.sha256(parent.read_bytes()).hexdigest(),
 'new_source':str(out),'new_SHA256':hashlib.sha256(out.read_bytes()).hexdigest(),
 'native_proof':'LE-native-last-page-proof.json','invalid_page_policy':'fail closed, never claim an invalid page is zero-filled present RAM',
 'old_readers_and_reports_preserved':True,'Windows_or_ISO_modified':False}
(N/'LE-reader-v3-construction.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
print('Prepared readerV3; no binary/module/image write.')
