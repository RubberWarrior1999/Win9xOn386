"""Private ordered pre-instruction and exception evidence; shared build is read-only."""
from lab import *
trace=r'''
int w9f_enabled=0;
typedef struct { uint32_t base,off,prefix,cr3,r[8]; uint16_t selector; int mode; } w9f_insn;
typedef struct { int vector; uint32_t error,cr2; uint64_t count; w9f_insn before[8]; } w9f_fault;
static w9f_insn w9f_ring[8]; static unsigned w9f_pos;
static w9f_fault w9f_faults[128]; static unsigned w9f_used,w9f_dropped;
void w9f_pre(uint32_t base,uint16_t sel,uint32_t off,uint32_t prefix,uint32_t as,int mode,
 uint32_t a,uint32_t c,uint32_t d,uint32_t b,uint32_t sp,uint32_t bp,uint32_t si,uint32_t di)
{
 if(!w9f_enabled)return;
 w9f_ring[w9f_pos++&7]=(w9f_insn){base,off,prefix,as,{a,c,d,b,sp,bp,si,di},sel,mode};
}
void w9f_event(int vector,uint32_t error,uint32_t cr2_value)
{
 if(!w9f_enabled)return;
 w9f_insn *last=&w9f_ring[(w9f_pos-1)&7]; unsigned j;
 if(vector!=6 && vector!=13 && vector!=8 && !(vector==14 && last->off==0x14f9))return;
 for(j=0;j<w9f_used;j++)if(w9f_faults[j].vector==vector && w9f_faults[j].before[7].base==last->base && w9f_faults[j].before[7].off==last->off && w9f_faults[j].before[7].prefix==last->prefix)break;
 if(j<w9f_used){w9f_faults[j].count++;return;}
 if(w9f_used==128){w9f_dropped++;return;}
 w9f_fault *f=&w9f_faults[w9f_used++];f->vector=vector;f->error=error;f->cr2=cr2_value;f->count=1;
 for(j=0;j<8;j++)f->before[j]=w9f_ring[(w9f_pos+j)&7];
}
'''
command=r'''
    if (!strcmp(argv[0],"w9f")) {
      resp.len=0;
      if(argc==2 && !strcmp(argv[1],"on")){w9f_enabled=1;sb_printf(&resp,"{\"ok\":true}");}
      else if(argc==2 && !strcmp(argv[1],"stats")){
        sb_printf(&resp,"{\"ok\":true,\"dropped\":%u,\"faults\":[",w9f_dropped);
        for(unsigned j=0;j<w9f_used;j++){
          w9f_fault *f=&w9f_faults[j];sb_printf(&resp,"%s{\"vector\":%d,\"error\":%u,\"cr2\":%u,\"count\":%llu,\"before\":[",j?",":"",f->vector,f->error,f->cr2,(unsigned long long)f->count);
          for(unsigned k=0;k<8;k++){
            w9f_insn *i=&f->before[k];sb_printf(&resp,"%s{\"cs\":%u,\"base\":%u,\"off\":%u,\"prefix\":%u,\"cr3\":%u,\"mode\":%d,\"GPR\":[%u,%u,%u,%u,%u,%u,%u,%u]}",k?",":"",i->selector,i->base,i->off,i->prefix,i->cr3,i->mode,i->r[0],i->r[1],i->r[2],i->r[3],i->r[4],i->r[5],i->r[6],i->r[7]);
          }sb_printf(&resp,"]}");
        }sb_printf(&resp,"]}");
      }else respond_error("w9f on | stats");
    } else '''

def mutate(rel,text):
    declaration='\nextern int w9f_enabled;\nextern void w9f_pre(uint32_t,uint16_t,uint32_t,uint32_t,uint32_t,int,uint32_t,uint32_t,uint32_t,uint32_t,uint32_t,uint32_t,uint32_t,uint32_t);\nextern void w9f_event(int,uint32_t,uint32_t);\n'
    if Path(rel).name in ['386.c','386_dynarec.c']:
        text=declaration.join(text.split('extern int w9p_enabled;',1)) if False else text.replace('extern int w9p_enabled;',declaration+'extern int w9p_enabled;',1)
        needle='const uint32_t w9p_prefix=fetchdat;'
        assert needle in text
        text=text.replace(needle,needle+'\n if(w9f_enabled)w9f_pre(cs,CS,w9p_off,fetchdat,cr3,w9p_mode,EAX,ECX,EDX,EBX,ESP,EBP,ESI,EDI);')
    if rel.endswith('386_common.c'):
        text=text.replace('x86_int(int num)\n{','x86_int(int num)\n{\n    if(w9f_enabled && !x86_int_external)w9f_event(num,0,cr2);',1)
        text=text.replace('int x86_int_external = 0;',declaration+'\nint x86_int_external = 0;',1)
    if rel.endswith('/x86seg.c'):
        needle='    cpu_state.pc             = cpu_state.oldpc;'
        assert needle in text
        text=text.replace(needle,'    if(w9f_enabled)w9f_event(x86_abrt,abrt_error,cr2);\n'+needle,1)
        # Place declarations after all included CPU type declarations.
        marker='void\n#ifdef OPS_286_386\nx86_doabrt_2386'
        assert marker in text
        text=text.replace(marker,declaration+'\n'+marker,1)
    return text

s=(BASE/'source/build_host_profiler.py').read_text(encoding='utf-8')
s=s.replace("O=P/'r10-performance-integration/emulator'","O=P/'r10b-sign-hybrid-audit/emulator-trace'")
s=s.replace("  else:\n   declaration=", "  elif Path(rel).name in ['386.c','386_dynarec.c']:\n   declaration=",1)
old="('src/cpu/386_dynarec.c','src/cpu/CMakeFiles/cpu.dir/386_dynarec.c.obj')]:"
new=old[:-2]+",('src/cpu/386_common.c','src/cpu/CMakeFiles/cpu.dir/386_common.c.obj'),('src/cpu/x86seg.c','src/cpu/CMakeFiles/cpu.dir/x86seg.c.obj'),('src/cpu/x86seg_2386.c','src/cpu/CMakeFiles/cpu.dir/x86seg_2386.c.obj')]:"
assert old in s;s=s.replace(old,new,1)
s=s.replace('  output=src/Path(rel).name;', '  text=mutate(rel,text)\n  output=src/Path(rel).name;',1)
s=s.replace("output.write_text(text,encoding='utf-8');obj=", "same_private=output.exists() and output.read_text(encoding='utf-8')==text;output.write_text(text,encoding='utf-8');obj=",1)
s=s.replace('done=subprocess.run(args,cwd=O,env=env,capture_output=True,text=True);', "done=subprocess.CompletedProcess(args,0,'','') if same_private and obj.exists() else subprocess.run(args,cwd=O,env=env,capture_output=True,text=True);",1)
ns=dict(__name__='private_build',__file__=__file__,mutate=mutate)
exec(compile(s,'R10b-private-fault-profiler','exec'),ns)
ns['PROFILE_C']+=trace
ns['COMMAND_C']=command+ns['COMMAND_C']
ns['main']()
