/* Read-only, bounded API dependency observer. Disabled except an explicit trace window. */
#define EA_MAX 8192
#define EA_TARGETS 64
typedef struct {uint32_t addr,argc;int s0,s1,out;uint64_t calls;} ea_target;
typedef struct {uint32_t id,retpc,stack_value,selector_value,pdbr_value,fsbase_value,returned,retval,outvalue,unreadable,args[10],before[64],after[64];char s0[192],s1[192];} ea_record;
static ea_target ea_targets[EA_TARGETS];static ea_record ea_rows[EA_MAX];
static unsigned ea_used,ea_dropped,ea_pending[128],ea_depth;static int ea_on;
static int ea_dword(uint32_t a,uint32_t*out){uint8_t v[4];for(int i=0;i<4;i++)if(!w9g_byte(a+i,v+i))return 0;*out=(uint32_t)v[0]|((uint32_t)v[1]<<8)|((uint32_t)v[2]<<16)|((uint32_t)v[3]<<24);return 1;}
static void ea_string(uint32_t a,char*out,uint32_t*bad){out[0]=0;if(!a)return;if(a<65536){snprintf(out,192,"ORDINAL:%u",a);return;}for(unsigned i=0;i<191;i++){uint8_t b;if(!w9g_byte(a+i,&b)){*bad=1;break;}out[i]=(char)b;if(!b)return;out[i+1]=0;}out[191]=0;}
static void ea_pre(uint32_t off,uint32_t pref){
 if(!ea_on||!(cr0&0x80000000)||!(cpu_state.seg_cs.ar_high&0x40))return;
 uint32_t pc=cs+off;
 for(unsigned n=ea_depth;n;n--){ea_record*r=&ea_rows[ea_pending[n-1]];if(pc==r->retpc&&CS==r->selector_value&&cr3==r->pdbr_value&&cpu_state.seg_fs.base==r->fsbase_value&&ESP==r->stack_value+4+4*ea_targets[r->id].argc){r->returned=1;r->retval=EAX;w9c_fill(r->after,off,pref);if(ea_targets[r->id].out>=0)ea_dword(r->args[ea_targets[r->id].out],&r->outvalue);memmove(ea_pending+n-1,ea_pending+n,(ea_depth-n)*sizeof(unsigned));ea_depth--;}}
 for(unsigned id=0;id<EA_TARGETS;id++)if(ea_targets[id].addr&&pc==ea_targets[id].addr){ea_target*t=&ea_targets[id];t->calls++;if(ea_used==EA_MAX||ea_depth==128){ea_dropped++;return;}unsigned index=ea_used++;ea_record*r=&ea_rows[index];r->id=id;r->selector_value=CS;r->stack_value=ESP;r->pdbr_value=cr3;r->fsbase_value=cpu_state.seg_fs.base;uint32_t stack=cpu_state.seg_ss.base+ESP;if(!ea_dword(stack,&r->retpc))r->unreadable=1;for(unsigned j=0;j<t->argc&&j<10;j++)if(!ea_dword(stack+4+4*j,&r->args[j]))r->unreadable=1;if(t->s0>=0)ea_string(r->args[t->s0],r->s0,&r->unreadable);if(t->s1>=0)ea_string(r->args[t->s1],r->s1,&r->unreadable);w9c_fill(r->before,off,pref);ea_pending[ea_depth++]=index;return;}
}
