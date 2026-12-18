"""Read the closed Me3 logical checkpoint, never the live filesystem image."""
from pathlib import Path
import sys,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
f=fat_view(E/'windows/me-explorer-3');rows=[]
try:
 for path in ['WINDOWS/SYSTEM/SB16SND.DRV','WINDOWS/SYSTEM/SB16.VXD','WINDOWS/SYSTEM/CSPMAN.DLL','WINDOWS/SYSTEM/SBFM.DRV','WINDOWS/SYSTEM/MMDEVLDR.VXD','WINDOWS/SYSTEM/MMCI.DLL','WINDOWS/INF/SB16AWE.INF','WINDOWS/INF/WAVE.INF','WINDOWS/SYSTEM/SETUPAPI.DLL']:
  raw=f.read(path);rows.append({'path':path,'present':raw is not None,'bytes':len(raw)if raw else 0,'sha256':hashlib.sha256(raw).hexdigest()if raw else None})
  if raw and path.endswith('.INF'):
   packed=zlib.compress(raw,9);target=E/'integration-round2'/Path(path).name;target=target.with_suffix(target.suffix+'.zlib');target.write_bytes(packed);assert zlib.decompress(packed)==raw
finally:f.close()
write('integration-round2/Me-local-audio-driver-inventory.json',{'UTC':now(),'source':'Me3 verified logical checkpoint, not live Me4','files':rows,'hardware_selected':'Investigating stock SB16 ISA driver; no active-device claim yet','download':False});print(json.dumps(rows,indent=2))
