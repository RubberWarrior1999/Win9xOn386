"""One bounded UI-only trial: bind the exact folder, not the first cabinet."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
I=E/'integration-round1';s=(I/'guest-explorer-ui-r3/explorer_dx.c').read_text().replace('R10EFOLD','R10EU4')
needle='static void desktop(void){';a=s.index(needle);b=s.index('static void applications(void)',a)
part=s[a:b];cut=part.index(' HWND start=tray?');part=part[:cut]+r'''
 HWND start=tray?FindWindowExA(tray,0,"Button",0):0;DWORD_PTR response=0;BOOL responsive=tray&&SendMessageTimeoutA(tray,WM_NULL,0,0,SMTO_ABORTIFHUNG,2000,&response);RECT r;BOOL rect=start&&GetWindowRect(start,&r);int x=rect?(r.left+r.right)/2:25,y=rect?(r.top+r.bottom)/2:468;SetCursorPos(x,y);mouse_event(MOUSEEVENTF_LEFTDOWN,0,0,0,0);Sleep(100);mouse_event(MOUSEEVENTF_LEFTUP,0,0,0,0);Sleep(5000);note(14,(DWORD)start,responsive,rect,x,y,0,0);
 /* Menu class recognition is not used as a success predicate. The signed
  * screenshot is independently certified; no automatic fallback toggles it. */
}
'''
s=s[:a]+part+s[b:]
a=s.index('static void applications(void){');b=s.index('static void blits(',a);old=s[a:b];start=old.index('BOOL dir=CreateDirectoryA');end=old.index('DWORD moves=0;');body=old[start:end]
oldfind='HWND ew=0;for(DWORD i=0;i<240&&!ew;i++){ew=FindWindowA("CabinetWClass",0);if(!ew)ew=FindWindowA("ExploreWClass",0);if(!ew)Sleep(250);}'
assert body.count(oldfind)==1
helper=r'''
static HWND exact_folder;
static BOOL CALLBACK exact_folder_enum(HWND w,LPARAM unused){char c[64],t[128];GetClassNameA(w,c,64);GetWindowTextA(w,t,128);if(!same(c,"CabinetWClass")&&!same(c,"ExploreWClass"))return TRUE;for(DWORD j=0;t[j];j++)if(t[j]>='a'&&t[j]<='z')t[j]-=32;for(DWORD j=0;t[j];j++){const char*want="R10EU4";DWORD k=0;while(want[k]&&t[j+k]==want[k])k++;if(!want[k]&&IsWindowVisible(w)){exact_folder=w;return FALSE;}}return TRUE;}
'''
body=body.replace('explorer.exe C:\\\\R10EU4','explorer.exe /n,C:\\\\R10EU4')
body=body.replace(oldfind,'HWND ew=0;for(DWORD i=0;i<720&&!ew;i++){exact_folder=0;EnumWindows(exact_folder_enum,0);ew=exact_folder;if(!ew)Sleep(250);}')
body=body.replace('if(ex<=31||!ew||!items)errors++;','if(ex<=31||!ew||items!=3)errors++;GetWindowTextA(ew,(char*)&J[32],128);')
new=helper+'\nstatic void applications(void){key(VK_ESCAPE,FALSE);Sleep(100);key(VK_ESCAPE,TRUE);Sleep(300);'+body+'\n}\n'
s=s[:a]+new+s[b:]
a=s.index('static void directx(void){');b=s.index('void WINAPI entry(void)',a);s=s[:a]+'static void directx(void){close_folder();}\n'+s[b:]
s=s.replace('ExitWindowsEx(bootpass==1?EWX_REBOOT:EWX_SHUTDOWN,0)','ExitWindowsEx(EWX_SHUTDOWN,0)')
(I/'source/explorer_ui_r4.c').write_text(s,encoding='utf-8')
c=(I/'source/run_explorer.py').read_text().replace('for boot in[1,2]:','for boot in[1]:',1)
a=c.index('  if boot==1:\n   # The next iteration');b=c.index("  ref=read('Me-native-shutdown-reference.json')",a);c=c[:a]+c[b:]
c=c.replace("'kind':'reboot'if boot==1 else'shutdown'","'kind':'shutdown'").replace('Explorer_two_boots_completed_native_shutdown_verified','Me_folder_identity_native_shutdown_verified').replace("'native_reboot_requested':len(boots)>0 and 'native_exit_request'in boots[0]","'native_reboot_requested':False")
dest=I/'source/run_folder_identity.py';compile(c,str(dest),'exec');dest.write_text(c,encoding='utf-8')
print('Prepared UI-only exact-folder trial; no DirectX or native-reboot repetition',flush=True)
