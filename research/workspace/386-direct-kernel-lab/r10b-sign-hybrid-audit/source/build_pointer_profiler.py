"""Add an instruction-history snapshot without changing the guest CPU objects."""
from lab import *
import subprocess,shutil,os
old=O/'emulator-memory';root=O/'emulator-memory-pointer';root.mkdir(exist_ok=True)
s=(old/'automation.c').read_text(encoding='utf-8')
needle='static void w9m_pre(uint32_t off,uint32_t pref){'
extra='''
static uint32_t w9p_ring[4096][24],w9p_saved[2][2048][24];
static unsigned w9p_pos,w9p_saved_count[2];static int w9p_saved_event[2]={-1,-1};
static void w9p_savehistory(int which,int id){unsigned count=w9p_pos<2048?w9p_pos:2048;w9p_saved_count[which]=count;w9p_saved_event[which]=id;for(unsigned j=0;j<count;j++)memcpy(w9p_saved[which][j],w9p_ring[(w9p_pos-count+j)&4095],96);}
'''
assert needle in s;s=s.replace(needle,extra+needle,1)
needle='uint32_t linear=cs+off;for(int j=0;j<4;j++)w9m_previous[20+j]=(cr0&0x80000000)?w9m_read_with_cr3(cr3,linear+j*4):w9c_phys(linear+j*4);'
assert needle in s;s=s.replace(needle,needle+'\n memcpy(w9p_ring[w9p_pos++&4095],w9m_previous,96);',1)
needle='if(EAX==w9m_expected && w9m_trace_event[0]<0)w9m_trace_event[0]=id;'
assert needle in s;s=s.replace(needle,'if(EAX==w9m_expected && w9m_trace_event[0]<0){w9m_trace_event[0]=id;w9p_savehistory(0,id);}',1)
needle='if((error&7)==4 && EAX==w9m_expected && (ESI&65535)==0 && cr2==cpu_state.seg_ds.base){'
assert needle in s;s=s.replace(needle,needle+'w9p_savehistory(1,id);',1)
needle='    if(!strcmp(argv[0],"w9ram"))'
cmd=r'''
    if(!strcmp(argv[0],"w9history")){
      unsigned which=argc>1?strtoul(argv[1],NULL,0):9,start=argc>2?strtoul(argv[2],NULL,0):0,n=argc>3?strtoul(argv[3],NULL,0):0;
      if(argc!=4||which>1)respond_error("w9history which start count");else{if(n>256)n=256;resp.len=0;sb_printf(&resp,"{\"ok\":true,\"event\":%d,\"retained\":%u,\"records\":[",w9p_saved_event[which],w9p_saved_count[which]);for(unsigned k=start;k<w9p_saved_count[which]&&k<start+n;k++){if(k!=start)sb_printf(&resp,",");w9m_array(w9p_saved[which][k],24);}sb_printf(&resp,"]}");}
    }else '''
assert needle in s;s=s.replace(needle,cmd+needle.lstrip(),1)
source=root/'automation.c';source.write_text(s,encoding='utf-8')
meta=json.loads((O/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(source)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH'];q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2500:]
rsp=(old/'link.rsp').read_text(encoding='utf-8').replace(str(old/'automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp,encoding='utf-8');app=root/'app';shutil.copytree(old/'app',app,dirs_exist_ok=True);exe=app/'86Box-win9x-profiler.exe';q=subprocess.run([str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'],cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2500:]
save('emulator-memory-pointer/build.json',{'sha256':sha(exe),'source_sha256':sha(source),'same_native_CPU_objects':True,'guest_instruction_or_page_table_changes':False,'history_before_copy_fault':2048,'record_fields':'CS,CSbase,PC,prefix,CSarhigh,CR0,CR3,DSbase,ESbase,SSbase,FSbase,GSbase,EAX,ECX,EDX,EBX,ESP,EBP,ESI,EDI,4 code DWORDs'})
print('Built pointer-origin observer',sha(exe),flush=True)
