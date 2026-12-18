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
