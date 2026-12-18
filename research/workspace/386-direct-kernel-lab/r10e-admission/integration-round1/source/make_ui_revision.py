"""Repair only diagnostic UI/presentation checks; retain completed R1 source."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
I=E/'integration-round1';s=(I/'guest-explorer-dx/explorer_dx.c').read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
s=s.replace('"C:\\\\R10EPER.DAT"','PERSIST_FILE').replace('"C:\\\\R10UX1.BIN"','LOG_FIRST_FILE').replace('"C:\\\\R10UX2.BIN"','LOG_SECOND_FILE')
assert 'R10EPER.DAT'not in s
replace('keybd_event(k,0,up?KEYEVENTF_KEYUP:0,0);','keybd_event(k,(BYTE)MapVirtualKeyA(k,0),up?KEYEVENTF_KEYUP:0,0);')
helpers=r'''
static HWND menu_found,child_list,last_folder;
static BOOL same(const char*a,const char*b){while(*a&&*a==*b){a++;b++;}return *a==*b;}
static BOOL CALLBACK menu_enum(HWND w,LPARAM unused){char c[64];GetClassNameA(w,c,64);if(IsWindowVisible(w)&&(same(c,"#32768")||same(c,"BaseBar")))menu_found=w;return TRUE;}
static HWND visible_menu(void){menu_found=0;EnumWindows(menu_enum,0);return menu_found;}
static BOOL CALLBACK child_enum(HWND w,LPARAM unused){char c[64];GetClassNameA(w,c,64);if(same(c,"SysListView32"))child_list=w;return TRUE;}
static void close_folder(void){if(!last_folder)return;PostMessageA(last_folder,WM_CLOSE,0,0);for(DWORD n=0;n<240&&IsWindow(last_folder);n++)Sleep(250);note(26,IsWindow(last_folder),(DWORD)last_folder,0,0,0,0,0);if(IsWindow(last_folder))errors++;last_folder=0;}
'''
replace('static void desktop(void){',helpers+'\nstatic void desktop(void){')
a=s.index(' HWND start=tray?');b=s.index('char cls[64];',a)
s=s[:a]+''' HWND start=tray?FindWindowExA(tray,0,"Button",0):0;SetForegroundWindow(tray);DWORD method=1;BOOL posted=PostMessageA(start,BM_CLICK,0,0);Sleep(1000);HWND menu=visible_menu();
 if(!menu){method=2;key(VK_CONTROL,FALSE);Sleep(100);key(VK_ESCAPE,FALSE);Sleep(100);key(VK_ESCAPE,TRUE);Sleep(100);key(VK_CONTROL,TRUE);Sleep(1000);menu=visible_menu();}
 note(13,method,posted,(DWORD)menu,menu?IsWindowVisible(menu):0,0,0,0);if(!menu)errors++;
 '''+s[b:]
replace('static void applications(void){key(VK_ESCAPE,FALSE);key(VK_ESCAPE,TRUE);','static void applications(void){key(VK_ESCAPE,FALSE);Sleep(100);key(VK_ESCAPE,TRUE);Sleep(300);')
replace('DWORD ex=WinExec("explorer.exe C:\\\\WINDOWS",SW_SHOWNORMAL);',r'''BOOL dir=CreateDirectoryA("C:\\R10EFOLD",0);if(!dir&&GetLastError()!=ERROR_ALREADY_EXISTS)errors++;const char*names[3]={"C:\\R10EFOLD\\ONE.TXT","C:\\R10EFOLD\\TWO.TXT","C:\\R10EFOLD\\THREE.TXT"};for(DWORD j=0;j<3;j++){DWORD wrote=0;HANDLE file=CreateFileA(names[j],GENERIC_WRITE,FILE_SHARE_READ,0,CREATE_ALWAYS,0,0);if(file==INVALID_HANDLE_VALUE){errors++;continue;}const char*t="Private R10e folder fixture.\r\n";BOOL ok=WriteFile(file,t,lstrlenA(t),&wrote,0)&&FlushFileBuffers(file);CloseHandle(file);if(!ok)errors++;}DWORD ex=WinExec("explorer.exe C:\\R10EFOLD",SW_SHOWNORMAL);''')
replace('note(22,ex,(DWORD)ew,0,0,0,0,0);if(ex<=31||!ew)errors++;',r'''DWORD items=0,timedout=0;for(DWORD n=0;n<480&&!items;n++){child_list=0;if(ew)EnumChildWindows(ew,child_enum,0);DWORD_PTR value=0;if(child_list){if(!SendMessageTimeoutA(child_list,0x1004,0,0,SMTO_ABORTIFHUNG,200,&value))timedout++;else items=(DWORD)value;}if(!items)Sleep(250);}note(22,ex,(DWORD)ew,(DWORD)child_list,items,timedout,ew?IsWindowVisible(ew):0,0);if(ex<=31||!ew||!items)errors++;last_folder=ew;if(ew)RedrawWindow(ew,0,0,RDW_INVALIDATE|RDW_UPDATENOW|RDW_ALLCHILDREN);Sleep(1000);''')
replace('if(ew)SendMessageA(ew,WM_CLOSE,0,0);','/* Keep the populated folder visible for the phase2 screenshot. */')
replace('static void directx(void){HWND w=', 'static void directx(void){close_folder();HWND w=')
replace('for(DWORD i=0;i<3;i++){LPDIRECTDRAW dd=0;', 'for(DWORD i=0;i<1;i++){LPDIRECTDRAW dd=0;')
replace('if(SUCCEEDED(hr))blits(dd,i);','/* R1 already covers system-memory blits; R2 tests actual presentation. */')
replace('DWORD before=GetPixel(screen,p.x+8,p.y+8);hr=IDirectDrawSurface_Blt(primary,&r,0,0,DDBLT_COLORFILL|DDBLT_WAIT,&fx);GdiFlush();DWORD after=GetPixel(screen,p.x+8,p.y+8);',r'''SetForegroundWindow(w);BringWindowToTop(w);UpdateWindow(w);Sleep(300);DWORD before=GetPixel(screen,p.x+8,p.y+8);fx.dwFillColor=0;HRESULT blackhr=IDirectDrawSurface_Blt(primary,&r,0,0,DDBLT_COLORFILL|DDBLT_WAIT,&fx);GdiFlush();DWORD black=GetPixel(screen,p.x+8,p.y+8);fx.dwFillColor=15;hr=IDirectDrawSurface_Blt(primary,&r,0,0,DDBLT_COLORFILL|DDBLT_WAIT,&fx);GdiFlush();DWORD after=GetPixel(screen,p.x+8,p.y+8);note(40,blackhr,black,hr,after,black!=after,0,0);if(FAILED(blackhr)||FAILED(hr)||black==after)errors++;''')
# Sound/Input were already invoked in R1. No repeat is needed to repair menu,
# folder-paint and primary-presentation evidence.
a=s.index(' HMODULE snd=LoadLibraryA(');b=s.index('\n}',a);s=s[:a]+s[b:]
replace('storage();S[300]=bootpass;', 'storage();S[300]=bootpass;S[301]=GetCurrentProcessId();S[302]=GetCurrentThreadId();')
replace('RegFlushKey(HKEY_LOCAL_MACHINE);S[3]=14;ExitWindowsEx(bootpass==1?EWX_REBOOT:EWX_SHUTDOWN,0);','S[322]=RegFlushKey(HKEY_LOCAL_MACHINE);S[3]=14;S[320]=ExitWindowsEx(bootpass==1?EWX_REBOOT:EWX_SHUTDOWN,0);S[321]=GetLastError();S[323]=1;')
(I/'source/explorer_ui_r2.c').write_text(s,encoding='utf-8')
print('Prepared diagnostic R2: menu sequencing, real folder item count and contrasting primary fills; no new Windows patch',flush=True)
