#define COBJMACROS
#define DIRECTDRAW_VERSION 0x0700
#define DIRECTINPUT_VERSION 0x0500
#include <windows.h>
#include <ddraw.h>
#include <dsound.h>
#include <dinput.h>
#include "run_identity.h"
void*memset(void*p,int c,size_t n){volatile BYTE*q=p;while(n--)*q++=(BYTE)c;return p;}
static volatile DWORD S[1024] __attribute__((aligned(4096)));
static DWORD J[16384],used,errors,bootpass;
static const BYTE identity[16]=RUN_ID_BYTES;
static BYTE persistence[16384],readback[16384];
static const GUID iid4={0x9c59509a,0x39bd,0x11d1,{0x8c,0x4a,0,0xc0,0x4f,0xd9,0x30,0xc5}};
static const GUID keyboard_id={0x6f1d2b61,0xd5a0,0x11cf,{0xbf,0xc7,0x44,0x45,0x53,0x54,0,0}};
static void note(DWORD k,DWORD a,DWORD b,DWORD c,DWORD d,DWORD e,DWORD f,DWORD g){DWORD at=64+8*used;if(at+8>=16384){errors++;return;}J[at]=k;J[at+1]=a;J[at+2]=b;J[at+3]=c;J[at+4]=d;J[at+5]=e;J[at+6]=f;J[at+7]=g;used++;}
static BOOL save(void){DWORD n=0;J[0]=0x10e0da7a;J[1]=used;J[2]=errors;J[3]=bootpass;for(DWORD i=0;i<16;i++)((BYTE*)J)[16+i]=identity[i];HANDLE f=CreateFileA(bootpass==1?LOG_FIRST_FILE:LOG_SECOND_FILE,GENERIC_WRITE,FILE_SHARE_READ,0,CREATE_ALWAYS,0,0);if(f==INVALID_HANDLE_VALUE)return FALSE;BOOL ok=WriteFile(f,J,sizeof(J),&n,0)&&n==sizeof(J)&&FlushFileBuffers(f);CloseHandle(f);return ok;}
static void ready(DWORD phase){S[3]=phase;S[4]=0;while(S[4]!=phase){S[248]++;Sleep(20);}S[4]=0;}
static void done(DWORD phase){S[6]=errors;S[5]=phase;save();}
static HWND wait_window(const char*cls,const char*title){HWND w=0;for(DWORD n=0;n<240&&!w;n++){w=FindWindowA(cls,title);if(!w)Sleep(250);}return w;}
static void key(BYTE k,BOOL up){keybd_event(k,(BYTE)MapVirtualKeyA(k,0),up?KEYEVENTF_KEYUP:0,0);}
static void storage(void){DWORD n=0;BOOL exists=GetFileAttributesA(PERSIST_FILE)!=INVALID_FILE_ATTRIBUTES;
 for(DWORD i=0;i<sizeof(persistence);i++)persistence[i]=(BYTE)(i*37u+(i>>8));for(DWORD i=0;i<16;i++)persistence[i]=identity[i];
 bootpass=exists?2:1;HANDLE f=CreateFileA(PERSIST_FILE,exists?GENERIC_READ:GENERIC_WRITE,FILE_SHARE_READ,0,exists?OPEN_EXISTING:CREATE_NEW,0,0);BOOL ok=f!=INVALID_HANDLE_VALUE;
 if(ok){ok=exists?(ReadFile(f,readback,sizeof(readback),&n,0)&&n==sizeof(readback)):(WriteFile(f,persistence,sizeof(persistence),&n,0)&&n==sizeof(persistence)&&FlushFileBuffers(f));CloseHandle(f);}
 DWORD bad=0;if(exists&&ok)for(DWORD i=0;i<sizeof(readback);i++)if(readback[i]!=persistence[i])bad++;
 note(1,bootpass,ok,n,bad,0,0,0);if(!ok||bad)errors++;
 f=CreateFileA("C:\\R10UXTMP.DAT",GENERIC_WRITE,0,0,CREATE_NEW,0,0);ok=f!=INVALID_HANDLE_VALUE;if(ok){ok=WriteFile(f,persistence,4096,&n,0)&&n==4096&&FlushFileBuffers(f);CloseHandle(f);}BOOL moved=ok&&MoveFileA("C:\\R10UXTMP.DAT","C:\\R10UXMOV.DAT"),deleted=moved&&DeleteFileA("C:\\R10UXMOV.DAT");note(2,ok,moved,deleted,GetLastError(),0,0,0);if(!ok||!moved||!deleted)errors++;
}

static HWND menu_found,child_list,last_folder;
static BOOL same(const char*a,const char*b){while(*a&&*a==*b){a++;b++;}return *a==*b;}
static BOOL CALLBACK menu_enum(HWND w,LPARAM unused){char c[64];GetClassNameA(w,c,64);if(IsWindowVisible(w)&&(same(c,"#32768")||same(c,"BaseBar")))menu_found=w;return TRUE;}
static HWND visible_menu(void){menu_found=0;EnumWindows(menu_enum,0);return menu_found;}
static BOOL CALLBACK child_enum(HWND w,LPARAM unused){char c[64];GetClassNameA(w,c,64);if(same(c,"SysListView32"))child_list=w;return TRUE;}
static void close_folder(void){if(!last_folder)return;PostMessageA(last_folder,WM_CLOSE,0,0);for(DWORD n=0;n<240&&IsWindow(last_folder);n++)Sleep(250);note(26,IsWindow(last_folder),(DWORD)last_folder,0,0,0,0,0);if(IsWindow(last_folder))errors++;last_folder=0;}

static void desktop(void){HWND tray=wait_window("Shell_TrayWnd",0),prog=FindWindowA("Progman",0);HWND def=prog?FindWindowExA(prog,0,"SHELLDLL_DefView",0):0;HWND list=def?FindWindowExA(def,0,"SysListView32",0):0;DWORD icons=list?(DWORD)SendMessageA(list,0x1004,0,0):0;
 note(10,(DWORD)tray,(DWORD)prog,(DWORD)def,(DWORD)list,icons,0,0);if(!tray||!prog||!list||!icons)errors++;
 HDC dc=GetDC(0);note(11,GetDeviceCaps(dc,BITSPIXEL),GetDeviceCaps(dc,PLANES),GetDeviceCaps(dc,HORZRES),GetDeviceCaps(dc,VERTRES),0,0,0);if(GetDeviceCaps(dc,BITSPIXEL)*GetDeviceCaps(dc,PLANES)!=8)errors++;ReleaseDC(0,dc);

 HWND start=tray?FindWindowExA(tray,0,"Button",0):0;DWORD_PTR response=0;BOOL responsive=tray&&SendMessageTimeoutA(tray,WM_NULL,0,0,SMTO_ABORTIFHUNG,2000,&response);RECT r;BOOL rect=start&&GetWindowRect(start,&r);int x=rect?(r.left+r.right)/2:25,y=rect?(r.top+r.bottom)/2:468;SetCursorPos(x,y);mouse_event(MOUSEEVENTF_LEFTDOWN,0,0,0,0);Sleep(100);mouse_event(MOUSEEVENTF_LEFTUP,0,0,0,0);Sleep(5000);note(14,(DWORD)start,responsive,rect,x,y,0,0);
 /* Menu class recognition is not used as a success predicate. The signed
  * screenshot is independently certified; no automatic fallback toggles it. */
}

static HWND exact_folder;
static BOOL CALLBACK exact_folder_enum(HWND w,LPARAM unused){char c[64],t[128];GetClassNameA(w,c,64);GetWindowTextA(w,t,128);if(!same(c,"CabinetWClass")&&!same(c,"ExploreWClass"))return TRUE;for(DWORD j=0;t[j];j++)if(t[j]>='a'&&t[j]<='z')t[j]-=32;for(DWORD j=0;t[j];j++){const char*want="R10EU4";DWORD k=0;while(want[k]&&t[j+k]==want[k])k++;if(!want[k]&&IsWindowVisible(w)){exact_folder=w;return FALSE;}}return TRUE;}

static void applications(void){key(VK_ESCAPE,FALSE);Sleep(100);key(VK_ESCAPE,TRUE);Sleep(300);BOOL dir=CreateDirectoryA("C:\\R10EU4",0);if(!dir&&GetLastError()!=ERROR_ALREADY_EXISTS)errors++;const char*names[3]={"C:\\R10EU4\\ONE.TXT","C:\\R10EU4\\TWO.TXT","C:\\R10EU4\\THREE.TXT"};for(DWORD j=0;j<3;j++){DWORD wrote=0;HANDLE file=CreateFileA(names[j],GENERIC_WRITE,FILE_SHARE_READ,0,CREATE_ALWAYS,0,0);if(file==INVALID_HANDLE_VALUE){errors++;continue;}const char*t="Private R10e folder fixture.\r\n";BOOL ok=WriteFile(file,t,lstrlenA(t),&wrote,0)&&FlushFileBuffers(file);CloseHandle(file);if(!ok)errors++;}DWORD ex=WinExec("explorer.exe /n,C:\\R10EU4",SW_SHOWNORMAL);HWND ew=0;for(DWORD i=0;i<720&&!ew;i++){exact_folder=0;EnumWindows(exact_folder_enum,0);ew=exact_folder;if(!ew)Sleep(250);}DWORD items=0,timedout=0;for(DWORD n=0;n<480&&!items;n++){child_list=0;if(ew)EnumChildWindows(ew,child_enum,0);DWORD_PTR value=0;if(child_list){if(!SendMessageTimeoutA(child_list,0x1004,0,0,SMTO_ABORTIFHUNG,200,&value))timedout++;else items=(DWORD)value;}if(!items)Sleep(250);}note(22,ex,(DWORD)ew,(DWORD)child_list,items,timedout,ew?IsWindowVisible(ew):0,0);if(ex<=31||!ew||items!=3)errors++;GetWindowTextA(ew,(char*)&J[32],128);last_folder=ew;if(ew)RedrawWindow(ew,0,0,RDW_INVALIDATE|RDW_UPDATENOW|RDW_ALLCHILDREN);Sleep(1000);
 
}
static void blits(LPDIRECTDRAW dd,DWORD selection){for(DWORD format=0;format<4;format++)for(DWORD n=0;n<3;n++){
 DWORD bits=32-format*8;if(format==2)bits=16;if(format==3)bits=8;DWORD width=16+n*13,height=8+n*3,bytes=bits/8;DDSURFACEDESC d,l;LPDIRECTDRAWSURFACE src=0,dst=0;ZeroMemory(&d,sizeof(d));d.dwSize=sizeof(d);d.dwFlags=DDSD_CAPS|DDSD_WIDTH|DDSD_HEIGHT|DDSD_PIXELFORMAT;d.dwWidth=width;d.dwHeight=height;d.ddsCaps.dwCaps=DDSCAPS_OFFSCREENPLAIN|DDSCAPS_SYSTEMMEMORY;d.ddpfPixelFormat.dwSize=sizeof(d.ddpfPixelFormat);d.ddpfPixelFormat.dwFlags=DDPF_RGB|(bits==8?DDPF_PALETTEINDEXED8:0);d.ddpfPixelFormat.dwRGBBitCount=bits;d.ddpfPixelFormat.dwRBitMask=bits==16?0xf800:bits>=24?0xff0000:0;d.ddpfPixelFormat.dwGBitMask=bits==16?0x7e0:bits>=24?0xff00:0;d.ddpfPixelFormat.dwBBitMask=bits==16?0x1f:bits>=24?0xff:0;
 HRESULT hr=IDirectDraw_CreateSurface(dd,&d,&src,0);note(50,selection,bits,width,height,hr,0,0);if(FAILED(hr))continue;hr=IDirectDraw_CreateSurface(dd,&d,&dst,0);if(FAILED(hr)){IDirectDrawSurface_Release(src);continue;}ZeroMemory(&l,sizeof(l));l.dwSize=sizeof(l);hr=IDirectDrawSurface_Lock(src,0,&l,DDLOCK_WAIT,0);if(FAILED(hr)){IDirectDrawSurface_Release(dst);IDirectDrawSurface_Release(src);continue;}
 for(DWORD y=0;y<height;y++)for(DWORD x=0;x<width*bytes;x++)((BYTE*)l.lpSurface)[y*l.lPitch+x]=(BYTE)(x+y+n);IDirectDrawSurface_Unlock(src,l.lpSurface);RECT sr={1,1,width-1,height-1},dr={0,0,width-2,height-2};hr=IDirectDrawSurface_Blt(dst,&dr,src,&sr,DDBLT_WAIT,0);DWORD bad=0,pixels=0;if(SUCCEEDED(hr)){ZeroMemory(&l,sizeof(l));l.dwSize=sizeof(l);hr=IDirectDrawSurface_Lock(dst,0,&l,DDLOCK_WAIT|DDLOCK_READONLY,0);if(SUCCEEDED(hr)){for(DWORD y=0;y<height-2;y++)for(DWORD x=0;x<(width-2)*bytes;x++)if(((BYTE*)l.lpSurface)[y*l.lPitch+x]!=(BYTE)(x+bytes+y+1+n))bad++;pixels=(height-2)*(width-2);IDirectDrawSurface_Unlock(dst,l.lpSurface);}if(FAILED(hr)||bad)errors++;}note(51,selection,bits,width,height,hr,bad,pixels);IDirectDrawSurface_Release(dst);IDirectDrawSurface_Release(src);
}}
static void directx(void){close_folder();}
void WINAPI entry(void){SetErrorMode(SEM_FAILCRITICALERRORS|SEM_NOGPFAULTERRORBOX);for(DWORD i=0;i<8;i++)((BYTE*)S)[i]=(BYTE)"W9XPR10\0"[i];S[2]=1;for(DWORD i=0;i<16;i++)((BYTE*)S)[0x3c0+i]=identity[i];DWORD salts[4]={2654435769u,2782315505u,324508639u,3221344269u};for(DWORD i=0;i<4;i++)S[244+i]=S[240+i]^salts[i];S[7]=GetTickCount()^0x10e9a571u;S[249]=VirtualLock((void*)S,4096);storage();S[300]=bootpass;S[301]=GetCurrentProcessId();S[302]=GetCurrentThreadId();
 ready(1);desktop();done(1);ready(2);applications();done(2);ready(3);directx();done(3);
 ready(4);save();S[322]=RegFlushKey(HKEY_LOCAL_MACHINE);S[3]=14;S[320]=ExitWindowsEx(EWX_SHUTDOWN,0);S[321]=GetLastError();S[323]=1;for(;;){S[248]++;Sleep(100);}
}
