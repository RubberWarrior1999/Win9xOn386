"""Compile the exact observer capture functions with bounded fake RAM, not a Windows test."""
from pathlib import Path
import sys, subprocess
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E/'source'))
from common import *
from resources import require
require('bounded-IID-observer-regressions', 2_000_000)
out = E/'integration-round2/IID-observer-tests'
assert not out.exists();out.mkdir()
source = (E/'integration-round2/emulator-guid-bind/automation.c').read_text(encoding='utf-8')
fragment = source[source.index('#define EA_MAX'):source.index('static void w9c_pre(')]
prefix = r'''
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
'''
suffix = r'''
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
'''
test = out/'capture.c';test.write_text(prefix+fragment+suffix,encoding='utf-8')
bin = P.parent/'86box-ezra-local/deps/ucrt64/bin'
env = dict(os.environ,PATH=str(bin)+';'+os.environ.get('PATH',''))
exe = out/'capture-test.exe'
build = subprocess.run([str(bin/'gcc.exe'),'-O2',str(test),'-o',str(exe)],env=env,capture_output=True)
(out/'compile.log').write_bytes(build.stdout+build.stderr)
assert build.returncode==0,build.stderr.decode(errors='replace')
result = subprocess.run([str(exe)],env=env,capture_output=True)
(out/'run.log').write_bytes(result.stdout+result.stderr)
assert result.returncode==0,result.stderr.decode(errors='replace')
write('integration-round2/IID-observer-tests/results.json', {
 'UTC':now(),'passed':True,'source_fragment_SHA256':hashlib.sha256(fragment.encode()).hexdigest(),
 'whole_observer_SHA256':sha(E/'integration-round2/emulator-guid-bind/automation.c'),
 'tests':['GUID16 crossing a4KB boundary','Little-endian DWORD serialization','Monotonic pre-instruction event order','Distinct retry attempts sharing one return observation','Partial-read valid-mask rejects incomplete GUID'],
 'scope':'Exact compiled capture functions, simulated physical RAM; not native Windows or an end-to-end page-walker test',
 'native_positive_control_still_required':True,
})
print(result.stdout.decode().strip())
