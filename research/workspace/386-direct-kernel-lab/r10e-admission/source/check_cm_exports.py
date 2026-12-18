"""Confirm the resource-probe entry points in the retained native Me DLL."""
from common import *
import sys,struct
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
f=fat_class()(D/'windows/me-A5/disk.img')
try:b=f.read('WINDOWS/SYSTEM/CFGMGR32.DLL')
finally:f.close()
pe=struct.unpack_from('<I',b,60)[0];count=struct.unpack_from('<H',b,pe+6)[0];size=struct.unpack_from('<H',b,pe+20)[0];opt=pe+24;assert struct.unpack_from('<H',b,opt)[0]==0x10b
def off(rva):
 for i in range(count):
  p=opt+size+40*i;vsize,va,rawsize,raw=struct.unpack_from('<4I',b,p+8)
  if va<=rva<va+max(vsize,rawsize):return raw+rva-va
 raise ValueError(hex(rva))
export_rva,export_bytes=struct.unpack_from('<2I',b,opt+96);exp=off(export_rva);n=struct.unpack_from('<I',b,exp+24)[0];funcs,names,ords=struct.unpack_from('<3I',b,exp+28);exports={}
for i in range(n):
 p=off(struct.unpack_from('<I',b,off(names)+4*i)[0]);name=b[p:b.index(0,p)].decode('ascii');ordinal=struct.unpack_from('<H',b,off(ords)+2*i)[0];exports[name]=struct.unpack_from('<I',b,off(funcs)+4*ordinal)[0]
selected={n:exports.get(n) for n in ['CM_Get_DevNode_Status','CM_Get_First_Log_Conf','CM_Free_Log_Conf_Handle']};assert all(selected.values())
details={}
for name,rva in selected.items():
 p=off(rva);forwarded=export_rva<=rva<export_rva+export_bytes
 details[name]={'RVA':rva,'forwarded':forwarded,'target':b[p:b.index(0,p)].decode('ascii') if forwarded else None,'bytes':b[p:p+32].hex()}
result={'DLL_sha256':hashlib.sha256(b).hexdigest(),'named_export_RVAs':selected,'export_directory_RVA':export_rva,'export_directory_bytes':export_bytes,'details':details,'all_present':True,'presence_alone_not_implementation_or_acyclic_resolution_proof':True};write('Me-native-CM-export-audit.json',result);print(result,flush=True)
