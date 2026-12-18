#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
static unsigned calls_u,calls_e,calls_h;
static void w9u_result(uint32_t a,uint16_t b,uint32_t c,uint32_t d,int e,int f){calls_u++;}
static void w9e_result(uint32_t a,uint16_t b,uint32_t c,uint32_t d,int e,int f){calls_e++;}
static void w9h_result(uint32_t a,uint16_t b,uint32_t c,uint32_t d,int e,int f){calls_h++;}
int old_enabled = 0;
typedef struct { uint32_t off, prefix, mask; int defined; } old_target;
typedef struct { int id; uint16_t selector; uint32_t base, cr3; uint64_t retired, aborted; } old_bucket;
static old_target old_targets[16];
static old_bucket old_buckets[512];
static int old_used = 0, old_overflow = 0;
static void w9u_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);
static void w9e_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);
static void w9h_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);
void old_tick(uint32_t linear, uint16_t selector, uint32_t off, uint32_t prefix, uint32_t address_space, int mode, int ok)
{
    w9u_result(linear,selector,off,prefix,mode,ok);
    w9e_result(linear,selector,off,prefix,mode,ok);
    w9h_result(linear,selector,off,prefix,mode,ok);
    if (!old_enabled || mode != 16) return;
    for (int id = 0; id < 16; id++) {
        old_target *t = &old_targets[id];
        if (!t->defined || off != t->off || (prefix & t->mask) != t->prefix) continue;
        int j;
        for (j = 0; j < old_used; j++)
            if (old_buckets[j].id == id && old_buckets[j].selector == selector && old_buckets[j].base == linear-off && old_buckets[j].cr3 == address_space) break;
        if (j == old_used) {
            if (old_used == 512) { old_overflow++; return; }
            old_buckets[j] = (old_bucket){id,selector,linear-off,address_space,0,0}; old_used++;
        }
        if (ok) old_buckets[j].retired++; else old_buckets[j].aborted++;
    }
}


int new_enabled = 0;
typedef struct { uint32_t off, prefix, mask; int defined; } new_target;
typedef struct { int id; uint16_t selector; uint32_t base, cr3; uint64_t retired, aborted; } new_bucket;
static new_target new_targets[16];
static new_bucket new_buckets[512];
static int new_used = 0, new_overflow = 0;
static void w9u_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);
static void w9e_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);
static void w9h_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);
void new_tick(uint32_t linear, uint16_t selector, uint32_t off, uint32_t prefix, uint32_t address_space, int mode, int ok)
{
    w9u_result(linear,selector,off,prefix,mode,ok);
    w9e_result(linear,selector,off,prefix,mode,ok);
    w9h_result(linear,selector,off,prefix,mode,ok);
    if (!new_enabled || (mode != 16 && mode != 32)) return;
    for (int id = 0; id < 16; id++) {
        new_target *t = &new_targets[id];
        if (!t->defined || off != t->off || (prefix & t->mask) != t->prefix) continue;
        int j;
        for (j = 0; j < new_used; j++)
            if (new_buckets[j].id == id && new_buckets[j].selector == selector && new_buckets[j].base == linear-off && new_buckets[j].cr3 == address_space) break;
        if (j == new_used) {
            if (new_used == 512) { new_overflow++; return; }
            new_buckets[j] = (new_bucket){id,selector,linear-off,address_space,0,0}; new_used++;
        }
        if (ok) new_buckets[j].retired++; else new_buckets[j].aborted++;
    }
}


static unsigned tests;
#define CHECK(x) do{tests++;if(!(x)){fprintf(stderr,"failed line%d\n",__LINE__);return 1;}}while(0)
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
 printf("{\"passed\":%u,\"new_USE32\":true,\"old_USE32_rejection_reproduced\":true}\n",tests);return 0;}
