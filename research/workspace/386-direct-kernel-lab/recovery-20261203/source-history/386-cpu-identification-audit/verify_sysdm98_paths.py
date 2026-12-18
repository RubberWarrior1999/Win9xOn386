"""Run original NE CPU-name routine with stubbed registry/string APIs.

All memory and registry state are isolated in Unicorn; no guest writes.
"""
from pathlib import Path
import json,sys,struct
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'xp486-cpuid/tools/python'))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16,UC_HOOK_CODE
from unicorn.x86_const import *
meta=json.loads((root/'98fe/sysdm-ne-metadata.json').read_text())
b=(root/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL').read_bytes()
calls={off-1:r['name'] for r in meta['relocations'] if r['segment']==1 and r['source_type']==3 for off in r['offsets']}
prototype='--prototype' in sys.argv
manual='--manual' in sys.argv
results=[]
cases=[('',0x0825)] if manual else [(v,f) for v in ['', 'AuthenticAMD','GenuineIntel'] for f in [0x0825,0x0829]]
for vendor,winflags in cases:
    uc=Uc(UC_ARCH_X86,UC_MODE_16);uc.mem_map(0,0x100000)
    for selector,index in [(0x1000,0),(0x2000,7)]:
        s=meta['segments'][index];uc.mem_write(selector*16,b[s['file_offset']:s['file_offset']+s['size']])
    if prototype:
        # In-memory model only: a real NE patch would need valid segment layout.
        stub=0xb100
        uc.mem_write(0x10000+stub,b'\x89\x46\xfc\xe9'+struct.pack('<H',(0x10f1-(stub+6))&65535))
        for branch in [0x1148,0x14a6]:
            assert uc.mem_read(0x10000+branch,2)==b'\x0f\x84'
            uc.mem_write(0x10000+branch+2,struct.pack('<H',(stub-(branch+4))&65535))
    uc.reg_write(UC_X86_REG_CS,0x1000);uc.reg_write(UC_X86_REG_DS,0x2000)
    uc.reg_write(UC_X86_REG_SS,0x3000);uc.reg_write(UC_X86_REG_SP,0xf000)
    uc.mem_write(0x3f000,struct.pack('<HH',0xff00,0x1000))
    registry={'VendorIdentifier':vendor} if vendor else {}
    if manual:registry['Identifier']='80386'
    shown=[]
    events=[];visited=[];api_sizes={'KERNEL!#217':12,'KERNEL!#218':12,'KERNEL!#220':4,'KERNEL!#225':24,'KERNEL!#132':0,'USER!#430':8,'KERNEL!#88':8,'KERNEL!#89':8,'KERNEL!#90':4,'KERNEL!#219':8,'KERNEL!#226':24,'USER!#92':8}
    def far(raw):off,seg=struct.unpack('<HH',raw);return seg*16+off
    def string(at):
        out=bytearray()
        while (v:=uc.mem_read(at+len(out),1)[0]):out.append(v)
        return out.decode('cp1252')
    def hook(uc,address,size,data):
        ip=address-0x10000;visited.append(ip)
        if uc.mem_read(address,2)==b'\x0f\xa2':raise AssertionError('CPUID on a no-CPUID path')
        name=calls.get(ip)
        if name is None:return
        if name not in api_sizes:raise AssertionError((hex(ip),name))
        sp=uc.reg_read(UC_X86_REG_SP);args=bytes(uc.mem_read(0x30000+sp,api_sizes[name]));ret=0
        if name in ['KERNEL!#217','KERNEL!#218']:
            uc.mem_write(far(args[:4]),struct.pack('<I',0x1234))
            events.append({'api':name,'key':string(far(args[4:8]))})
        elif name=='KERNEL!#225':
            value=string(far(args[16:20]))
            if value in registry:
                raw=registry[value].encode()+b'\0';uc.mem_write(far(args[4:8]),raw);uc.mem_write(far(args[:4]),struct.pack('<I',len(raw)))
            else:ret=2
            events.append({'api':name,'value':value,'status':ret})
        elif name=='KERNEL!#132':ret=winflags
        elif name=='USER!#430':ret=0 if string(far(args[:4]))==string(far(args[4:8])) else 1
        elif name in ['KERNEL!#88','KERNEL!#89']:
            src=string(far(args[:4]));dest=far(args[4:8])
            if name=='KERNEL!#89':dest+=len(string(dest))
            uc.mem_write(dest,src.encode()+b'\0')
        elif name=='KERNEL!#90':ret=len(string(far(args)))
        elif name=='KERNEL!#219':events.append({'api':'RegDeleteKey','subkey':string(far(args[:4]))});ret=2
        elif name=='KERNEL!#226':
            count=struct.unpack_from('<I',args,0)[0]
            value=string(far(args[16:20]));raw=bytes(uc.mem_read(far(args[4:8]),count))
            events.append({'api':'RegSetValueEx','value':value,'data':raw.decode('cp1252')})
            registry[value]=raw.decode('cp1252').rstrip('\0')
        elif name=='USER!#92':shown.append(string(far(args[:4])))
        uc.reg_write(UC_X86_REG_AX,ret&65535);uc.reg_write(UC_X86_REG_DX,ret>>16)
        uc.reg_write(UC_X86_REG_SP,sp+api_sizes[name])
        uc.reg_write(UC_X86_REG_IP,ip+5)
    uc.hook_add(UC_HOOK_CODE,hook)
    uc.emu_start(0x10f90,0x1ff00,count=2000)
    assert uc.reg_read(UC_X86_REG_IP)==0xff00
    outputs=[e['data'] for e in events if e.get('api')=='RegSetValueEx' and e.get('value')=='Identifier']
    family='80386' if winflags&4 else '80486'
    assert outputs==([family] if prototype or vendor=='GenuineIntel' else [])
    # Execute the actual General-page Identifier read/display block.
    uc.reg_write(UC_X86_REG_BP,0xe000);uc.reg_write(UC_X86_REG_SP,0xdf00)
    uc.reg_write(UC_X86_REG_DI,1);uc.reg_write(UC_X86_REG_SI,0x43d)
    uc.mem_write(0x3dff4,struct.pack('<I',0x1234))
    uc.emu_start(0x10cb5,0x10cf3,count=200)
    assert shown==(['80386'] if manual else outputs)
    result={'in_memory_prototype':prototype,'manual_Identifier':manual,'VendorIdentifier':vendor or '(missing)','GetWinFlags':hex(winflags),'Identifier_written':outputs,'Identifier_displayed':shown,'CPUID_executed':False,'events':events,'visited_offsets':[hex(v) for v in visited]}
    results.append(result)
    print('manual' if manual else 'prototype' if prototype else 'original',vendor or '(missing)',hex(winflags),'writes',outputs,'displays',shown)
(root/'98fe'/('verified-sysdm-manual.json' if manual else 'verified-sysdm-prototype.json' if prototype else 'verified-sysdm-paths.json')).write_text(json.dumps(results,indent=2))
