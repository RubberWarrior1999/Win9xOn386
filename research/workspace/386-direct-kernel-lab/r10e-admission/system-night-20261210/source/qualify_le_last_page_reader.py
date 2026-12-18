"""Synthetic in-memory regressions: declared file prefix versus virtual tail."""
from pathlib import Path
import sys,json,struct,hashlib,datetime
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from le_readonly_v2 import LE as Old
from le_readonly_v3 import LE
def fixture(last=708,pages=2,size=8192,trailer=b'TRAILER\xcd\x20\x17\x00\x01\x00'):
 h=128;dp=4096;length=dp+(pages-1)*4096+last
 raw=bytearray(length+len(trailer));raw[:2]=b'MZ';struct.pack_into('<I',raw,60,h);raw[h:h+2]=b'LE'
 struct.pack_into('<HH',raw,h+8,2,4)
 for off,val in [(0x14,pages),(0x28,4096),(0x2c,last),(0x40,0xc4),(0x44,1),(0x48,0xdc),(0x68,0xf0),(0x6c,0x100),(0x5c,0x100),(0x80,dp)]:struct.pack_into('<I',raw,h+off,val)
 struct.pack_into('<6I',raw,h+0xc4,size,0,0x2005,1,pages,0)
 for k in range(pages):
  at=h+0xdc+4*k;raw[at:at+3]=(k+1).to_bytes(3,'big');raw[at+3]=0
  n=last if k==pages-1 else 4096;start=dp+k*4096;raw[start:start+n]=bytes([0x11+k])*n
 raw[length:]=trailer
 return raw
rows=[]
for last in [0,1,708,1144,4096]:
 b=fixture(last);le=LE(bytes(b));expected=b'\x11'*4096+b'\x12'*last+bytes(4096-last)
 assert le.buffers[1]==expected
 assert b'\xcd\x20\x17\0\x01\0' not in le.buffers[1]
 rows.append({'name':'literal last-page size '+str(last)+' and trailer exclusion','pass':True,'fixture_SHA256':hashlib.sha256(b).hexdigest()})
b=fixture(708,size=9216);assert LE(bytes(b)).buffers[1][-1024:]==bytes(1024)
rows.append({'name':'virtual object tail beyond mapped pages remains zero','pass':True})
def rejects(name,b):
 try:LE(bytes(b))
 except (AssertionError,ValueError) as ex:rows.append({'name':name,'pass':True,'rejection':repr(ex)})
 else:raise AssertionError(('invalid fixture accepted',name))
b=fixture(708,trailer=b'');rejects('truncated declared file data is rejected, not padded',b[:-1])
b=fixture();struct.pack_into('<I',b,128+0x2c,4097);rejects('last page larger than page size',b)
b=fixture();b[128+0xdc+7]=2;rejects('invalid page is not present zero-filled memory',b)
b=fixture();b[128+0xdc+4:128+0xdc+7]=(3).to_bytes(3,'big');rejects('physical page beyond declared count',b)
b=fixture(5,pages=1,size=6,trailer=b'$metadata');b[4096:4101]=bytes.fromhex('cd20588033')
old=Old(bytes(b)).buffers[1];new=LE(bytes(b)).buffers[1]
assert old==bytes.fromhex('cd2058803324') and new==bytes.fromhex('cd2058803300')
rows.append({'name':'IFSMGR-like inline DWORD trailer byte regression','pass':True,
 'old_model':old.hex(),'native_model':new.hex(),'old_device':hex(struct.unpack_from('<I',old,2)[0]>>16),
 'correct_device':hex(struct.unpack_from('<I',new,2)[0]>>16),'fixture_SHA256':hashlib.sha256(b).hexdigest()})
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'controls':rows,'images_saved':False,
 'native_selection_and_zero_tail_proof':'LE-native-last-page-proof.json','Windows_or_ISO_modified':False}
(N/'LE-last-page-reader-qualification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'controls':len(rows),'all_passed':True,'images_created':False}))
