"""Inspect exact native SE driver/source formats, without transplanting Me code."""
from pathlib import Path
import sys,struct,json,hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-complete-audit';N=O/'native-source';N.mkdir(exist_ok=True)
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/iso-update'));sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'))
from microsoft_fdi import extract
import pefile,capstone
rows=[];md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.skipdata=True
for source in json.loads((O/'source-native-and-provider-members.json').read_text()):
 name=source['name']
 if name.lower()not in ['ntkern.vxd','vtcp.386','vip.386','vdhcp.386','msoert2.dll']:continue
 result=extract(Path(source['cab']),N,[name]);assert result['Microsoft_FDICopy_success'];b=(N/name).read_bytes();ne=struct.unpack_from('<I',b,60)[0];fmt=b[ne:ne+2];blocks=[];row={'file':name,'sha256':hashlib.sha256(b).hexdigest(),'format':fmt.decode('ascii'),'sites':[],'modified':False}
 if fmt==b'PE':
  p=pefile.PE(data=b)
  for s in p.sections:
   if s.Characteristics&0x20000000:blocks.append((s.Name.strip(b'\0').decode(),s.VirtualAddress,s.get_data()[:s.Misc_VirtualSize]))
 elif fmt==b'LE':
  u=lambda at:struct.unpack_from('<I',b,ne+at)[0]
  pagesize=u(0x28);assert 0<pagesize<=65536 and pagesize&(pagesize-1)==0
  row['LE_page_size']=pagesize
  for i in range(u(0x44)):
   size,base,flags,page,np,res=struct.unpack_from('<6I',b,ne+u(0x40)+i*24)
   if not flags&4:continue
   data=bytearray()
   for j in range(np):
    m=ne+u(0x48)+(page-1+j)*4;physical=int.from_bytes(b[m:m+3],'big');fl=b[m+3]
    if fl in [1,2]or not physical:data+=bytes(pagesize);continue
    assert fl==0,(name,'unsupported LE page type',fl)
    start=u(0x80)+(physical-1)*pagesize;assert start<len(b);data+=b[start:start+pagesize].ljust(pagesize,b'\0')
   blocks.append(('object'+str(i+1),base,bytes(data[:size])))
 else:row['status']='Requires separate compressed-image inspection'
 for label,base,data in blocks:
  ins=list(md.disasm(data,base))
  for ix,i in enumerate(ins):
   if i.mnemonic in ['cmpxchg','lock cmpxchg','xadd','lock xadd','bswap','cpuid','cmpxchg8b']:
    row['sites'].append({'object':label,'address':hex(i.address),'instruction':i.mnemonic+' '+i.op_str,'bytes':i.bytes.hex(),'context':[{'address':hex(v.address),'instruction':v.mnemonic+' '+v.op_str,'bytes':v.bytes.hex()}for v in ins[max(0,ix-3):ix+4]],'execution_or_guard_verified':False})
 rows.append(row);print(name,len(row['sites']),'candidates',flush=True)
(O/'native-source-audit.json').write_text(json.dumps(rows,indent=2))
