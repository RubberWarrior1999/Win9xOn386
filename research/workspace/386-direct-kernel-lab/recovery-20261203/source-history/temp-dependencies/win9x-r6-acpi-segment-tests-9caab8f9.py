from pathlib import Path
import json,struct
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/second-pass/acpi-caves-v2'
ns={};source=(T/'win9x-r6-inline-tests.py').read_text().split('records=json.loads')[0];exec(compile(source,'ACPI-test-definitions','exec'),ns)
TestCPU=ns['TestCPU'];lab=ns['lab'];profiles=ns['profiles'];DATA=ns['DATA'];SP=ns['SP'];total=0
from unicorn.x86_const import *
for record in json.loads((O/'build.json').read_text()):
 for base in [0x10000,0x1000000]:
  for profile in profiles:
   for flags in [0x2,0x202,0x602,0xad7]:
    t=TestCPU(record['output'],base,True);u=t.u;site=record['site'];t.config={'profile':profile,'ptr':DATA+0x100,'inject':False,'fallback':base+site['fallback_rva'],'native':base+site['native_rva']}
    gbase=0x40000000;u.mem_map(gbase,4096)
    desc=lambda base,access:struct.pack('<II',((base&0xffff)<<16)|0xffff,((base>>16)&255)|(access<<8)|(0xcf<<16)|(base&0xff000000))
    g=bytes(8)+desc(0,0x9a)+desc(0,0x92)+desc(0,0x92)+desc(0x30000000,0x92)+desc(0x31000000,0x92)+desc(0x32000000,0x92);u.mem_write(gbase,g);u.reg_write(UC_X86_REG_GDTR,(0,gbase,len(g)-1,0));u.reg_write(UC_X86_REG_CS,8)
    selectors=[(UC_X86_REG_DS,0x10),(UC_X86_REG_SS,0x18),(UC_X86_REG_ES,0x20),(UC_X86_REG_FS,0x28),(UC_X86_REG_GS,0x30)]
    for reg,value in selectors:u.reg_write(reg,value)
    initial=[0x11223344,0x22334455,0x33445566,0x44556677,DATA+0x100,DATA+0x200,DATA+0x300,SP]
    for reg,value in zip(lab.REG,initial):u.reg_write(reg,value)
    u.reg_write(UC_X86_REG_EFLAGS,flags);normalized=u.reg_read(UC_X86_REG_EFLAGS);u.mem_write(SP,bytes(range(64)))
    expected=bytes(u.mem_read(base+record['source_block_rva'],record['capacity']))
    if profile[0]=='386':
     expected=bytearray.fromhex(record['inlined_payload_hex']);pe=lab.pefile.PE(record['baseline']);struct.pack_into('<I',expected,4,site['new_absolute_pointer']+base-pe.OPTIONAL_HEADER.ImageBase);expected=bytes(expected)
    u.emu_start(base+record['init_rva'],base+record['original_init_rva'],count=4096)
    assert [u.reg_read(reg)for reg in lab.REG]==initial
    assert u.reg_read(UC_X86_REG_EFLAGS)==normalized
    assert [(reg,u.reg_read(reg))for reg,value in selectors]==selectors
    assert bytes(u.mem_read(SP,64))==bytes(range(64))
    assert bytes(u.mem_read(base+record['source_block_rva'],record['capacity']))==expected
    total+=1
(O/'segment-tests.json').write_text(json.dumps({'initializer_comparisons':total,'ES_initially_nonflat_and_distinct_from_DS':True,'DS_SS_ES_FS_GS_preserved':True,'GPRs_flags_DF_live_stack_preserved':True,'two_relocated_image_bases':True,'native_486_routes_untouched':True,'failures':[],'scope':'Kernel flat DS contract, deliberately nonflat ES/FS/GS. This verifies temporary ES=DS and restoration; arbitrary nonflat DS is outside the original PE driver addressing contract.'},indent=2));print('Segment-aware initializers passed',total,flush=True)
