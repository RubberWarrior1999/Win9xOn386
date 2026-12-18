"""Read actual closed Me8 and FE cursor checkpoints. No media extraction."""
from pathlib import Path
import sys,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import pefile
from vm_support import fat_class
from checkpoint_view import fat_view
NAMES=['DDRAW.DLL','DSOUND.DLL','DINPUT.DLL','D3DIM.DLL','D3DHAL.DLL','D3DRM.DLL','D3DIM700.DLL','DPLAYX.DLL','DDHELP.EXE','DCIMAN32.DLL','DXDIAG.EXE']
out={}
for system,case in [('98fe',E/'windows/fe-cursor-2'),('me',E/'windows/me-graphics-8')]:
 f=fat_class()(case/'disk.img') if(case/'disk.img').exists() else fat_view(case)
 rows=[]
 try:
  for name in NAMES:
   row={'guest_path':'WINDOWS/SYSTEM/'+name};rows.append(row)
   try:raw=f.read(row['guest_path'])
   except (KeyError,FileNotFoundError):raw=None
   if not raw:row['present']=False;continue
   row.update(present=True,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
   try:
    p=pefile.PE(data=raw,fast_load=False)
    if hasattr(p,'VS_FIXEDFILEINFO'):
     v=p.VS_FIXEDFILEINFO[0];row['file_version']='.'.join(str(x) for x in [v.FileVersionMS>>16,v.FileVersionMS&65535,v.FileVersionLS>>16,v.FileVersionLS&65535]);row['product_version']='.'.join(str(x)for x in[v.ProductVersionMS>>16,v.ProductVersionMS&65535,v.ProductVersionLS>>16,v.ProductVersionLS&65535])
    row['creation_exports']=[x.name.decode('ascii','replace')for x in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])if x.name and any(k in x.name for k in [b'DirectDraw',b'DirectSound',b'DirectInput'])]
    p.close()
   except pefile.PEFormatError as ex:row['PE_parse_error']=str(ex)
 finally:f.close()
 out[system]={'source_checkpoint':str(case),'source_is_not_running_VM':True,'components':rows,'runtime_interfaces_invoked_by_this_inventory':False,'file_version_not_runtime_capability':True}
write('integration-round1/installed-DirectX-components.json',out)
for system,x in out.items():print(system,[(r['guest_path'].split('/')[-1],r.get('file_version'),r.get('creation_exports'),r['present'])for r in x['components']],flush=True)
