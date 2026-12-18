"""Recompile three private objects and relink a private 86Box executable.

Never edits/rebuilds the shared emulator workspace. Host-only entry counters
do not access guest memory or change modeled CPU cycles/registers/flags.
"""
from pathlib import Path
import subprocess,json,hashlib,shlex,re,os,shutil
P=Path(r'C:\Users\user\Downloads/386-direct-kernel-lab');O=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10-reproduction-proofcheck-permanent\\emulator');BASE=P.parent/'86box-eisa-master-local';BUILD=BASE/'build';NINJA=P.parent/'StreetChaves_1.5A/reconstruccion_cpp/herramientas/w64devkit/bin/ninja.exe';BIN=P.parent/'86box-ezra-local/deps/ucrt64/bin'
PROFILE_C=r'''
/* R10 PRIVATE HOST PROFILER. No guest reads/writes or modeled cycle charges. */
int w9p_enabled = 0;
typedef struct { uint32_t off, prefix, mask; int defined; } w9p_target;
typedef struct { int id; uint16_t selector; uint32_t base, cr3; uint64_t retired, aborted; } w9p_bucket;
static w9p_target w9p_targets[16];
static w9p_bucket w9p_buckets[512];
static int w9p_used = 0, w9p_overflow = 0;
void w9p_tick(uint32_t linear, uint16_t selector, uint32_t off, uint32_t prefix, uint32_t address_space, int mode, int ok)
{
    if (!w9p_enabled || mode != 16) return;
    for (int id = 0; id < 16; id++) {
        w9p_target *t = &w9p_targets[id];
        if (!t->defined || off != t->off || (prefix & t->mask) != t->prefix) continue;
        int j;
        for (j = 0; j < w9p_used; j++)
            if (w9p_buckets[j].id == id && w9p_buckets[j].selector == selector && w9p_buckets[j].base == linear-off && w9p_buckets[j].cr3 == address_space) break;
        if (j == w9p_used) {
            if (w9p_used == 512) { w9p_overflow++; return; }
            w9p_buckets[j] = (w9p_bucket){id,selector,linear-off,address_space,0,0}; w9p_used++;
        }
        if (ok) w9p_buckets[j].retired++; else w9p_buckets[j].aborted++;
    }
}
'''
COMMAND_C=r'''
    if (!strcmp(argv[0], "w9p")) {
        if (argc == 6 && !strcmp(argv[1], "watch")) {
            int id = strtoul(argv[2], NULL, 0);
            if (id < 0 || id >= 16) respond_error("invalid profiler id");
            else {
                w9p_targets[id] = (w9p_target){strtoul(argv[3],NULL,0),strtoul(argv[4],NULL,0),strtoul(argv[5],NULL,0),1};
                resp.len=0; sb_printf(&resp,"{\"ok\":true}");
            }
        } else if (argc == 2 && !strcmp(argv[1], "reset")) {
            w9p_enabled=0; w9p_used=0; w9p_overflow=0; memset(w9p_buckets,0,sizeof(w9p_buckets));
            resp.len=0; sb_printf(&resp,"{\"ok\":true}");
        } else if (argc == 2 && (!strcmp(argv[1], "on") || !strcmp(argv[1], "off"))) {
            w9p_enabled=!strcmp(argv[1],"on"); resp.len=0; sb_printf(&resp,"{\"ok\":true}");
        } else if (argc == 2 && !strcmp(argv[1], "stats")) {
            resp.len=0; sb_printf(&resp,"{\"ok\":true,\"profiler\":\"win9x-host-1\",\"enabled\":%s,\"ms\":%llu,\"overflow\":%d,\"buckets\":[",w9p_enabled?"true":"false",(unsigned long long)emu_ms,w9p_overflow);
            for(int j=0;j<w9p_used;j++) {
                w9p_bucket *b=&w9p_buckets[j];
                sb_printf(&resp,"%s{\"id\":%d,\"cs\":%u,\"cs_base\":%u,\"cr3\":%u,\"retired_entries\":%llu,\"aborted_opcode_attempts\":%llu}",j?",":"",b->id,b->selector,b->base,b->cr3,(unsigned long long)b->retired,(unsigned long long)b->aborted);
            }
            sb_printf(&resp,"]}");
        } else respond_error("w9p watch id off prefix mask | reset | on | off | stats");
    } else '''
def sha(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def main():
 O.mkdir(exist_ok=True);src=O/'source';src.mkdir(exist_ok=True);objects={};provenance=[];env=os.environ.copy();env['PATH']=str(BIN)+';'+env['PATH']
 for rel,target in [('src/automation.c','src/CMakeFiles/86Box.dir/automation.c.obj'),('src/cpu/386.c','src/cpu/CMakeFiles/cpu.dir/386.c.obj'),('src/cpu/386_dynarec.c','src/cpu/CMakeFiles/cpu.dir/386_dynarec.c.obj')]:
  origin=BASE/'source'/rel;text=origin.read_text(encoding='utf-8');before=text
  if rel.endswith('/automation.c'):
   marker='static void\nhandle_request(char *line)';assert marker in text;text=text.replace(marker,PROFILE_C+'\n'+marker);marker='    if (!strcmp(argv[0], "status")) {';assert marker in text;text=text.replace(marker,COMMAND_C+marker.lstrip(),1)
  else:
   declaration='\nextern int w9p_enabled;\nextern void w9p_tick(uint32_t,uint16_t,uint32_t,uint32_t,uint32_t,int,int);\n';text=text.replace('extern int codegen_flags_changed;',declaration+'\nextern int codegen_flags_changed;',1)if'extern int codegen_flags_changed;'in text else text.replace('#include "cpu.h"','#include "cpu.h"\n'+declaration,1)
   pattern=r'(?m)^(\s*)fetchdat\s*= fastreadl_fetch\(cs \+ cpu_state.pc\);'
   def initial(m):
    ind=m[1];return ind+'const uint32_t w9p_linear=cs+cpu_state.pc, w9p_off=cpu_state.pc, w9p_as=cr3;\n'+ind+'const uint16_t w9p_cs=CS; const int w9p_mode=use32?32:16;\n'+m[0]+'\n'+ind+'const uint32_t w9p_prefix=fetchdat;'
   text,n=re.subn(pattern,initial,text);assert n>=1
   pattern=r'(?m)^(\s*)(x86_(?:2386_)?opcodes\[\(opcode \| cpu_state.op32\) & 0x3ff\]\(fetchdat\);)'
   text,k=re.subn(pattern,lambda m:m[0]+'\n'+m[1]+'if(w9p_enabled) w9p_tick(w9p_linear,w9p_cs,w9p_off,w9p_prefix,w9p_as,w9p_mode,!cpu_state.abrt && !x86_was_reset);',text);assert n==k,(rel,n,k)
  output=src/Path(rel).name;output.write_text(text,encoding='utf-8');obj=O/(output.stem+'.obj')
  q=subprocess.run([str(NINJA),'-C',str(BUILD),'-t','commands',target],capture_output=True,text=True,check=True);line=q.stdout.splitlines()[-1];args=shlex.split(line,posix=True);idx=args.index('-o');args[idx+1]=str(obj);idx=args.index('-c');args[idx+1]=str(output);idx=args.index('-MF');args[idx+1]=str(O/(output.stem+'.d'));idx=args.index('-MT');args[idx+1]=str(obj)
  # shlex removes backslashes in an unquoted Windows compiler path.
  args[0]=str(BIN/'gcc.exe');print('Compiling private',output.name,flush=True);done=subprocess.run(args,cwd=O,env=env,capture_output=True,text=True);(O/(output.stem+'-compile.log')).write_text(done.stdout+done.stderr,encoding='utf-8');assert done.returncode==0,done.stderr[-2000:];objects[target]=obj;provenance.append({'original':str(origin),'original_sha256':sha(origin),'private':str(output),'private_sha256':sha(output),'object_sha256':sha(obj),'compile_arguments':args})
 lines=(BUILD/'build.ninja').read_text(encoding='utf-8').splitlines();start=next(n for n,line in enumerate(lines)if line.startswith('build src/86Box.exe: '));block=[]
 for line in lines[start+1:]:
  if line and not line.startswith(' '):break
  block.append(line)
 first=lines[start].split(': CXX_EXECUTABLE_LINKER__86Box_Release ',1)[1].split(' | ',1)[0];objpaths=first.split();linkargs=[]
 for name in objpaths:
  path=objects.get(name,BUILD/name);assert Path(path).exists(),path;linkargs.append(str(path))
 libraries=next(line.split(' = ',1)[1]for line in block if line.strip().startswith('LINK_LIBRARIES ='))
 for token in shlex.split(libraries,posix=True):
  if not token.startswith('-')and(Path(token).is_absolute()or token.startswith('src/')):
   token=str(Path(token)if Path(token).is_absolute()else BUILD/token)
  linkargs.append(token)
 app=O/'app';assert not(app/'86Box-win9x-profiler.exe').exists();shutil.copytree(BASE/'app',app,dirs_exist_ok=True);rsp=O/'private-link.rsp';rsp.write_text('\n'.join('"'+x.replace('\\','/')+'"'for x in linkargs),encoding='utf-8');exe=app/'86Box-win9x-profiler.exe';cmd=[str(BIN/'g++.exe'),'-O3','-DNDEBUG','-mwindows','@'+str(rsp),'-o',str(exe),'-Wl,--out-implib,'+str(O/'lib-private.dll.a'),'-Wl,--major-image-version,0,--minor-image-version,0'];print('Linking private profiler',len(objpaths),'objects',flush=True);q=subprocess.run(cmd,cwd=O,env=env,capture_output=True,text=True);(O/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2500:]
 report={'private_executable':str(exe),'sha256':sha(exe),'baseline_executable_sha256':sha(BASE/'app/86Box-EISA-master.exe'),'changed_private_translation_units':provenance,'shared_source_or_build_modified':False,'guest_memory_reads_or_writes_in_hook':False,'modeled_cycles_charged_by_hook':0,'dynamic_recompiler_profiling_supported':False,'normal_interpreter_hooks':['2386','486 interpreter'],'link_command':cmd};(O/'build.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print('Private host profiler built',report['sha256'],flush=True)
if __name__=='__main__':main()
