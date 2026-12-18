#define COBJMACROS
#define DIRECTDRAW_VERSION 0x0700
#define DIRECTSOUND_VERSION 0x0700
#include <windows.h>
#include <ddraw.h>
#include <dsound.h>
#include <mmsystem.h>
#include <setupapi.h>
#include "run_identity.h"
void*memset(void*p,int c,size_t n){volatile BYTE*q=p;while(n--)*q++=(BYTE)c;return p;}
static volatile DWORD S[1024] __attribute__((aligned(4096)));
static DWORD J[16384],used,errors;static volatile BYTE identity[16]=RUN_ID_BYTES;
static HWND folder,list;static PROCESS_INFORMATION game;static BYTE pixels[256];
static char game_base[]="D:\\R10ESC\\",game_dir[]="D:\\R10ESC",game_exe[]="D:\\R10ESC\\CHAVES.EXE";
static HMODULE drawlib,soundlib;static DWORD api[6];
static void note(DWORD k,DWORD a,DWORD b,DWORD c,DWORD d,DWORD e,DWORD f,DWORD g){DWORD at=64+8*used;if(at+8>=16384){errors++;return;}J[at]=k;J[at+1]=a;J[at+2]=b;J[at+3]=c;J[at+4]=d;J[at+5]=e;J[at+6]=f;J[at+7]=g;used++;}
static void text(DWORD k,HWND w,const char*t){DWORD words[6]={0};for(DWORD i=0;i<23&&t[i];i++)((char*)words)[i]=t[i];note(k,(DWORD)w,words[0],words[1],words[2],words[3],words[4],words[5]);}
static void save(void){DWORD n;J[0]=0x10e2da7a;J[1]=used;J[2]=errors;for(DWORD i=0;i<16;i++)((BYTE*)J)[16+i]=identity[i];HANDLE f=CreateFileA("C:\\R10A51.BIN",GENERIC_WRITE,FILE_SHARE_READ,0,CREATE_ALWAYS,0,0);if(f!=INVALID_HANDLE_VALUE){WriteFile(f,J,sizeof(J),&n,0);FlushFileBuffers(f);CloseHandle(f);}}
static void ready(DWORD p){S[3]=p;S[4]=0;while(S[4]!=p){S[248]++;Sleep(20);}S[4]=0;}
static void done(DWORD p){S[6]=errors;S[5]=p;save();}
static BOOL equal(const char*a,const char*b){while(*a&&*a==*b){a++;b++;}return!*a&&!*b;}
static BOOL contains(const char*a,const char*b){for(DWORD i=0;a[i];i++){DWORD j=0;while(b[j]&&a[i+j]==b[j])j++;if(!b[j])return TRUE;}return FALSE;}
static BOOL CALLBACK find_folder(HWND w,LPARAM u){char c[64],t[128];GetClassNameA(w,c,64);GetWindowTextA(w,t,128);if((equal(c,"CabinetWClass")||equal(c,"ExploreWClass"))&&contains(t,"R10EU4")&&IsWindowVisible(w)){folder=w;return FALSE;}return TRUE;}
static BOOL CALLBACK inspect_child(HWND w,LPARAM stage){char c[64];RECT r;GetClassNameA(w,c,64);GetWindowRect(w,&r);note(80,(DWORD)stage,(DWORD)w,(DWORD)GetParent(w),GetWindowLongA(w,GWL_STYLE),IsWindowVisible(w),GetDlgCtrlID(w),0);text(81,w,c);note(82,(DWORD)stage,(DWORD)w,r.left,r.top,r.right,r.bottom,0);if(equal(c,"SysListView32"))list=w;return TRUE;}
static void paint_state(DWORD stage){list=0;EnumChildWindows(folder,inspect_child,stage);RECT r={0};if(list)GetClientRect(list,&r);DWORD_PTR count=0;BOOL responded=list&&SendMessageTimeoutA(list,0x1004,0,0,SMTO_ABORTIFHUNG,2000,&count);note(83,stage,(DWORD)folder,(DWORD)list,responded,count,r.right,r.bottom);HDC dc=GetDC(list?list:folder);DWORD white=0,bad=0;for(DWORD y=0;y<8;y++)for(DWORD x=0;x<8;x++){COLORREF v=GetPixel(dc,20+x*30,20+y*20);if(v==RGB(255,255,255))white++;if(v==CLR_INVALID)bad++;}ReleaseDC(list?list:folder,dc);note(84,stage,white,bad,64,GetTickCount(),0,0);}
static void open_folder(void){DWORD ex=WinExec("explorer.exe /n,C:\\R10EU4",SW_SHOWNORMAL);for(DWORD n=0;n<720&&!folder;n++){EnumWindows(find_folder,0);if(!folder)Sleep(250);}note(20,ex,(DWORD)folder,0,0,0,0,0);if(!folder){errors++;return;}GetWindowTextA(folder,(char*)&J[32],128);Sleep(5000);paint_state(1);}
static void delayed_paint(void){Sleep(30000);if(folder)paint_state(2);}
static void explicit_repaint(void){BOOL ok=folder&&RedrawWindow(folder,0,0,RDW_INVALIDATE|RDW_ERASE|RDW_UPDATENOW|RDW_ALLCHILDREN);note(85,ok,GetLastError(),0,0,0,0,0);Sleep(10000);if(folder)paint_state(3);}
static DWORD extracted,extract_error;
static UINT CALLBACK cab_callback(PVOID ctx,UINT msg,UINT_PTR a,UINT_PTR b){
 if(msg==SPFILENOTIFY_FILEINCABINET){FILE_IN_CABINET_INFO_A*i=(FILE_IN_CABINET_INFO_A*)a;const char*n=i->NameInCabinet;if(contains(n,":")||contains(n,"..")||n[0]=='\\'||n[0]=='/')return FILEOP_ABORT;char path[MAX_PATH];const char*base=game_base;DWORD j=0;while(base[j]){path[j]=base[j];j++;}for(DWORD k=0;n[k]&&j<MAX_PATH-1;k++)path[j++]=n[k];path[j]=0;for(DWORD k=3;path[k];k++)if(path[k]=='\\'){char ch=path[k];path[k]=0;CreateDirectoryA(path,0);path[k]=ch;}lstrcpynA(i->FullTargetName,path,MAX_PATH);return FILEOP_DOIT;}
 if(msg==SPFILENOTIFY_FILEEXTRACTED){FILEPATHS_A*f=(FILEPATHS_A*)a;if(f->Win32Error)extract_error=f->Win32Error;else extracted++;return 0;}return 0;
}
static void native_system_snapshot(DWORD tag){
 HDC dc=GetDC(0);DWORD bits=0,planes=0,hres=0,vres=0;
 if(dc){bits=GetDeviceCaps(dc,BITSPIXEL);planes=GetDeviceCaps(dc,PLANES);hres=GetDeviceCaps(dc,HORZRES);vres=GetDeviceCaps(dc,VERTRES);ReleaseDC(0,dc);}
 else{note(155,tag,GetLastError(),0,0,0,0,0);errors++;}
 note(150,tag,bits,planes,hres,vres,GetSystemMetrics(SM_CXSCREEN),GetSystemMetrics(SM_CYSCREEN));
 HWND fg=GetForegroundWindow();DWORD pid=0;GetWindowThreadProcessId(fg,&pid);note(151,tag,(DWORD)fg,pid,game.dwProcessId,0,0,0);
 MEMORYSTATUS mem;ZeroMemory(&mem,sizeof(mem));mem.dwLength=sizeof(mem);GlobalMemoryStatus(&mem);
 note(152,tag,mem.dwMemoryLoad,mem.dwTotalPhys,mem.dwAvailPhys,mem.dwTotalPageFile,mem.dwAvailPageFile,mem.dwAvailVirtual);
 for(DWORD i=0;i<2;i++){char root[]="C:\\";if(i)root[0]=game_dir[0];DWORD spc=0,bps=0,free=0,total=0;BOOL ok=GetDiskFreeSpaceA(root,&spc,&bps,&free,&total);note(153,tag,root[0],ok,spc*bps,free,total,ok?0:GetLastError());}
 save();
}
_Static_assert(sizeof(MEMORYSTATUS)==32,"Legacy i386 MEMORYSTATUS ABI");
static void preflight(void){S[331]=129;note(129,0,0,0,0,0,0,0);save();
 drawlib=LoadLibraryA("DDRAW.DLL");soundlib=LoadLibraryA("DSOUND.DLL");api[0]=(DWORD)GetProcAddress(GetModuleHandleA("USER32.DLL"),"MessageBoxA");api[1]=drawlib?(DWORD)GetProcAddress(drawlib,"DirectDrawCreate"):0;api[2]=soundlib?(DWORD)GetProcAddress(soundlib,"DirectSoundCreate"):0;api[3]=(DWORD)GetProcAddress(GetModuleHandleA("USER32.DLL"),"MessageBoxW");
 typedef HRESULT(WINAPI*DDF)(GUID*,LPDIRECTDRAW*,IUnknown*);LPDIRECTDRAW dd=0;HRESULT hr=api[1]?((DDF)api[1])(0,&dd,0):E_FAIL;note(30,hr,(DWORD)dd,0,0,0,0,0);if(dd){const GUID id={0x9c59509a,0x39bd,0x11d1,{0x8c,0x4a,0,0xc0,0x4f,0xd9,0x30,0xc5}};void*out=0;api[4]=(DWORD)dd->lpVtbl->QueryInterface;hr=IDirectDraw_QueryInterface(dd,&id,&out);note(31,hr,(DWORD)out,api[4],0,0,0,0);if(out)IUnknown_Release((IUnknown*)out);IDirectDraw_Release(dd);}
 note(132,0,0,0,0,0,0,0);save(); /* DirectSoundCreate explicitly not attempted in this preflight. */
 HMODULE mm=LoadLibraryA("WINMM.DLL");typedef UINT(WINAPI*NDEV)(void);NDEV ndev=mm?(NDEV)GetProcAddress(mm,"waveOutGetNumDevs"):0;note(33,ndev?ndev():0xffffffff,(DWORD)mm,(DWORD)ndev,0,0,0,0);if(mm)FreeLibrary(mm);
 for(DWORD i=0;i<6;i++)S[400+i]=api[i];
}
static BOOL CALLBACK game_windows(HWND w,LPARAM closing){DWORD pid=0;GetWindowThreadProcessId(w,&pid);char t[256],c[64];GetWindowTextA(w,t,256);GetClassNameA(w,c,64);if(pid==game.dwProcessId||equal(c,"#32770")){note(91,(DWORD)w,pid,IsWindowVisible(w),GetWindowLongA(w,GWL_STYLE),0,0,0);text(92,w,t);text(93,w,c);if(pid==game.dwProcessId&&closing)PostMessageA(w,WM_CLOSE,0,0);}return TRUE;}

static BOOL data_found;
static void identify_data(void){DWORD drives=GetLogicalDrives();for(DWORD d=2;d<26;d++)if(drives&(1u<<d)){char root[]="A:\\",name[]="A:\\R10EDATA.ID";root[0]=name[0]=(char)('A'+d);UINT type=GetDriveTypeA(root);note(100,d,type,0,0,0,0,0);BYTE tag[16];DWORD n=0;HANDLE file=CreateFileA(name,GENERIC_READ,FILE_SHARE_READ,0,OPEN_EXISTING,0,0);if(file==INVALID_HANDLE_VALUE)continue;BOOL ok=ReadFile(file,tag,16,&n,0)&&n==16;CloseHandle(file);for(DWORD j=0;j<16;j++)if(tag[j]!=identity[j])ok=FALSE;if(ok){game_base[0]=game_dir[0]=game_exe[0]=root[0];data_found=TRUE;note(101,d,drives,0,0,0,0,0);}}if(!data_found)note(102,drives,GetLastError(),0,0,0,0,0);}


static void query_audio(void) {
 S[331]=110;note(130,110,0,0,0,0,0,0);save();
 HMODULE mm=LoadLibraryA("WINMM.DLL");
 typedef UINT(WINAPI*NDEV)(void);
 typedef MMRESULT(WINAPI*CAPS)(UINT_PTR,LPWAVEOUTCAPSA,UINT);
 typedef MMRESULT(WINAPI*OPEN)(LPHWAVEOUT,UINT,LPCWAVEFORMATEX,DWORD_PTR,DWORD_PTR,DWORD);
 NDEV nd=mm?(NDEV)GetProcAddress(mm,"waveOutGetNumDevs"):0;
 CAPS getcaps=mm?(CAPS)GetProcAddress(mm,"waveOutGetDevCapsA"):0;
 OPEN query=mm?(OPEN)GetProcAddress(mm,"waveOutOpen"):0;
 UINT n=nd?nd():0;note(110,n,(DWORD)nd,0,0,0,0,0);save();
 if(n&&getcaps){
  S[331]=111;note(130,111,0,0,0,0,0,0);save();
  WAVEOUTCAPSA caps;ZeroMemory(&caps,sizeof(caps));
  MMRESULT result=getcaps(0,&caps,sizeof(caps));
  note(111,result,caps.wMid,caps.wPid,caps.vDriverVersion,caps.dwFormats,caps.wChannels,caps.dwSupport);
  text(112,0,caps.szPname);save();
 }
 if(n&&query){
  S[331]=113;note(130,113,0,0,0,0,0,0);save();
  WAVEFORMATEX fmt;ZeroMemory(&fmt,sizeof(fmt));fmt.wFormatTag=WAVE_FORMAT_PCM;
  fmt.nChannels=1;fmt.nSamplesPerSec=22050;fmt.wBitsPerSample=16;fmt.nBlockAlign=2;fmt.nAvgBytesPerSec=44100;
  MMRESULT result=query(0,WAVE_MAPPER,&fmt,0,0,WAVE_FORMAT_QUERY);
  note(113,result,0,0,0,0,0,0);save();
 }else{note(133,113,n,(DWORD)query,0,0,0,0);save();}
 if(mm)FreeLibrary(mm);S[331]=134;note(134,0,0,0,0,0,0,0);save();
}
static void launch_game(void){if(!data_found){errors++;note(40,0,ERROR_PATH_NOT_FOUND,0,0,0,0,0);return;}if(folder)PostMessageA(folder,WM_CLOSE,0,0);DWORD attributes=GetFileAttributesA(game_exe);note(140,attributes,attributes==INVALID_FILE_ATTRIBUTES?GetLastError():0,0,0,0,0,0);if(attributes==INVALID_FILE_ATTRIBUTES){errors++;return;}BOOL ok;
 STARTUPINFOA si;ZeroMemory(&si,sizeof(si));si.cb=sizeof(si);si.dwFlags=STARTF_USESHOWWINDOW;si.wShowWindow=SW_SHOW;ok=CreateProcessA(0,game_exe,0,0,FALSE,0,0,game_dir,&si,&game);note(90,ok,GetLastError(),game.dwProcessId,game.dwThreadId,(DWORD)game.hProcess,0,0);if(!ok){errors++;return;}for(DWORD i=0;i<6;i++){Sleep(5000);DWORD code=0;GetExitCodeProcess(game.hProcess,&code);note(94,i,code,GetTickCount(),0,0,0,0);EnumWindows(game_windows,0);S[330]=i+1;save();if(code!=STILL_ACTIVE)break;}
}
void WINAPI entry(void){SetErrorMode(SEM_FAILCRITICALERRORS);for(DWORD i=0;i<8;i++)((BYTE*)S)[i]=(BYTE)"W9XPR10\0"[i];S[2]=1;for(DWORD i=0;i<16;i++)((BYTE*)S)[0x3c0+i]=identity[i];DWORD salts[4]={2654435769u,2782315505u,324508639u,3221344269u};for(DWORD i=0;i<4;i++)S[244+i]=S[240+i]^salts[i];S[7]=GetTickCount()^0x10e2a571u;S[249]=VirtualLock((void*)S,4096);S[300]=1;S[301]=GetCurrentProcessId();S[302]=GetCurrentThreadId();
 ready(1);identify_data();done(1);ready(2);Sleep(10000);done(2);ready(3);preflight();query_audio();native_system_snapshot(135);done(3);
 S[5]=6;ready(7);launch_game();done(7);ready(8);native_system_snapshot(136);if(game.dwProcessId)EnumWindows(game_windows,1);Sleep(10000);if(game.hProcess){DWORD code;GetExitCodeProcess(game.hProcess,&code);note(95,code,0,0,0,0,0,0);CloseHandle(game.hThread);CloseHandle(game.hProcess);}save();RegFlushKey(HKEY_LOCAL_MACHINE);S[3]=14;ExitWindowsEx(EWX_SHUTDOWN,0);for(;;){S[248]++;Sleep(100);}
}
