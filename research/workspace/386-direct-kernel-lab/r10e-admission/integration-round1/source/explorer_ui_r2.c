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
 HWND start=tray?FindWindowExA(tray,0,"Button",0):0;SetForegroundWindow(tray);DWORD method=1;BOOL posted=PostMessageA(start,BM_CLICK,0,0);Sleep(1000);HWND menu=visible_menu();
 if(!menu){method=2;key(VK_CONTROL,FALSE);Sleep(100);key(VK_ESCAPE,FALSE);Sleep(100);key(VK_ESCAPE,TRUE);Sleep(100);key(VK_CONTROL,TRUE);Sleep(1000);menu=visible_menu();}
 note(13,method,posted,(DWORD)menu,menu?IsWindowVisible(menu):0,0,0,0);if(!menu)errors++;
 char cls[64];ZeroMemory(cls,sizeof(cls));GetClassNameA(GetForegroundWindow(),cls,sizeof(cls));note(12,(DWORD)start,(DWORD)menu,(DWORD)GetForegroundWindow(),IsWindowVisible(menu),0,0,0);for(DWORD i=0;i<64;i++)((BYTE*)&J[16])[i]=(BYTE)cls[i];
 /* Start-menu screenshot is captured at the signed phase1 boundary. */
}
static void applications(void){key(VK_ESCAPE,FALSE);Sleep(100);key(VK_ESCAPE,TRUE);Sleep(300);
 HANDLE f=CreateFileA("C:\\R10UX.TXT",GENERIC_WRITE,FILE_SHARE_READ,0,CREATE_ALWAYS,0,0);DWORD n=0;if(f!=INVALID_HANDLE_VALUE){for(DWORD i=0;i<100;i++){const char*t="R10e Explorer persistence, scroll and repaint test.\r\n";WriteFile(f,t,lstrlenA(t),&n,0);}FlushFileBuffers(f);CloseHandle(f);}else errors++;
 DWORD np=WinExec("notepad.exe C:\\R10UX.TXT",SW_SHOWNORMAL);HWND noteW=wait_window("Notepad",0),edit=noteW?FindWindowExA(noteW,0,"Edit",0):0;note(20,np,(DWORD)noteW,(DWORD)edit,edit?(DWORD)SendMessageA(edit,0xe,0,0):0,0,0,0);if(np<=31||!noteW||!edit)errors++;
 for(DWORD i=0;i<12;i++){MoveWindow(noteW,20+i,30+i,400,220,TRUE);SendMessageA(edit,0xb6,0,3);RedrawWindow(noteW,0,0,RDW_INVALIDATE|RDW_UPDATENOW|RDW_ALLCHILDREN);}
 DWORD mine=WinExec("winmine.exe",SW_SHOWNORMAL);HWND mw=wait_window(0,"Minesweeper");note(21,mine,(DWORD)mw,0,0,0,0,0);if(mine<=31||!mw)errors++;
 for(DWORD i=0;i<6;i++){SendMessageA(mw,WM_LBUTTONDOWN,MK_LBUTTON,MAKELPARAM(16+16*i,72));SendMessageA(mw,WM_LBUTTONUP,0,MAKELPARAM(16+16*i,72));}
 BOOL dir=CreateDirectoryA("C:\\R10EFOLD",0);if(!dir&&GetLastError()!=ERROR_ALREADY_EXISTS)errors++;const char*names[3]={"C:\\R10EFOLD\\ONE.TXT","C:\\R10EFOLD\\TWO.TXT","C:\\R10EFOLD\\THREE.TXT"};for(DWORD j=0;j<3;j++){DWORD wrote=0;HANDLE file=CreateFileA(names[j],GENERIC_WRITE,FILE_SHARE_READ,0,CREATE_ALWAYS,0,0);if(file==INVALID_HANDLE_VALUE){errors++;continue;}const char*t="Private R10e folder fixture.\r\n";BOOL ok=WriteFile(file,t,lstrlenA(t),&wrote,0)&&FlushFileBuffers(file);CloseHandle(file);if(!ok)errors++;}DWORD ex=WinExec("explorer.exe C:\\R10EFOLD",SW_SHOWNORMAL);HWND ew=0;for(DWORD i=0;i<240&&!ew;i++){ew=FindWindowA("CabinetWClass",0);if(!ew)ew=FindWindowA("ExploreWClass",0);if(!ew)Sleep(250);}DWORD items=0,timedout=0;for(DWORD n=0;n<480&&!items;n++){child_list=0;if(ew)EnumChildWindows(ew,child_enum,0);DWORD_PTR value=0;if(child_list){if(!SendMessageTimeoutA(child_list,0x1004,0,0,SMTO_ABORTIFHUNG,200,&value))timedout++;else items=(DWORD)value;}if(!items)Sleep(250);}note(22,ex,(DWORD)ew,(DWORD)child_list,items,timedout,ew?IsWindowVisible(ew):0,0);if(ex<=31||!ew||!items)errors++;last_folder=ew;if(ew)RedrawWindow(ew,0,0,RDW_INVALIDATE|RDW_UPDATENOW|RDW_ALLCHILDREN);Sleep(1000);
 DWORD moves=0;for(DWORD i=0;i<24;i++){POINT p;int x=8+(i*23)%620,y=8+(i*17)%460;BOOL ok=SetCursorPos(x,y)&&GetCursorPos(&p)&&p.x==x&&p.y==y;if(ok)moves++;}note(23,moves,24,0,0,0,0,0);if(moves!=24)errors++;
 /* Keep the populated folder visible for the phase2 screenshot. */if(mw)SendMessageA(mw,WM_CLOSE,0,0);if(noteW)SendMessageA(noteW,WM_CLOSE,0,0);
}
static void blits(LPDIRECTDRAW dd,DWORD selection){for(DWORD format=0;format<4;format++)for(DWORD n=0;n<3;n++){
 DWORD bits=32-format*8;if(format==2)bits=16;if(format==3)bits=8;DWORD width=16+n*13,height=8+n*3,bytes=bits/8;DDSURFACEDESC d,l;LPDIRECTDRAWSURFACE src=0,dst=0;ZeroMemory(&d,sizeof(d));d.dwSize=sizeof(d);d.dwFlags=DDSD_CAPS|DDSD_WIDTH|DDSD_HEIGHT|DDSD_PIXELFORMAT;d.dwWidth=width;d.dwHeight=height;d.ddsCaps.dwCaps=DDSCAPS_OFFSCREENPLAIN|DDSCAPS_SYSTEMMEMORY;d.ddpfPixelFormat.dwSize=sizeof(d.ddpfPixelFormat);d.ddpfPixelFormat.dwFlags=DDPF_RGB|(bits==8?DDPF_PALETTEINDEXED8:0);d.ddpfPixelFormat.dwRGBBitCount=bits;d.ddpfPixelFormat.dwRBitMask=bits==16?0xf800:bits>=24?0xff0000:0;d.ddpfPixelFormat.dwGBitMask=bits==16?0x7e0:bits>=24?0xff00:0;d.ddpfPixelFormat.dwBBitMask=bits==16?0x1f:bits>=24?0xff:0;
 HRESULT hr=IDirectDraw_CreateSurface(dd,&d,&src,0);note(50,selection,bits,width,height,hr,0,0);if(FAILED(hr))continue;hr=IDirectDraw_CreateSurface(dd,&d,&dst,0);if(FAILED(hr)){IDirectDrawSurface_Release(src);continue;}ZeroMemory(&l,sizeof(l));l.dwSize=sizeof(l);hr=IDirectDrawSurface_Lock(src,0,&l,DDLOCK_WAIT,0);if(FAILED(hr)){IDirectDrawSurface_Release(dst);IDirectDrawSurface_Release(src);continue;}
 for(DWORD y=0;y<height;y++)for(DWORD x=0;x<width*bytes;x++)((BYTE*)l.lpSurface)[y*l.lPitch+x]=(BYTE)(x+y+n);IDirectDrawSurface_Unlock(src,l.lpSurface);RECT sr={1,1,width-1,height-1},dr={0,0,width-2,height-2};hr=IDirectDrawSurface_Blt(dst,&dr,src,&sr,DDBLT_WAIT,0);DWORD bad=0,pixels=0;if(SUCCEEDED(hr)){ZeroMemory(&l,sizeof(l));l.dwSize=sizeof(l);hr=IDirectDrawSurface_Lock(dst,0,&l,DDLOCK_WAIT|DDLOCK_READONLY,0);if(SUCCEEDED(hr)){for(DWORD y=0;y<height-2;y++)for(DWORD x=0;x<(width-2)*bytes;x++)if(((BYTE*)l.lpSurface)[y*l.lPitch+x]!=(BYTE)(x+bytes+y+1+n))bad++;pixels=(height-2)*(width-2);IDirectDrawSurface_Unlock(dst,l.lpSurface);}if(FAILED(hr)||bad)errors++;}note(51,selection,bits,width,height,hr,bad,pixels);IDirectDrawSurface_Release(dst);IDirectDrawSurface_Release(src);
}}
static void directx(void){close_folder();HWND w=CreateWindowExA(0,"STATIC","R10e native DirectDraw",WS_OVERLAPPEDWINDOW|WS_VISIBLE,120,120,200,140,0,0,GetModuleHandleA(0),0);HMODULE dll=LoadLibraryA("DDRAW.DLL");typedef HRESULT(WINAPI*CREATE)(GUID*,LPDIRECTDRAW*,IUnknown*);CREATE create=dll?(CREATE)GetProcAddress(dll,"DirectDrawCreate"):0;note(30,(DWORD)dll,(DWORD)create,GetLastError(),0,0,0,0);
 DEVMODEA mode;DWORD modes=0;for(DWORD i=0;i<128;i++){ZeroMemory(&mode,sizeof(mode));mode.dmSize=sizeof(mode);if(!EnumDisplaySettingsA(0,i,&mode))break;modes++;note(31,i,mode.dmBitsPerPel,mode.dmPelsWidth,mode.dmPelsHeight,mode.dmDisplayFrequency,0,0);}note(32,modes,0,0,0,0,0,0);
 for(DWORD i=0;i<1;i++){LPDIRECTDRAW dd=0;HRESULT hr=create?create((GUID*)(UINT_PTR)i,&dd,0):E_FAIL;note(33,i,hr,(DWORD)dd,0,0,0,0);if(FAILED(hr)||!dd)continue;void*out=0;hr=IDirectDraw_QueryInterface(dd,&iid4,&out);note(34,i,hr,(DWORD)out,0,0,0,0);if(out)IUnknown_Release((IUnknown*)out);hr=IDirectDraw_SetCooperativeLevel(dd,w,DDSCL_NORMAL);note(35,i,hr,0,0,0,0,0);/* R1 already covers system-memory blits; R2 tests actual presentation. */
 DDCAPS caps;ZeroMemory(&caps,sizeof(caps));caps.dwSize=sizeof(caps);hr=IDirectDraw_GetCaps(dd,&caps,0);note(36,i,hr,caps.dwCaps,caps.dwVidMemTotal,caps.dwVidMemFree,0,0);
 if(i==0){PALETTEENTRY entries[256],back[256];for(DWORD k=0;k<256;k++){entries[k].peRed=(BYTE)k;entries[k].peGreen=(BYTE)(255-k);entries[k].peBlue=(BYTE)(k^85);entries[k].peFlags=0;}LPDIRECTDRAWPALETTE pal=0;hr=IDirectDraw_CreatePalette(dd,DDPCAPS_8BIT|DDPCAPS_ALLOW256|DDPCAPS_INITIALIZE,entries,&pal,0);DWORD bad=0;if(SUCCEEDED(hr)){hr=IDirectDrawPalette_GetEntries(pal,0,0,256,back);if(SUCCEEDED(hr))for(DWORD k=0;k<256;k++)if(back[k].peRed!=entries[k].peRed||back[k].peGreen!=entries[k].peGreen||back[k].peBlue!=entries[k].peBlue)bad++;IDirectDrawPalette_Release(pal);}note(37,hr,bad,256,0,0,0,0);
 DDSURFACEDESC d;ZeroMemory(&d,sizeof(d));d.dwSize=sizeof(d);d.dwFlags=DDSD_CAPS;d.ddsCaps.dwCaps=DDSCAPS_PRIMARYSURFACE;LPDIRECTDRAWSURFACE primary=0;hr=IDirectDraw_CreateSurface(dd,&d,&primary,0);note(38,hr,(DWORD)primary,0,0,0,0,0);if(SUCCEEDED(hr)){LPDIRECTDRAWCLIPPER clip=0;HRESULT ch=IDirectDraw_CreateClipper(dd,0,&clip,0);if(SUCCEEDED(ch)){IDirectDrawClipper_SetHWnd(clip,0,w);IDirectDrawSurface_SetClipper(primary,clip);}POINT p={12,12};ClientToScreen(w,&p);RECT r={p.x,p.y,p.x+32,p.y+24};DDBLTFX fx;ZeroMemory(&fx,sizeof(fx));fx.dwSize=sizeof(fx);fx.dwFillColor=15;HDC screen=GetDC(0);SetForegroundWindow(w);BringWindowToTop(w);UpdateWindow(w);Sleep(300);DWORD before=GetPixel(screen,p.x+8,p.y+8);fx.dwFillColor=0;HRESULT blackhr=IDirectDrawSurface_Blt(primary,&r,0,0,DDBLT_COLORFILL|DDBLT_WAIT,&fx);GdiFlush();DWORD black=GetPixel(screen,p.x+8,p.y+8);fx.dwFillColor=15;hr=IDirectDrawSurface_Blt(primary,&r,0,0,DDBLT_COLORFILL|DDBLT_WAIT,&fx);GdiFlush();DWORD after=GetPixel(screen,p.x+8,p.y+8);note(40,blackhr,black,hr,after,black!=after,0,0);if(FAILED(blackhr)||FAILED(hr)||black==after)errors++;ReleaseDC(0,screen);note(39,hr,before,after,32*24,ch,p.x,p.y);if(clip)IDirectDrawClipper_Release(clip);IDirectDrawSurface_Release(primary);}}
 IDirectDraw_Release(dd);}if(dll)FreeLibrary(dll);if(w)DestroyWindow(w);RedrawWindow(GetDesktopWindow(),0,0,RDW_INVALIDATE|RDW_UPDATENOW|RDW_ALLCHILDREN);

}
void WINAPI entry(void){SetErrorMode(SEM_FAILCRITICALERRORS|SEM_NOGPFAULTERRORBOX);for(DWORD i=0;i<8;i++)((BYTE*)S)[i]=(BYTE)"W9XPR10\0"[i];S[2]=1;for(DWORD i=0;i<16;i++)((BYTE*)S)[0x3c0+i]=identity[i];DWORD salts[4]={2654435769u,2782315505u,324508639u,3221344269u};for(DWORD i=0;i<4;i++)S[244+i]=S[240+i]^salts[i];S[7]=GetTickCount()^0x10e9a571u;S[249]=VirtualLock((void*)S,4096);storage();S[300]=bootpass;S[301]=GetCurrentProcessId();S[302]=GetCurrentThreadId();
 ready(1);desktop();done(1);ready(2);applications();done(2);ready(3);directx();done(3);
 ready(4);save();S[322]=RegFlushKey(HKEY_LOCAL_MACHINE);S[3]=14;S[320]=ExitWindowsEx(bootpass==1?EWX_REBOOT:EWX_SHUTDOWN,0);S[321]=GetLastError();S[323]=1;for(;;){S[248]++;Sleep(100);}
}
