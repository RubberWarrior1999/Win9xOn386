"""Classify three raw matches without treating linear byte matches as code."""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import pefile,capstone as C
parent=json.loads((N/'Me-changed-Interlocked-interior-reference-scan.json').read_text());out=[]
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32)
def encint(b,p,end):
 v=0
 for _ in range(10):
  assert p<end;x=b[p];p+=1;v=(v<<7)|(x&127)
  if not x&128:return v,p
 raise ValueError('Overlong ENCINT')
for hit in parent['hits']:
 p=Path(hit['path']);b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==hit['SHA256']
 if hit['kind']=='raw_short_transfer':
  pe=pefile.PE(data=b);a=int(hit['RVA'],16);ins=list(md.disasm(pe.get_data(0x4389,32),0x4389))
  owner=next(i for i in ins if i.address<=a<i.address+i.size)
  assert owner.address==0x438c and owner.bytes.hex()=='ff74240c' and owner.mnemonic=='push' and a==0x438d
  out.append(dict(hit=hit,classification='74h is ModR/M inside a declared slow-path PUSH, not JE',
   instruction_RVA=hex(owner.address),instruction_bytes=owner.bytes.hex(),instruction=owner.mnemonic+' '+owner.op_str,
   root_evidence='Original CompareExchange slow pointer 4389h; bytes identical in active ISO and stock'))
 else:
  assert b[:4]==b'ITSF' and struct.unpack_from('<II',b,4)==(3,0x60)
  directory,directory_bytes=struct.unpack_from('<QQ',b,0x48);data_base=struct.unpack_from('<Q',b,0x58)[0]
  assert directory+directory_bytes<=len(b) and b[directory:directory+4]==b'ITSP'
  header=struct.unpack_from('<I',b,directory+8)[0];chunk_size=struct.unpack_from('<I',b,directory+0x10)[0];chunks=struct.unpack_from('<I',b,directory+0x2c)[0]
  assert header==0x54 and chunk_size==0x1000 and header+chunks*chunk_size==directory_bytes
  entries=[]
  for j in range(chunks):
   start=directory+header+j*chunk_size;block=b[start:start+chunk_size]
   if block[:4]==b'PMGI':continue
   assert block[:4]==b'PMGL';free=struct.unpack_from('<I',block,4)[0];end=chunk_size-free;q=20;local=[]
   assert 20<=end<=chunk_size-2
   while q<end:
    length,q=encint(block,q,end);assert length and q+length<=end
    name=block[q:q+length].decode('utf-8');q+=length
    section,q=encint(block,q,end);offset,q=encint(block,q,end);size,q=encint(block,q,end)
    local.append(dict(name=name,section=section,offset=offset,bytes=size))
   assert q==end and len(local)==struct.unpack_from('<H',block,chunk_size-2)[0];entries.extend(local)
  content=next(e for e in entries if e['name']=='::DataSpace/Storage/MSCompressed/Content')
  control=next(e for e in entries if e['name']=='::DataSpace/Storage/MSCompressed/ControlData')
  assert content['section']==control['section']==0
  lo=data_base+content['offset'];hi=lo+content['bytes'];ca=data_base+control['offset']
  assert hi<=len(b) and b[ca+4:ca+8]==b'LZXC' and lo<=int(hit['offset'],16)<hi
  out.append(dict(hit=hit,classification='Physical bytes inside MSCompressed Content stream, not an executable address reference',
   directory_entries=len(entries),ITSF_data_base=hex(data_base),compressed_content_file_range_exclusive=[hex(lo),hex(hi)],
   LZXC_control_signature_verified=True,no_decompression_or_embedded_topic_code_claim=True))
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'parent_SHA256':hashlib.sha256((N/'Me-changed-Interlocked-interior-reference-scan.json').read_bytes()).hexdigest(),
 'classified':out,'raw_matches':len(out),'actual_instruction_entries_established':0,
 'remaining':['Computed/encoded/generated references','Live indirect writers and module identities','Windows regression and native timing'],
 'format_references':['https://tika.apache.org/3.3.2/api/org/apache/tika/parser/microsoft/chm/ChmPmglHeader.html',
 'https://svn.apache.org/repos/asf/tika/site/publish/3.3.0/api/org/apache/tika/parser/microsoft/chm/package-summary.html',
 'https://github.com/kyz/libmspack/blob/master/libmspack/mspack/mspack.h'],
 'global_entry_closure':False,'Windows_disks_ISOs_modified':False}
p=N/'Me-Interlocked-interior-match-classification.json';assert not p.exists();p.write_text(json.dumps(result,indent=2));print(json.dumps({'raw_matches':len(out),'actual_instruction_entries_established':0,'CHM_format_classified':True}))
