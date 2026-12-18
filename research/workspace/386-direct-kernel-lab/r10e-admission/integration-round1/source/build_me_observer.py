"""Me-specific, fixup-masked kernel anchors; existing bounded collectors."""
from pathlib import Path
import sys,struct,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
from windows_profile import ne_segment
from ne_fastload import parse
from checkpoint_view import fat_view
I=E/'integration-round1';root=I/'emulator-me-bind';root.mkdir(exist_ok=True)
assert not(root/'build.json').exists()
case=E/'windows/me-graphics-8';f=fat_class()(case/'disk.img') if(case/'disk.img').exists() else fat_view(case)
try:raw=f.read('WINDOWS/SYSTEM/KRNL386.EXE');dib=f.read('WINDOWS/SYSTEM/DIBENG.DLL')
finally:f.close()
assert hashlib.sha256(raw).hexdigest()=='e9d2cc86f19d998887dcc9b0a57314aa7d9bc48de4e30b3f1ad7bafeb4f2cf6e'
# ne_segment reads a path. Keep one small compressed CAS reference; decode the
# segment/fixup masks directly with the same routine via a read_bytes adapter.
class BytesPath:
 def __init__(self,v):self.v=v
 def read_bytes(self):return self.v
s=(B/'source/windows_profile.py').read_text();a=s.index('def ne_segment(');b=s.index('\ndef main(',a)
ns={'Path':lambda p:p,'struct':struct};exec(compile(s[a:b],'same-NE-fixup-reader','exec'),ns)
patterns=[]
for name,index,pc in [('copy',1,0x14f9),('header',2,0x1582)]:
 buf,fix=ns['ne_segment'](BytesPath(raw),index);start=pc-24;body=buf[start:pc+40];mask=bytes(0 if start+j in fix else 255 for j in range(len(body)))
 patterns.append({'name':name,'segment':index,'pc':pc,'start':start,'bytes':body.hex(),'mask':mask.hex(),'checked':sum(x==255 for x in mask)})
 assert patterns[-1]['checked']>=48
dn=parse(dib);h=dn['NE_offset'];resname=struct.unpack_from('<H',dib,h+0x26)[0];module=bytes(dib[h+resname:h+resname+7]);assert module==b'\x06DIBENG'
inc='static int ml_mode;static uint32_t ml_copybase,ml_copycs,ml_headerbase,ml_headercs,ml_dibheader;static unsigned ml_copyhits,ml_headerhits,ml_rejected;\n'
for p in patterns:
 name=p['name'];body=bytes.fromhex(p['bytes']);mask=bytes.fromhex(p['mask'])
 inc+=f'static const uint8_t ml_{name}_b[64]={{'+','.join(str(x)for x in body)+'};\n'
 inc+=f'static const uint8_t ml_{name}_m[64]={{'+','.join(str(x)for x in mask)+'};\n'
 inc+=f'''static int ml_{name}_match(uint32_t off){{if(!ml_mode||off!={p['pc']}||(cpu_state.seg_cs.ar_high&0x40))return 0;for(unsigned j=0;j<64;j++)if(ml_{name}_m[j]){{uint8_t b;if(!w9g_byte(cs+{p['start']}+j,&b)||b!=ml_{name}_b[j]){{ml_rejected++;return 0;}}}}ml_{name}base=cs;ml_{name}cs=CS;ml_{name}hits++;return 1;}}\n'''
inc+='''static int ml_dib_header(void){uint32_t base=cpu_state.seg_es.base;uint32_t h=w9m_read_with_cr3(cr3,base),count=w9m_read_with_cr3(cr3,base+0x1c);if((h&65535)!=0x454e||(count&65535)!=21)return 0;uint32_t n=w9m_read_with_cr3(cr3,base+0x26)&65535;uint8_t name[7];for(unsigned j=0;j<7;j++)if(!w9g_byte(base+n+j,name+j))return 0;if(memcmp(name,"\\x06" "DIBENG",7))return 0;ml_dibheader=base;return 1;}\n'''
src=(E/'emulator-api/automation.c').read_text();needle='static void w9g_pre(uint32_t off,uint32_t pref){';assert src.count(needle)==1;src=src.replace(needle,inc+'\n'+needle,1)
needle='if(CS!=0x13f || off!=0x14f9 ||';assert src.count(needle)==1;src=src.replace(needle,'if(!ml_copy_match(off) ||',1)
needle='if(CS==0x147 && off==0x1582 &&';assert src.count(needle)==1;src=src.replace(needle,'if(ml_header_match(off) && ml_dib_header() &&',1)
needle='static void w9c_pre(uint32_t off,uint32_t pref){';assert src.count(needle)==1
src=src.replace(needle,needle+'\n if(ml_mode){w9g_pre(off,pref);w9t_pre(off,pref);w9j_pre(off,pref);w9u_pre(off,pref);w9e_pre(off,pref);w9h_pre(off,pref);return;}\n',1)
commands=r'''
    if(!strcmp(argv[0],"ml")){
     resp.len=0;
     if(argc==2&&!strcmp(argv[1],"on")){ml_mode=1;w9f_enabled=1;sb_printf(&resp,"{\"ok\":true}");}
     else if(argc==2&&!strcmp(argv[1],"stats")){sb_printf(&resp,"{\"ok\":true,\"enabled\":%d,\"copy_base\":%u,\"copy_cs\":%u,\"header_base\":%u,\"header_cs\":%u,\"DIBENG_NE_header\":%u,\"copy_hits\":%u,\"header_hits\":%u,\"rejected_anchors\":%u}",ml_mode,ml_copybase,ml_copycs,ml_headerbase,ml_headercs,ml_dibheader,ml_copyhits,ml_headerhits,ml_rejected);}
     else respond_error("ml on | stats");
    }else
'''
needle='    if(!strcmp(argv[0],"eapi"))';assert src.count(needle)==1;src=src.replace(needle,commands+'\n'+needle,1)
(root/'automation.c').write_text(src,encoding='utf-8')
write('integration-round1/emulator-me-bind/anchor-manifest.json',{'kernel_guest_path':'WINDOWS/SYSTEM/KRNL386.EXE','kernel_sha256':hashlib.sha256(raw).hexdigest(),'DIBENG_sha256':hashlib.sha256(dib).hexdigest(),'patterns':patterns,'DIBENG_module_name_from_NE_resident_table':True,'hardcoded_selectors_removed':[0x13f,0x147],'no_guest_memory_or_code_changes':True,'live_binding_requires_actual_run':True})
# Reuse the pinned one-TU compiler/link recipe, without overwriting prior builds.
recipe=(I/'source/build_observer.py').read_text();a=recipe.index('meta=json.loads');recipe=recipe[a:];recipe=recipe.replace("'integration-round1/emulator/build.json'","'integration-round1/emulator-me-bind/build.json'").replace("'bounded_window_records':1024,'bounded_function_records':1024,'bounded_fault_records':32,", "'Me_specific_loader_binding':True,")
from resources import require,sample
require('R10e-Me-specific-observer',130_000_000)
import subprocess,re
src=root/'automation.c';exec(compile(recipe,'same-pinned-private-TU-build','exec'))
