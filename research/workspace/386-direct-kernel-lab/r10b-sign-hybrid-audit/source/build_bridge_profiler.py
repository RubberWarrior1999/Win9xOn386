from lab import *
import subprocess,shutil,os
old=O/'emulator-context-boot';root=O/'emulator-bridge';root.mkdir(exist_ok=True);s=(old/'automation.c').read_text(encoding='utf-8')
needle='static void w9c_pre(uint32_t off,uint32_t pref){';assert needle in s
s=s.replace(needle,'static uint32_t w9b_before[16][64],w9b_after[16][64];static unsigned w9b_count;static int w9b_pending=-1;\n'+needle+'\n if(w9b_pending>=0){w9c_fill(w9b_after[w9b_pending],off,pref);w9b_pending=-1;}\n if(off==0xe5 && (pref&65535)==0xcb66 && (cr0&0x80000000) && (cpu_state.seg_cs.ar_high&0x40) && w9b_count<16){w9b_pending=w9b_count++;w9c_fill(w9b_before[w9b_pending],off,pref);}',1)
cmd=r'''
    if(!strcmp(argv[0],"w9b")){
      resp.len=0;sb_printf(&resp,"{\"ok\":true,\"bridge_count\":%u,\"before\":[",w9b_count);
      for(unsigned k=0;k<w9b_count;k++){sb_printf(&resp,"%s[",k?",":"");for(int j=0;j<64;j++)sb_printf(&resp,"%s%u",j?",":"",w9b_before[k][j]);sb_printf(&resp,"]");}sb_printf(&resp,"],\"after\":[");
      for(unsigned k=0;k<w9b_count;k++){sb_printf(&resp,"%s[",k?",":"");for(int j=0;j<64;j++)sb_printf(&resp,"%s%u",j?",":"",w9b_after[k][j]);sb_printf(&resp,"]");}sb_printf(&resp,"],\"last_PF_pre_trace\":[");
      for(int k=0;k<8;k++){w9f_insn*i=&w9f_lastpf.before[k];sb_printf(&resp,"%s{\"cs\":%u,\"base\":%u,\"off\":%u,\"prefix\":%u,\"mode\":%d,\"GPR\":[%u,%u,%u,%u,%u,%u,%u,%u]}",k?",":"",i->selector,i->base,i->off,i->prefix,i->mode,i->r[0],i->r[1],i->r[2],i->r[3],i->r[4],i->r[5],i->r[6],i->r[7]);}sb_printf(&resp,"]}");
    }else '''
needle='    if(!strcmp(argv[0],"w9c"))';assert needle in s;s=s.replace(needle,cmd+needle.lstrip(),1)
source=root/'automation.c';source.write_text(s,encoding='utf-8');meta=json.loads((O/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(source)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH'];q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2000:]
rsp=(old/'link.rsp').read_text(encoding='utf-8').replace(str(old/'automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp,encoding='utf-8');app=root/'app';shutil.copytree(old/'app',app,dirs_exist_ok=True);exe=app/'86Box-win9x-profiler.exe';q=subprocess.run([str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'],cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2000:];save('emulator-bridge/build.json',{'sha256':sha(exe),'source_sha256':sha(source),'scope':'Host-only observation of the 16/32 bridge return and last pre-PF instruction ring; same native CPU/exception objects and unchanged guest code.'});print('Built bridge observer',flush=True)
