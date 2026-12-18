"""DirectX-only FE diagnostic; no Explorer or installation rerun."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
I=E/'integration-round1';s=(I/'guest-explorer-dx/explorer_dx.c').read_text().replace('#define DIRECTDRAW_VERSION 0x0700','#define DIRECTDRAW_VERSION 0x0300')
a=s.index(' ready(1);desktop();');s=s[:a]+''' ready(1);HDC dc=GetDC(0);note(11,GetDeviceCaps(dc,BITSPIXEL),GetDeviceCaps(dc,PLANES),GetDeviceCaps(dc,HORZRES),GetDeviceCaps(dc,VERTRES),0,0,0);ReleaseDC(0,dc);directx();done(1);ready(2);done(2);ready(3);done(3);ready(4);save();RegFlushKey(HKEY_LOCAL_MACHINE);S[3]=14;ExitWindowsEx(EWX_SHUTDOWN,0);for(;;){S[248]++;Sleep(100);}
}
'''
(I/'source/directx_fe.c').write_text(s,encoding='utf-8')
c=(I/'source/run_explorer.py').read_text().replace("assert tag.startswith('me-explorer-')","assert tag.startswith('fe-r10e-dx')").replace("watch=read('Me-actual-module-watches.json')['targets']","watch=fe_watch()")
needle='b=Back();watch=';assert needle in c
extra="""
def fe_watch():
 from display_watchpoints import targets
 return [t for t in targets(prep['modules']['dibeng.dll']['profile_host_copy'])if t['module']in['cirrus.drv','dibeng.dll']]
"""
c=c.replace(needle,extra+'\n'+needle,1).replace('for boot in[1,2]:','for boot in[1]:',1)
a=c.index('  if boot==1:\n   # The next iteration');b=c.index("  ref=read('Me-native-shutdown-reference.json')",a);c=c[:a]+c[b:]
c=c.replace("'kind':'reboot'if boot==1 else'shutdown'","'kind':'shutdown'").replace("read('Me-native-shutdown-reference.json')","read('FE-native-shutdown-reference.json')").replace('Explorer_two_boots_completed_native_shutdown_verified','FE_DirectX_probe_native_shutdown_verified').replace("'native_reboot_requested':len(boots)>0 and 'native_exit_request'in boots[0]","'native_reboot_requested':False")
dest=I/'source/run_fe_dx.py';compile(c,str(dest),'exec');dest.write_text(c,encoding='utf-8');print('FE native DX-only workload and controller prepared',flush=True)
