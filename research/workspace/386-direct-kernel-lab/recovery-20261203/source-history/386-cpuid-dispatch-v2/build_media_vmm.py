from pathlib import Path
import sys,json,struct,subprocess,hashlib
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch-v2';P=O/'media-me';P.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'386-cpu-identification-audit/iso-update'));from microsoft_fdi import extract
rp=R/'winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch'
original=(rp/'VMM32-original-W3.VXD').read_bytes();gated=(O/'me/VMM32-W3.VXD').read_bytes()
def module(data,name):
 w=struct.unpack_from('<I',data,60)[0];assert data[w:w+2]==b'W3'
 for i in range(struct.unpack_from('<H',data,w+4)[0]):
  at=w+16+i*16
  if data[at:at+8].strip()==name.encode():return struct.unpack_from('<I',data,at+8)[0]
 raise AssertionError(name)
def obj(data,le,idx):
 u=lambda o:struct.unpack_from('<I',data,le+o)[0]
 at=le+u(0x40)+idx*24;size,base,flags,page,np,_=struct.unpack_from('<6I',data,at);ps=u(0x28);assert ps==4096
 offsets=[]
 for n in range(np):
  p=le+u(0x48)+(page-1+n)*4;physical=int.from_bytes(data[p:p+3],'big');assert physical>0 and data[p+3]==0
  offsets.append(u(0x80)+(physical-1)*ps)
 return at,size,offsets,b''.join(data[p:p+ps]for p in offsets)
reports=[]
for name,component,index in [('VMM32.VXD','VMM',17),('NTKERN.VXD','NTKERN',0)]:
 if component=='VMM':path=P/'VMM32-media.VXD'
 else:
  result=extract(R/'winme-386-audit/original/WIN9X/WIN_20.CAB',P/'stock',['ntkern.vxd']);assert result['Microsoft_FDICopy_success'];path=P/'stock/ntkern.vxd'
 stock=path.read_bytes();le=module(stock,component)if component=='VMM'else struct.unpack_from('<I',stock,60)[0]
 assert stock[le:le+2]==b'LE'
 rec,size,offsets,code=obj(stock,le,index);_,origsize,_,origcode=obj(original,module(original,component),index);_,newsize,_,newcode=obj(gated,module(gated,component),index)
 assert size==origsize and code[:size]==origcode[:size],(name,'distribution and diagnosed code differ',size,origsize)
 assert newsize<=len(code) and len(newcode)==len(code)
 b=bytearray(stock)
 for n,at in enumerate(offsets):b[at:at+4096]=newcode[n*4096:(n+1)*4096]
 struct.pack_into('<I',b,rec,newsize)
 dest=P/name;dest.write_bytes(b)
 reports.append({'file':name,'component':component,'object':index+1,'distribution_object_original_exact':True,'code_object_bytes_before':size,'code_object_bytes_after':newsize,'other_distribution_objects_and_fixups_preserved':True,'sha256':hashlib.sha256(b).hexdigest(),'path':str(dest)})
(O/'media-VMM-build.json').write_text(json.dumps(reports,indent=2));print(json.dumps(reports,indent=2))
