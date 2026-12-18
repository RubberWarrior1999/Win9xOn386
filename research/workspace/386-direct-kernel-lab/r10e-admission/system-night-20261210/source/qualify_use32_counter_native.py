"""Compile original/modified exact counter into a bounded host unit executable."""
from pathlib import Path
import json,re,subprocess,os,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;root=N/'emulator-use32-counters'
def block(path,prefix):
 s=path.read_text();a=s.index('int w9p_enabled = 0;');z=s.index('\nextern int w9f_enabled;',a);s=s[a:z]
 s=re.sub(r'\bw9p_',prefix,s);return s
old=P/'r10e-admission/integration-round2/emulator-guid-bind/automation.c';new=root/'automation.c'
source='''#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
static unsigned calls_u,calls_e,calls_h;
static void w9u_result(uint32_t a,uint16_t b,uint32_t c,uint32_t d,int e,int f){calls_u++;}
static void w9e_result(uint32_t a,uint16_t b,uint32_t c,uint32_t d,int e,int f){calls_e++;}
static void w9h_result(uint32_t a,uint16_t b,uint32_t c,uint32_t d,int e,int f){calls_h++;}
'''+block(old,'old_')+'\n'+block(new,'new_')+'''
static unsigned tests;
#define CHECK(x) do{tests++;if(!(x)){fprintf(stderr,"failed line%d\\n",__LINE__);return 1;}}while(0)
static void clear_all(void){old_enabled=new_enabled=0;old_used=new_used=old_overflow=new_overflow=0;
 memset(old_targets,0,sizeof old_targets);memset(new_targets,0,sizeof new_targets);
 memset(old_buckets,0,sizeof old_buckets);memset(new_buckets,0,sizeof new_buckets);}
static void tick(uint32_t linear,uint16_t cs,uint32_t off,uint32_t prefix,uint32_t cr3,int mode,int ok){
 old_tick(linear,cs,off,prefix,cr3,mode,ok);new_tick(linear,cs,off,prefix,cr3,mode,ok);}
static void arm(void){old_enabled=new_enabled=1;old_targets[0]=(old_target){0xC0101b20,0x0424548b,0xffffffff,1};
 new_targets[0]=(new_target){0xC0101b20,0x0424548b,0xffffffff,1};}
int main(void){
 clear_all();arm();old_enabled=new_enabled=0;tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x1000,32,1);
 CHECK(old_used==0&&new_used==0);CHECK(calls_u==2&&calls_e==2&&calls_h==2);
 arm();tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x1000,32,1);
 CHECK(old_used==0&&new_used==1&&new_buckets[0].retired==1);
 clear_all();arm();tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x1000,16,1);
 CHECK(old_used==1&&new_used==1&&memcmp(old_buckets,new_buckets,sizeof old_buckets)==0);
 tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x1000,16,0);
 CHECK(new_buckets[0].retired==1&&new_buckets[0].aborted==1);
 CHECK(memcmp(old_buckets,new_buckets,sizeof old_buckets)==0);
 tick(0xc0101b20,0x30,0xc0101b20,0x0424548b,0x1000,16,1);CHECK(new_used==2);
 tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x2000,16,1);CHECK(new_used==3);
 tick(0xc0201b20,0x28,0xc0101b20,0x0424548b,0x1000,16,1);CHECK(new_used==4);
 CHECK(memcmp(old_buckets,new_buckets,sizeof old_buckets)==0);
 tick(0xc0101b20,0x28,0xc0101b21,0x0424548b,0x1000,16,1);CHECK(new_used==4);
 tick(0xc0101b20,0x28,0xc0101b20,0x04245490,0x1000,16,1);CHECK(new_buckets[0].retired==1);
 tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x1000,86,1);CHECK(new_buckets[0].retired==1);
 tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x1000,0,1);CHECK(new_buckets[0].retired==1);
 clear_all();arm();new_targets[15]=(new_target){0xc0101b20,0x8b,0xff,1};
 tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x1000,32,1);CHECK(new_used==2);
 CHECK(new_buckets[0].id==0&&new_buckets[1].id==15);
 new_buckets[0].retired=0xffffffffULL;tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x1000,32,1);
 CHECK(new_buckets[0].retired==0x100000000ULL);
 clear_all();arm();for(unsigned j=0;j<512;j++)tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,j<<12,32,1);
 CHECK(new_used==512&&new_overflow==0);
 tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0x200000,32,1);CHECK(new_used==512&&new_overflow==1);
 tick(0xc0101b20,0x28,0xc0101b20,0x0424548b,0,32,0);CHECK(new_buckets[0].aborted==1&&new_overflow==1);
 printf("{\\"passed\\":%u,\\"new_USE32\\":true,\\"old_USE32_rejection_reproduced\\":true}\\n",tests);return 0;}
'''
dest=root/'counter-unit.c';assert not dest.exists();dest.write_text(source,encoding='utf-8')
manifest=json.loads((root/'compile-manifest.json').read_text());cc=manifest['compile_arguments'][0]
env=os.environ.copy();env['PATH']=str(Path(cc).parent)+';'+env.get('PATH','');exe=root/'counter-unit.exe'
q=subprocess.run([cc,'-O2',str(dest),'-o',str(exe)],capture_output=True,text=True,env=env)
(root/'counter-unit-compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr
run=subprocess.run([str(exe)],capture_output=True,text=True,env=env);assert run.returncode==0,run.stdout+run.stderr
result=json.loads(run.stdout);result.update(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 source_SHA256=hashlib.sha256(dest.read_bytes()).hexdigest(),exe_SHA256=hashlib.sha256(exe.read_bytes()).hexdigest(),
 original_counter_SHA256=hashlib.sha256(block(old,'old_').encode()).hexdigest(),modified_counter_SHA256=hashlib.sha256(block(new,'new_').encode()).hexdigest(),
 guest_VM_started=False,full_emulator_control_still_required=True)
(N/'observer-USE32-native-unit-qualification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(run.stdout.strip())
