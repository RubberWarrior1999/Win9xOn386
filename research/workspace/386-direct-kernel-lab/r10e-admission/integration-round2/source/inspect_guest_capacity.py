from pathlib import Path
import sys,struct,json,importlib.util
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
rows=[]
for tag in ['me-apps-4','fe-r10e-dx1']:
 f=fat_class()(E/'windows'/tag/'disk.img')
 try:rows.append({'case':tag,'free_bytes':sum(struct.unpack_from('<H',f.fat,2*c)[0]==0 for c in range(2,f.count+2))*f.cb,'cluster_bytes':f.cb})
 finally:f.close()
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
out={'UTC':now(),'images':rows,'pycdlib_available':importlib.util.find_spec('pycdlib')is not None,'no_image_resized_or_cloned':True}
write('integration-round2/guest-capacity.json',out);print(json.dumps(out,indent=2))
