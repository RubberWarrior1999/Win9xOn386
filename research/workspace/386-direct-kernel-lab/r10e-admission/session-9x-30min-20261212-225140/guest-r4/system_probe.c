/* Private i386/CRT-free system workload. No Windows binary patch and no games.
 * Commands use the preserved signed mailbox protocol, not current-CR3 guesses.
 */
#include <windows.h>
#include "run_identity.h"
void *memset(void *p,int c,size_t n){volatile BYTE*q=p;while(n--)*q++=(BYTE)c;return p;}
static volatile DWORD S[1024] __attribute__((aligned(4096)));
static DWORD J[8192],used,errors;
static volatile BYTE identity[16]=RUN_ID_BYTES;
static volatile LONG counter;
static DWORD worker_fail[2],worker_return[2][128];
static BYTE data[65536];
static const char *names[5]={"InterlockedIncrement","InterlockedDecrement","InterlockedExchange","InterlockedCompareExchange","InterlockedExchangeAdd"};
typedef LONG(WINAPI *ONE)(volatile LONG*);
typedef LONG(WINAPI *TWO)(volatile LONG*,LONG);
typedef LONG(WINAPI *THREE)(volatile LONG*,LONG,LONG);
static FARPROC api[5];
static void note(DWORD k,DWORD a,DWORD b,DWORD c,DWORD d,DWORD e,DWORD f,DWORD g){
 DWORD at=64+8*used;if(at+8>8192){errors++;return;}
 DWORD v[8]={k,a,b,c,d,e,f,g};for(DWORD i=0;i<8;i++)J[at+i]=v[i];used++;
}
static DWORD fsbase_hint(void){DWORD v;__asm__ volatile("movl %%fs:0x18,%0":"=r"(v));return v;}
static void save(void){
 DWORD n=0;J[0]=0x10e512ab;J[1]=1;J[2]=used;J[3]=errors;
 for(DWORD i=0;i<16;i++)((BYTE*)J)[16+i]=identity[i];
 J[8]=GetCurrentProcessId();J[9]=GetCurrentThreadId();J[10]=GetTickCount();J[11]=fsbase_hint();
 HANDLE f=CreateFileA("C:\\R10SYS.BIN",GENERIC_WRITE,FILE_SHARE_READ,0,CREATE_ALWAYS,0,0);
 if(f==INVALID_HANDLE_VALUE){S[6]=++errors;return;}
 BOOL ok=WriteFile(f,J,sizeof(J),&n,0);if(!ok||n!=sizeof(J))errors++;
 if(!FlushFileBuffers(f))errors++;CloseHandle(f);S[6]=errors;
}
static void ready(DWORD p){S[3]=p;S[4]=0;S[332]=GetTickCount();while(S[4]!=p){S[248]++;Sleep(20);}S[4]=0;note(1,p,GetTickCount(),0,0,0,0,0);}
static void done(DWORD p){note(2,p,GetTickCount(),errors,0,0,0,0);S[5]=p;save();}
static BOOL contains(const char*a,const char*b){for(DWORD i=0;a[i];i++){DWORD j=0;while(b[j]&&a[i+j]==b[j])j++;if(!b[j])return TRUE;}return FALSE;}
static DWORD ac_probe(void){
 DWORD original,observed,tmp;
 __asm__ volatile("pushfl; popl %0; movl %0,%2; xorl $0x40000,%2; pushl %2; popfl; pushfl; popl %1; pushl %0; popfl"
  :"=&r"(original),"=&r"(observed),"=&r"(tmp)::"cc","memory");
 note(11,original,observed,(original^observed)&0x40000,0,0,0,0);return (original^observed)&0x40000;
}
static void basic(void){
 SYSTEM_INFO z;ZeroMemory(&z,sizeof(z));GetSystemInfo(&z);
 note(10,z.dwProcessorType,z.wProcessorLevel,z.wProcessorRevision,z.dwPageSize,z.dwAllocationGranularity,z.dwNumberOfProcessors,0);ac_probe();
 HMODULE k=GetModuleHandleA("KERNEL32.DLL");S[340]=(DWORD)k;
 for(DWORD i=0;i<5;i++){
  api[i]=GetProcAddress(k,names[i]);S[350+i]=(DWORD)api[i];
  const BYTE*b=(const BYTE*)api[i];DWORD x[4]={0};if(b)for(DWORD j=0;j<16;j++)((BYTE*)x)[j]=b[j];else errors++;
  note(12,i,(DWORD)api[i],x[0],x[1],x[2],x[3],0);
  if(b&&b[0]==0x8b&&b[1]==0x4c&&b[2]==0x24&&b[3]==4&&b[4]==0xff&&b[5]==0x25){
   DWORD cell=*(const DWORD*)(b+6);S[360+i]=cell;S[370+i]=*(const DWORD*)cell;note(13,i,cell,S[370+i],0,0,0,0);
  }
 }
 HDC dc=GetDC(0);if(dc){note(14,GetDeviceCaps(dc,HORZRES),GetDeviceCaps(dc,VERTRES),GetDeviceCaps(dc,BITSPIXEL),GetDeviceCaps(dc,PLANES),GetDeviceCaps(dc,TECHNOLOGY),0,0);ReleaseDC(0,dc);}else errors++;
}
static void interlocked_serial(void){
 if(!api[0]||!api[1]||!api[2]||!api[3]||!api[4]){errors++;return;}
 static const DWORD vals[8]={0,1,0xffffffff,0x7fffffff,0x80000000,0x12345678,0xffff0000,0xff};
 for(DWORD i=0;i<8;i++)for(DWORD j=0;j<8;j++){
  DWORD x=vals[i],d=vals[j],ret,after;
  counter=(LONG)x;ret=((ONE)api[0])(&counter);after=(DWORD)counter;if(ret!=x+1||after!=x+1)errors++;
  counter=(LONG)x;ret=((ONE)api[1])(&counter);after=(DWORD)counter;if(ret!=x-1||after!=x-1)errors++;
  counter=(LONG)x;ret=((TWO)api[2])(&counter,(LONG)d);after=(DWORD)counter;if(ret!=x||after!=d)errors++;
  counter=(LONG)x;ret=((THREE)api[3])(&counter,(LONG)d,(LONG)(j&1?x:~x));after=(DWORD)counter;
  if(ret!=x||after!=(j&1?d:x))errors++;
  counter=(LONG)x;ret=((TWO)api[4])(&counter,(LONG)d);after=(DWORD)counter;if(ret!=x||after!=x+d)errors++;
 }
 note(20,320,errors,(DWORD)&counter,0,0,0,0);
}
/* One semaphore per producer. One signal after each completed chunk. */
#define CHUNK 8
#define ROUNDS (128/CHUNK)
static HANDLE progressGate[2];
static DWORD WINAPI worker(LPVOID p){
 DWORD id=(DWORD)p;worker_fail[id]=2;
 for(DWORD round=0;round<ROUNDS;round++){
  for(DWORD i=0;i<CHUNK;i++)worker_return[id][round*CHUNK+i]=((TWO)api[4])(&counter,1);
  if(!ReleaseSemaphore(progressGate[id],1,0)){worker_fail[id]=3;return 3;}
  if(WaitForSingleObject(progressGate[1-id],5000)!=WAIT_OBJECT_0){worker_fail[id]=4;return 4;}
 }
 worker_fail[id]=0;return 0;
}
static void concurrency(void){
 if(!api[4]){errors++;return;}
 counter=0;DWORD tid[2]={0};HANDLE h[2]={0};
 for(DWORD i=0;i<2;i++)progressGate[i]=CreateSemaphoreA(0,0,2,0);
 if(!progressGate[0]||!progressGate[1]){errors++;for(DWORD i=0;i<2;i++)if(progressGate[i])CloseHandle(progressGate[i]);return;}
 for(DWORD i=0;i<2;i++){worker_fail[i]=1;h[i]=CreateThread(0,0,worker,(LPVOID)i,0,&tid[i]);if(!h[i])errors++;}
 BOOL joined=TRUE;
 for(DWORD i=0;i<2;i++)if(h[i]){
  DWORD w=WaitForSingleObject(h[i],30000);note(21,i,w,tid[i],0,0,0,0);
  if(w!=WAIT_OBJECT_0){errors++;joined=FALSE;}CloseHandle(h[i]);
 }
 if(!joined){S[390]=1;return;}
 for(DWORD i=0;i<2;i++)CloseHandle(progressGate[i]);
 BYTE seen[256]={0},owner[256]={0};DWORD duplicates=0,bad=0,nonmono=0,switches=0,longest=0,run=0;
 for(DWORD i=0;i<2;i++)for(DWORD j=0;j<128;j++){
  DWORD v=worker_return[i][j];if(v>=256)bad++;else if(seen[v]++)duplicates++;else owner[v]=(BYTE)i;
  if(j&&v<=worker_return[i][j-1])nonmono++;
 }
 for(DWORD v=0;v<256;v++){
  if(v&&owner[v]!=owner[v-1]){switches++;run=0;}run++;if(run>longest)longest=run;
 }
 if(counter!=256||duplicates||bad||nonmono||worker_fail[0]||worker_fail[1]||longest>2*CHUNK||switches<ROUNDS)errors++;
 note(22,(DWORD)counter,duplicates,bad,worker_fail[0],worker_fail[1],0,0);
 note(23,switches,longest,nonmono,ROUNDS,CHUNK,0,0);
}

static void memory(void){
 BYTE*p=VirtualAlloc(0,65536,MEM_RESERVE|MEM_COMMIT,PAGE_READWRITE);note(30,(DWORD)p,GetLastError(),0,0,0,0,0);if(!p){errors++;return;}
 for(DWORD i=0;i<65536;i++)p[i]=(BYTE)(i^(i>>8)^0x5a);
 DWORD old=0;BOOL ro=VirtualProtect(p,65536,PAGE_READONLY,&old);if(!ro)errors++;
 MEMORY_BASIC_INFORMATION m;ZeroMemory(&m,sizeof(m));DWORD q=VirtualQuery(p+4095,&m,sizeof(m));
 DWORD crc=0;for(DWORD i=0;i<65536;i++)crc=(crc<<5)^(crc>>27)^p[i];
 note(31,ro,old,q,m.Protect,m.State,m.RegionSize,crc);
 BOOL rw=VirtualProtect(p,65536,PAGE_READWRITE,&old);if(!rw)errors++;else for(DWORD i=0;i<16;i++)p[i*4096]^=0xff;
 BOOL freed=VirtualFree(p,0,MEM_RELEASE);if(!freed)errors++;note(32,rw,old,freed,GetLastError(),0,0,0);
}
static void files(void){
 for(DWORD i=0;i<sizeof(data);i++)data[i]=(BYTE)(i^(i>>8)^0xa7);
 CreateDirectoryA("C:\\R10SYS",0);DWORD n=0;BOOL ok=TRUE;
 HANDLE f=CreateFileA("C:\\R10SYS\\DATA.BIN",GENERIC_WRITE,0,0,CREATE_ALWAYS,0,0);
 if(f==INVALID_HANDLE_VALUE){errors++;return;}
 for(DWORD i=0;i<4;i++){if(!WriteFile(f,data,sizeof(data),&n,0)||n!=sizeof(data))ok=FALSE;}
 if(!FlushFileBuffers(f))ok=FALSE;CloseHandle(f);
 if(!CopyFileA("C:\\R10SYS\\DATA.BIN","C:\\R10SYS\\COPY.BIN",FALSE))ok=FALSE;
 f=CreateFileA("C:\\R10SYS\\COPY.BIN",GENERIC_READ,FILE_SHARE_READ,0,OPEN_EXISTING,0,0);DWORD bad=0;
 if(f!=INVALID_HANDLE_VALUE){for(DWORD j=0;j<4;j++){if(!ReadFile(f,data,sizeof(data),&n,0)||n!=sizeof(data)){ok=FALSE;break;}for(DWORD i=0;i<n;i++)if(data[i]!=(BYTE)(i^(i>>8)^0xa7))bad++;}CloseHandle(f);}else ok=FALSE;
 WIN32_FIND_DATAA fd;HANDLE find=FindFirstFileA("C:\\R10SYS\\*.BIN",&fd);DWORD count=0;
 if(find!=INVALID_HANDLE_VALUE){do{count++;note(41,count,fd.nFileSizeLow,fd.dwFileAttributes,0,0,0,0);}while(FindNextFileA(find,&fd));FindClose(find);}else ok=FALSE;
 if(!DeleteFileA("C:\\R10SYS\\DATA.BIN"))ok=FALSE;if(!DeleteFileA("C:\\R10SYS\\COPY.BIN"))ok=FALSE;
 if(!ok||bad||count!=2)errors++;note(40,ok,bad,count,262144,0,0,0);
}
/* Observe only the newly created process. Never close hidden helpers or
   owned dialogs. Never terminate a process or substitute PID for a live handle. */
static DWORD close_pid,matched,ready_tid;
static HWND ready_hwnd;
static BOOL eligible(HWND w,DWORD*tid){
 DWORD p=0;*tid=GetWindowThreadProcessId(w,&p);
 return (*tid&&p==close_pid&&IsWindowVisible(w)&&IsWindowEnabled(w)&&!GetWindow(w,GW_OWNER));
}
static BOOL CALLBACK collect_window(HWND w,LPARAM unused){
 DWORD t=0;
 if(eligible(w,&t)){matched++;ready_hwnd=w;ready_tid=t;}
 return TRUE;
}
static void apps(void){
 const char *names[3]={"C:\\WINDOWS\\NOTEPAD.EXE","C:\\CALC.EXE","C:\\MSPAINT.EXE"};
 for(DWORD i=0;i<3;i++){
  STARTUPINFOA si;PROCESS_INFORMATION pi;ZeroMemory(&si,sizeof(si));ZeroMemory(&pi,sizeof(pi));si.cb=sizeof(si);
  char cmd[80];DWORD j=0;for(;names[i][j];j++)cmd[j]=names[i][j];cmd[j]=0;
  BOOL ok=CreateProcessA(0,cmd,0,0,FALSE,0,0,0,&si,&pi);note(50,i,ok,ok?0:GetLastError(),pi.dwProcessId,pi.dwThreadId,0,0);
  if(!ok){errors++;continue;}
  DWORD started=GetTickCount(),prev_tid=0,stable=0,post_error=0,attempts=0;
  HWND prev=0;BOOL sent=FALSE;close_pid=pi.dwProcessId;matched=0;ready_hwnd=0;ready_tid=0;
  while((DWORD)(GetTickCount()-started)<60000){
   if(WaitForSingleObject(pi.hProcess,500)!=WAIT_TIMEOUT)break;
   matched=ready_tid=0;ready_hwnd=0;attempts++;
   if(!EnumWindows(collect_window,0)||matched!=1){prev=0;stable=0;continue;}
   stable=prev==ready_hwnd&&prev_tid==ready_tid?stable+1:1;prev=ready_hwnd;prev_tid=ready_tid;
   if(stable<4||(DWORD)(GetTickCount()-started)<5000)continue;
   DWORD tid=0;
   if(WaitForSingleObject(pi.hProcess,0)!=WAIT_TIMEOUT||!eligible(prev,&tid)||tid!=prev_tid)break;
   sent=PostMessageA(prev,WM_CLOSE,0,0);if(!sent)post_error=GetLastError();
   break;
  }
  note(52,i,(DWORD)ready_hwnd,ready_tid,attempts,stable,sent,post_error);
  DWORD w=WaitForSingleObject(pi.hProcess,sent?30000:0),code=0;
  BOOL queried=GetExitCodeProcess(pi.hProcess,&code);
  note(51,i,w,code,matched,queried,GetTickCount()-started,0);
  if(!sent||w!=WAIT_OBJECT_0||!queried||code)errors++;
  CloseHandle(pi.hThread);CloseHandle(pi.hProcess);
  if(w!=WAIT_OBJECT_0){S[390]=1;return;}
 }
}

static void graphics(void){
 HDC screen=GetDC(0);HDC dc=screen?CreateCompatibleDC(screen):0;HBITMAP bitmap=dc?CreateCompatibleBitmap(screen,64,64):0;
 if(!screen||!dc||!bitmap){errors++;note(60,(DWORD)screen,(DWORD)dc,(DWORD)bitmap,GetLastError(),0,0,0);if(dc)DeleteDC(dc);if(screen)ReleaseDC(0,screen);return;}
 HGDIOBJ previous=SelectObject(dc,bitmap);DWORD failed=0;
 for(DWORD i=0;i<64;i++){COLORREF c=(i&1)?RGB(255,255,255):RGB(0,0,0);HBRUSH b=CreateSolidBrush(c);RECT r={0,0,64,64};if(!b||!FillRect(dc,&r,b))failed++;if(b)DeleteObject(b);if(GetPixel(dc,16,16)!=c)failed++;}
 SIZE size;BOOL text=GetTextExtentPoint32A(dc,"Windows 9x system",17,&size);if(!text)failed++;
 SelectObject(dc,previous);if(!DeleteObject(bitmap))failed++;if(!DeleteDC(dc))failed++;ReleaseDC(0,screen);
 if(failed)errors++;note(61,64,failed,text,size.cx,size.cy,0,0);
}
static void idle(void){DWORD a=GetTickCount();Sleep(5000);note(70,a,GetTickCount(),0,0,0,0,0);}
static volatile DWORD ro_target;
static LONG WINAPI fault_filter(EXCEPTION_POINTERS*x){
 DWORD r[20]={0x10e5fa17,2};for(DWORD i=0;i<16;i++)((BYTE*)r)[8+i]=identity[i];
 r[6]=GetCurrentProcessId();r[7]=x->ExceptionRecord->ExceptionCode;r[8]=(DWORD)x->ExceptionRecord->ExceptionAddress;
 r[9]=x->ExceptionRecord->NumberParameters;r[10]=x->ExceptionRecord->ExceptionInformation[0];r[11]=x->ExceptionRecord->ExceptionInformation[1];
 r[12]=x->ContextRecord->Eip;r[13]=x->ContextRecord->EFlags;r[14]=x->ContextRecord->Esp;r[15]=x->ContextRecord->SegCs;r[16]=ro_target;r[17]=0x726f6361;
 HANDLE f=CreateFileA("C:\\R10SAV.BIN",GENERIC_WRITE,FILE_SHARE_READ,0,CREATE_ALWAYS,0,0);DWORD n;
 if(f!=INVALID_HANDLE_VALUE){WriteFile(f,r,sizeof(r),&n,0);FlushFileBuffers(f);CloseHandle(f);}
 return EXCEPTION_EXECUTE_HANDLER; /* Expected child AV is recorded, never repaired. */
}
static void ro_child(void){
 SetErrorMode(SEM_FAILCRITICALERRORS|SEM_NOGPFAULTERRORBOX);SetUnhandledExceptionFilter(fault_filter);
 volatile LONG*p=VirtualAlloc(0,4096,MEM_RESERVE|MEM_COMMIT,PAGE_READWRITE);if(!p)ExitProcess(0xdead1001);
 *p=1;DWORD old;if(!VirtualProtect((void*)p,4096,PAGE_READONLY,&old))ExitProcess(0xdead1002);
 THREE cas=(THREE)GetProcAddress(GetModuleHandleA("KERNEL32.DLL"),"InterlockedCompareExchange");
 if(!cas)ExitProcess(0xdead1003);ro_target=(DWORD)p;LONG got=cas(p,2,0);ExitProcess(0xdead2000|(got&0xff));
}
static void ro_test(void){
 DeleteFileA("C:\\R10SAV.BIN");char cmd[]="C:\\R10EUX.EXE /rocas";STARTUPINFOA si;PROCESS_INFORMATION pi;ZeroMemory(&si,sizeof(si));ZeroMemory(&pi,sizeof(pi));si.cb=sizeof(si);
 BOOL ok=CreateProcessA(0,cmd,0,0,FALSE,0,0,0,&si,&pi);DWORD w=0,code=0;
 if(ok){w=WaitForSingleObject(pi.hProcess,120000);GetExitCodeProcess(pi.hProcess,&code);CloseHandle(pi.hThread);CloseHandle(pi.hProcess);}
 DWORD n=0,r[20]={0};HANDLE f=CreateFileA("C:\\R10SAV.BIN",GENERIC_READ,FILE_SHARE_READ,0,OPEN_EXISTING,0,0);
 if(f!=INVALID_HANDLE_VALUE){ReadFile(f,r,sizeof(r),&n,0);CloseHandle(f);}
 BOOL identity_ok=TRUE;for(DWORD i=0;i<16;i++)if(((BYTE*)r)[8+i]!=identity[i])identity_ok=FALSE;
 BOOL expected=ok&&w==WAIT_OBJECT_0&&(code==EXCEPTION_ACCESS_VIOLATION||code==0xffffffff)&&n==sizeof(r)&&r[0]==0x10e5fa17&&r[1]==2&&r[6]==pi.dwProcessId&&r[7]==EXCEPTION_ACCESS_VIOLATION&&r[8]==r[12]&&r[9]==2&&r[10]==1&&r[11]!=0&&r[11]==r[16]&&(r[15]&3)==3&&r[17]==0x726f6361&&identity_ok;
 note(80,ok,w,code,n,expected,pi.dwProcessId,identity_ok);note(81,r[8],r[9],r[10],r[11],r[12],r[13],r[14]);if(!expected)errors++;
}
static void resources(void){MEMORYSTATUS m;ZeroMemory(&m,sizeof(m));m.dwLength=sizeof(m);GlobalMemoryStatus(&m);note(90,m.dwMemoryLoad,m.dwTotalPhys,m.dwAvailPhys,m.dwTotalPageFile,m.dwAvailPageFile,m.dwAvailVirtual,(DWORD)GetProcessHeap());}
static BOOL persisted(void){BYTE b[16];DWORD n=0;HANDLE f=CreateFileA("C:\\R10BOOT.ID",GENERIC_READ,FILE_SHARE_READ,0,OPEN_EXISTING,0,0);if(f==INVALID_HANDLE_VALUE)return FALSE;BOOL ok=ReadFile(f,b,16,&n,0)&&n==16;CloseHandle(f);for(DWORD i=0;i<16;i++)if(b[i]!=identity[i])ok=FALSE;return ok;}
static void marker(void){DWORD n;HANDLE f=CreateFileA("C:\\R10BOOT.ID",GENERIC_WRITE,FILE_SHARE_READ,0,CREATE_ALWAYS,0,0);if(f==INVALID_HANDLE_VALUE){errors++;return;}if(!WriteFile(f,(const void*)identity,16,&n,0)||n!=16||!FlushFileBuffers(f))errors++;CloseHandle(f);}
void WINAPI entry(void){
 if(contains(GetCommandLineA()," /rocas")){ro_child();return;}
 if(contains(GetCommandLineA()," /shutdown")){ExitWindowsEx(EWX_SHUTDOWN,0);for(;;)Sleep(100);}
 SetErrorMode(SEM_FAILCRITICALERRORS);for(DWORD i=0;i<8;i++)((BYTE*)S)[i]=(BYTE)"W9XPR10\0"[i];S[2]=1;
 for(DWORD i=0;i<16;i++)((BYTE*)S)[0x3c0+i]=identity[i];DWORD salts[4]={0x9e3779b9,0xa5d6c3f1,0x13579bdf,0xc001d00d};
 for(DWORD i=0;i<4;i++)S[244+i]=S[240+i]^salts[i];S[7]=GetTickCount()^0x105e9a71u;if(!S[7])S[7]=1;
 S[249]=VirtualLock((void*)S,4096);S[300]=1;S[301]=GetCurrentProcessId();S[302]=GetCurrentThreadId();S[303]=fsbase_hint();
 if(persisted()){
  S[5]=14;ready(15);basic();resources();note(100,1,GetTickCount(),0,0,0,0,0);done(15);
  ready(16);save();S[390]=0;ExitWindowsEx(EWX_SHUTDOWN,0);for(;;){S[248]++;Sleep(100);}
 }
 ready(1);basic();resources();done(1);
 ready(2);interlocked_serial();done(2);
 ready(3);concurrency();done(3);
 ready(4);memory();done(4);
 ready(5);files();done(5);
 ready(6);apps();done(6);
 ready(7);graphics();done(7);
 ready(8);idle();done(8);
 ready(9);ro_test();done(9);
 ready(10);resources();done(10);
 ready(11);marker();done(11);
 ready(12);save();done(12);
 ready(13);resources();done(13);
 ready(14);save();ExitWindowsEx(EWX_REBOOT,0);for(;;){S[248]++;Sleep(100);}
}
