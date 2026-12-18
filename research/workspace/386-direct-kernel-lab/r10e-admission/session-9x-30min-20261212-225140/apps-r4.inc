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
