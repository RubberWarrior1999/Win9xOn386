
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <assert.h>
static uint8_t memory[65536];static uint32_t unreadable=0xffffffff;
static uint32_t cr0=0x80000000,cr3=0x1000,cs=0x1000,CS=0x14f,ESP=0x2000,EAX;
static uint64_t emu_ms=100;
static struct {struct {uint32_t ar_high,base;} seg_cs,seg_fs,seg_ss;} cpu_state;
static int w9g_byte(uint32_t address,uint8_t*out){if(address>=sizeof(memory)||address==unreadable)return 0;*out=memory[address];return 1;}
static void w9c_fill(uint32_t*out,uint32_t pc,uint32_t pref){memset(out,0,64*sizeof(*out));out[5]=pc;out[6]=pref;}
static void put(uint32_t at,uint32_t value){memcpy(memory+at,&value,4);}
#define EA_MAX 8192
#define EA_TARGETS 64
typedef struct {uint32_t addr,argc;int s0,s1,out;uint64_t calls;} ea_target;
typedef struct {uint32_t id,retpc,stack_value,selector_value,pdbr_value,fsbase_value,returned,retval,outvalue,unreadable,args[10],before[64],after[64],iid[4],iid_valid;uint64_t entry_event,return_event,entry_ms,return_ms;char s0[192],s1[192];} ea_record;
static ea_target ea_targets[EA_TARGETS];static ea_record ea_rows[EA_MAX];
static unsigned ea_used,ea_dropped,ea_pending[128],ea_depth;static int ea_on;
static uint64_t ea_observation_serial;
static int ea_dword(uint32_t a,uint32_t*out){uint8_t v[4];for(int i=0;i<4;i++)if(!w9g_byte(a+i,v+i))return 0;*out=(uint32_t)v[0]|((uint32_t)v[1]<<8)|((uint32_t)v[2]<<16)|((uint32_t)v[3]<<24);return 1;}
static void ea_string(uint32_t a,char*out,uint32_t*bad){out[0]=0;if(!a)return;if(a<65536){snprintf(out,192,"ORDINAL:%u",a);return;}for(unsigned i=0;i<191;i++){uint8_t b;if(!w9g_byte(a+i,&b)){*bad=1;break;}out[i]=(char)b;if(!b)return;out[i+1]=0;}out[191]=0;}
static void ea_pre(uint32_t off,uint32_t pref){
 if(!ea_on||!(cr0&0x80000000)||!(cpu_state.seg_cs.ar_high&0x40))return;
 uint32_t pc=cs+off;uint64_t event=++ea_observation_serial;
 for(unsigned n=ea_depth;n;n--){ea_record*r=&ea_rows[ea_pending[n-1]];if(pc==r->retpc&&CS==r->selector_value&&cr3==r->pdbr_value&&cpu_state.seg_fs.base==r->fsbase_value&&ESP==r->stack_value+4+4*ea_targets[r->id].argc){r->returned=1;r->return_event=event;r->return_ms=emu_ms;r->retval=EAX;w9c_fill(r->after,off,pref);if(ea_targets[r->id].out>=0)ea_dword(r->args[ea_targets[r->id].out],&r->outvalue);memmove(ea_pending+n-1,ea_pending+n,(ea_depth-n)*sizeof(unsigned));ea_depth--;}}
 for(unsigned id=0;id<EA_TARGETS;id++)if(ea_targets[id].addr&&pc==ea_targets[id].addr){ea_target*t=&ea_targets[id];t->calls++;if(ea_used==EA_MAX||ea_depth==128){ea_dropped++;return;}unsigned index=ea_used++;ea_record*r=&ea_rows[index];r->id=id;r->entry_event=event;r->entry_ms=emu_ms;r->selector_value=CS;r->stack_value=ESP;r->pdbr_value=cr3;r->fsbase_value=cpu_state.seg_fs.base;uint32_t stack=cpu_state.seg_ss.base+ESP;if(!ea_dword(stack,&r->retpc))r->unreadable=1;for(unsigned j=0;j<t->argc&&j<10;j++)if(!ea_dword(stack+4+4*j,&r->args[j]))r->unreadable=1;if(id==4&&t->argc>=2){for(unsigned q=0;q<4;q++)if(ea_dword(r->args[1]+4*q,&r->iid[q]))r->iid_valid|=1u<<q;}if(t->s0>=0)ea_string(r->args[t->s0],r->s0,&r->unreadable);if(t->s1>=0)ea_string(r->args[t->s1],r->s1,&r->unreadable);w9c_fill(r->before,off,pref);ea_pending[ea_depth++]=index;return;}
}


int main(void){
 cpu_state.seg_cs.ar_high=0x40;cpu_state.seg_fs.base=0x81000000;
 ea_targets[4]=(ea_target){.addr=0x4000,.argc=3,.s0=-1,.s1=-1,.out=2};ea_on=1;
 put(ESP,0x5000);put(ESP+4,0x6000);put(ESP+8,0x3ff9);put(ESP+12,0x7000);put(0x7000,0x12345678);
 const uint8_t iid[16]={0x9a,0x50,0x59,0x9c,0xbd,0x39,0xd1,0x11,0x8c,0x4a,0,0xc0,0x4f,0xd9,0x30,0xc5};
 memcpy(memory+0x3ff9,iid,16);
 ea_pre(0x3000,0x55);assert(ea_used==1&&ea_rows[0].iid_valid==15&&memcmp(ea_rows[0].iid,iid,16)==0);
 uint64_t first=ea_rows[0].entry_event;ea_pre(0x3000,0x55);
 assert(ea_used==2&&ea_rows[1].entry_event>first&&ea_depth==2);
 ESP+=16;EAX=0;emu_ms=200;ea_pre(0x4000,0x90);
 assert(ea_depth==0&&ea_rows[0].returned&&ea_rows[1].returned);
 assert(ea_rows[0].return_event==ea_rows[1].return_event&&ea_rows[0].return_event>ea_rows[1].entry_event);
 assert(ea_rows[0].entry_ms==100&&ea_rows[0].return_ms==200&&ea_rows[0].outvalue==0x12345678);
 ESP-=16;unreadable=0x4005;ea_pre(0x3000,0x55);
 assert(ea_rows[2].iid_valid==7); /* Fourth DWORD crosses the unreadable address. */
 assert(ea_rows[0].iid_valid==15&&ea_rows[1].iid_valid==15);
 puts("IID page-crossing, endian order, return ordering, duplicate retry and partial-read regressions passed.");return 0;
}
