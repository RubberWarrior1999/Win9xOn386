"""Use real GetWinFlags fallback for every vendor when CPUID is absent."""
from pathlib import Path
import json,struct,sys,hashlib
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
sys.path.insert(0,str(ROOT/'xp486-cpuid/tools/python'))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16,UC_HOOK_CODE
from unicorn.x86_const import *
meta=json.loads((OUT/'sysdm-ne-metadata.json').read_text())
old=(OUT/'installed/WINDOWS/SYSTEM/SYSDM.CPL').read_bytes()
code=meta['segments'][0];site=code['file_offset']+0xf79
assert old[site:site+4]==bytes.fromhex('0f84ed00')
new=bytearray(old);new[site+2:site+4]=bytes.fromhex('0001')
assert len(new)==len(old)
calls={off-1:r['name'] for r in meta['relocations'] if r['segment']==1 and r['source_type']==3 for off in r['offsets']}
for r in meta['relocations']:
    if r['segment']==1:
        assert all(not 0xf79<=o<=0xf7c for o in r['offsets'])
sizes={'KERNEL!#217':12,'KERNEL!#218':12,'KERNEL!#220':4,'KERNEL!#225':24,'KERNEL!#132':0,'USER!#430':8,'KERNEL!#88':8,'KERNEL!#89':8,'KERNEL!#90':4,'KERNEL!#219':8,'KERNEL!#226':24,'USER!#92':8}
results=[]
for patched in (False,True):
 for vendor in ('','AuthenticAMD','GenuineIntel','CyrixInstead'):
  for flags in (0x1825,0x1829):
   # Cyrix without CPUID has a separate privileged port-I/O detector.
   # Its original branch is deliberately retained only on CPUID-present path.
   if vendor=='CyrixInstead' and not patched:continue
   u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x100000)
   binary=bytes(new) if patched else old
   for selector,index in ((0x1000,0),(0x2000,7)):
    s=meta['segments'][index];u.mem_write(selector*16,binary[s['file_offset']:s['file_offset']+s['size']])
   for r,v in ((UC_X86_REG_CS,0x1000),(UC_X86_REG_DS,0x2000),(UC_X86_REG_SS,0x3000),(UC_X86_REG_SP,0xf000)):u.reg_write(r,v)
   u.mem_write(0x3f000,struct.pack('<HH',0xff00,0x1000))
   registry={'VendorIdentifier':vendor} if vendor else {};events=[];shown=[]
   def far(raw):off,seg=struct.unpack('<HH',raw);return seg*16+off
   def string(at):
    data=bytearray()
    while (v:=u.mem_read(at+len(data),1)[0]):data.append(v)
    return data.decode('cp1252')
   def hook(u,address,size,user):
    ip=address-0x10000
    assert bytes(u.mem_read(address,2))!=b'\x0f\xa2','CPUID reached on legacy path'
    name=calls.get(ip)
    if name is None:return
    assert name in sizes,(hex(ip),name)
    sp=u.reg_read(UC_X86_REG_SP);a=bytes(u.mem_read(0x30000+sp,sizes[name]));ret=0
    if name in ('KERNEL!#217','KERNEL!#218'):u.mem_write(far(a[:4]),struct.pack('<I',0x1234))
    elif name=='KERNEL!#225':
     vn=string(far(a[16:20]))
     if vn in registry:
      raw=registry[vn].encode()+b'\0';u.mem_write(far(a[4:8]),raw);u.mem_write(far(a[:4]),struct.pack('<I',len(raw)))
     else:ret=2
    elif name=='KERNEL!#132':ret=flags
    elif name=='USER!#430':ret=int(string(far(a[:4]))!=string(far(a[4:8])))
    elif name in ('KERNEL!#88','KERNEL!#89'):
     text=string(far(a[:4]));dest=far(a[4:8])
     if name=='KERNEL!#89':dest+=len(string(dest))
     u.mem_write(dest,text.encode()+b'\0')
    elif name=='KERNEL!#90':ret=len(string(far(a)))
    elif name=='KERNEL!#219':ret=2
    elif name=='KERNEL!#226':
     count=struct.unpack_from('<I',a,0)[0];vn=string(far(a[16:20]));text=bytes(u.mem_read(far(a[4:8]),count)).decode('cp1252').rstrip('\0')
     registry[vn]=text;events.append({'value':vn,'data':text})
    elif name=='USER!#92':shown.append(string(far(a[:4])))
    u.reg_write(UC_X86_REG_AX,ret&65535);u.reg_write(UC_X86_REG_DX,ret>>16);u.reg_write(UC_X86_REG_SP,sp+sizes[name]);u.reg_write(UC_X86_REG_IP,ip+5)
   u.hook_add(UC_HOOK_CODE,hook);u.emu_start(0x10f16,0x1ff00,count=2000)
   assert u.reg_read(UC_X86_REG_IP)==0xff00
   family='80386' if flags&4 else '80486'
   expected=[family] if patched or vendor=='GenuineIntel' else []
   assert [e['data'] for e in events if e['value']=='Identifier']==expected
   u.reg_write(UC_X86_REG_BP,0xe000);u.reg_write(UC_X86_REG_SP,0xdf00);u.reg_write(UC_X86_REG_SI,1);u.reg_write(UC_X86_REG_DI,0x43d)
   u.mem_write(0x3dff4,struct.pack('<I',0x1234))
   u.emu_start(0x10c79,0x10cb7,count=200);assert shown==expected
   results.append({'patched':patched,'vendor':vendor or '(missing)','GetWinFlags':hex(flags),'Identifier_generated_and_displayed':shown,'CPUID_executed':False})
# Check the unchanged CPUID-present branch falls through for both binaries.
for binary in (old,bytes(new)):
 u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x10000);u.mem_write(0x1000,binary[code['file_offset']+0xf76:code['file_offset']+0xf7d]);u.reg_write(UC_X86_REG_AX,0x3829)
 u.emu_start(0x1000,0x1007,count=2);assert u.reg_read(UC_X86_REG_IP)==0x1007
(OUT/'SYSDM-legacy-family.CPL').write_bytes(new)
report={'original_sha256':hashlib.sha256(old).hexdigest(),'patched_sha256':hashlib.sha256(new).hexdigest(),'file_size':len(old),'file_offset':hex(site),'NE_segment':1,'instruction_offset':'0xf79','original':'JE 0x106a (vendor check)','patched':'JE 0x107d (real CPU flags fallback)','original_bytes':old[site:site+4].hex(),'patched_bytes':new[site:site+4].hex(),'changed_bytes':2,'instructions_modified':1,'instances_modified':1,'new_instructions':0,'NE_headers_resources_relocations_unchanged':True,'legacy_cases_passed':len(results),'CPUID_present_branch_checks':2,'test_scope':'Actual NE CPU-name and General-page machine code, with only registry/string/UI APIs stubbed. CPUID-present conditional branch checked; full modern-CPU naming not executed.','cases':results}
(OUT/'sysdm-patch-tests.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
