/* Bounded, passive DIBENG cursor-window observer. No guest memory writes. */
#define WA_MAX 1024
typedef struct {uint64_t start,end;uint32_t step,path,exit,csbase,csval,pdbr,ssval,sp,ret,complete;uint32_t before[64],after[64];} wa_record;
static wa_record wa_rows[WA_MAX],wa_functions[WA_MAX];
static unsigned wa_used,wa_fused,wa_drop,wa_faults,wa_faultused,wa_bound,wa_variant,wa_on;
static int wa_pending=-1,wa_function=-1;
static uint32_t wa_base,wa_selector,wa_mail,wa_lastpc,wa_lastcs,wa_lastpref,wa_lastcr3;
static uint32_t wa_fault_rows[32][68];
static uint64_t wa_hits[0x10b0];
static unsigned wa_identity_fail,wa_fetch_guard_fail,wa_context_change,wa_outside_entry;
static uint32_t wa_incoming[64][4];static unsigned wa_incoming_used,wa_incoming_drop;
static const uint8_t wa_old[27]={0xeb,0x07,0xf7,0xd8,0x6b,0xc0,0x06,0x03,0xf0,0x80,0xc2,0x22,0x8b,0x87,0x6e,0x00,0x3e,0x8b,0x8e,0x68,0x00,0x2b,0xc1,0xb5,0x30,0x7c,0x11};
static const uint8_t wa_new[27]={0xeb,0x05,0x6b,0xc0,0xfa,0x03,0xf0,0x80,0xc2,0x22,0x8b,0x87,0x6e,0x00,0x3e,0x8b,0x8e,0x68,0x00,0x2b,0xc1,0xb5,0x30,0x0f,0x8c,0x11,0x00};
static unsigned wa_identify(void){uint8_t b[27];for(unsigned j=0;j<27;j++)if(!w9g_byte(cs+0x9c1+j,b+j))return 0;return !memcmp(b,wa_old,27)?1:!memcmp(b,wa_new,27)?2:0;}
static uint32_t wa_step(void){return wa_mail?w9c_phys(wa_mail+0x3a0):0;}
static void wa_begin(wa_record*r,uint32_t off,uint32_t pref){memset(r,0,sizeof(*r));r->start=tsc;r->step=wa_step();r->csbase=cs;r->csval=CS;r->pdbr=cr3;r->ssval=SS;r->sp=ESP;w9c_fill(r->before,off,pref);}
static void wa_end(wa_record*r,uint32_t off,uint32_t pref){r->end=tsc;r->exit=off;r->complete=1;w9c_fill(r->after,off,pref);}
static void wa_pre(uint32_t off,uint32_t pref){
 if(!wa_on)return;
 if(!wa_bound && off==0x9a7 && !(cpu_state.seg_cs.ar_high&0x40)){
  unsigned v=wa_identify();if(v){wa_bound=1;wa_variant=v;wa_base=cs;wa_selector=CS;}
 }
 if(wa_function>=0){wa_record*r=wa_functions+wa_function;
  if(cs==r->csbase&&CS==r->csval&&cr3==r->pdbr&&SS==r->ssval&&ESP==r->sp+2&&off==r->ret){wa_end(r,off,pref);wa_function=-1;}}
 if(wa_bound&&cs==wa_base&&CS==wa_selector){
  if(off<0x10b0)wa_hits[off]++;
  if(off>=0x9c1&&off<0x9dc){
   int valid=(wa_lastcs==CS&&wa_lastcr3==cr3&&((wa_lastpc>=0x9a7&&wa_lastpc<0x9dc)));
   if(!valid){wa_outside_entry++;if(wa_incoming_used<64){uint32_t*r=wa_incoming[wa_incoming_used++];r[0]=wa_lastcs;r[1]=wa_lastpc;r[2]=CS;r[3]=off;}else wa_incoming_drop++;}
  }
  if(off==0x9a7){
   if(wa_identify()!=wa_variant)wa_identity_fail++;
   if((cs&4095)>4096-0x9dc || cpu_state.seg_cs.limit<0x9ed)wa_fetch_guard_fail++;
   if(wa_function>=0)wa_context_change++;
   else if(wa_fused<WA_MAX){wa_function=wa_fused++;wa_record*r=wa_functions+wa_function;wa_begin(r,off,pref);r->ret=r->before[59]&65535;}else wa_drop++;
  }
  if(off==0x9b4){
   if(wa_pending>=0)wa_context_change++;
   else if(wa_used<WA_MAX){wa_pending=wa_used++;wa_begin(wa_rows+wa_pending,off,pref);}else wa_drop++;
  }
  if(wa_pending>=0){wa_record*r=wa_rows+wa_pending;
   if(cr3!=r->pdbr||SS!=r->ssval)wa_context_change++;
   if(off==0x9c3)r->path=1;
   if(off==0x9c1)r->path=2;
   if(off==0x9dc||off==0x9ed){wa_end(r,off,pref);wa_pending=-1;}
  }
 }
 wa_lastpc=off;wa_lastcs=CS;wa_lastpref=pref;wa_lastcr3=cr3;
}
static void wa_fault(int vector,uint32_t error,uint32_t cr2_value){
 if(!wa_on||!wa_bound||wa_lastcs!=wa_selector||wa_lastpc<0x9a7||wa_lastpc>=0x9ed)return;
 wa_faults++;
 if(wa_faultused<32){uint32_t*r=wa_fault_rows[wa_faultused++];w9c_fill(r,wa_lastpc,wa_lastpref);r[64]=vector;r[65]=error;r[66]=cr2_value;r[67]=wa_step();}else wa_drop++;
}
static void wa_json_record(wa_record*r){sb_printf(&resp,"{\"start\":%llu,\"end\":%llu,\"cycles\":%llu,\"step\":%u,\"path\":%u,\"exit\":%u,\"complete\":%u,\"before\":",(unsigned long long)r->start,(unsigned long long)r->end,(unsigned long long)(r->complete?r->end-r->start:0),r->step,r->path,r->exit,r->complete);w9m_array(r->before,64);sb_printf(&resp,",\"after\":");w9m_array(r->after,64);sb_printf(&resp,"}");}
