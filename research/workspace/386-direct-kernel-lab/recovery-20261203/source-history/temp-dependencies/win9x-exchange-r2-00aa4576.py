"""R2: fixed-value CAS-loop exchange, guarded LE helpers, no guest/ISO writes."""
from pathlib import Path
import collections, importlib.util, json, random, shutil, struct, sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r2';O.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(spec);spec.loader.exec_module(lab)
sys.path[:0]=[str(R/'386-cpuid-dispatch-v2'),str(R/'386-cpu-identification-audit/iso-update')]
from build_pe import guard,relocate,instructions
from microsoft_fdi import extract
stock=O/'stock';stock.mkdir(exist_ok=True)
p=stock/'ntkern-fe.vxd'
if not p.exists():
 e=extract(R/'386-cpuid-dispatch/stock/98fe/WIN98_48.CAB',stock,['ntkern.vxd'])
 assert e['Microsoft_FDICopy_success']and not e['callback_errors'];shutil.copyfile(stock/'ntkern.vxd',p)

sources={'98fe':p,'98se':R/'win98se-386-audit/reports/se-runtime-complete-audit/native-source/ntkern.vxd','me':P/'me/NTKERN.VXD'}
native_sources={'98fe':R/'386-cpu-identification-audit/98fe/VMM32-analysis-copy.VXD','98se':sources['98se'],'me':lab.RP/'VMM32-original-W3.VXD'}
swap_a='pushfd;xchg al,ah;rol eax,16;xchg al,ah;popfd;'
swap_d='pushfd;xchg dl,dh;rol edx,16;xchg dl,dh;popfd;'
fixed='mov eax,edx;xchg dword ptr [ecx],eax;cmp eax,eax;ret'
restore='pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd;ret'
add='pushfd;cli;push edx;mov eax,[ecx];lock add dword ptr [ecx],edx;'+restore
records=[]

for system,path in sources.items():
 raw=path.read_bytes();b=bytearray(raw);le=struct.unpack_from('<I',raw,60)[0];assert raw[le:le+2]==b'LE'
 obj=lab.LEObject(raw,le,0);cursor=(obj.size+15)&~15
 nr=native_sources[system].read_bytes();nl=next(v for name,v in lab.modules(nr)if name=='NTKERN');native_obj=lab.LEObject(nr,nl,0)
 if system!='me':assert obj.read(0,obj.size)==native_obj.read(0,obj.size)
 rows=[];allowed=set(range(obj.record,obj.record+4));shared=None;shared_hex=None
 def write(at,code):
  obj.write(b,at,code);allowed.update(obj.offset(at+k)for k in range(len(code)))
 def add_gate(name,pattern,body):
  global cursor,shared,shared_hex
  orig=bytes.fromhex(pattern);code=native_obj.read(0,native_obj.size)
  entry=code.find(orig);assert entry>=0 and code.find(orig,entry+1)<0,(system,name)
  assert obj.read(entry,len(orig))==orig,(system,name,'already modified')
  # Check direct edges into the overwritten interior, using linear decode
  # only as an extra guard; this is not a complete indirect-target proof.
  scan=lab.capstone.Cs(lab.capstone.CS_ARCH_X86,lab.capstone.CS_MODE_32);scan.detail=True;scan.skipdata=True
  for i in scan.disasm(code,0):
   if i.id and i.group(lab.capstone.CS_GRP_JUMP)and i.operands and i.operands[0].type==lab.capstone.x86.X86_OP_IMM:
    target=i.operands[0].imm
    assert not(entry<target<entry+len(orig)and not entry<=i.address<entry+len(orig)),(system,name,'interior incoming edge',hex(i.address))
  if shared is None:
   shared=cursor
   shared_code=lab.asm('''pushfd;pushad;pushfd;pop eax;mov ecx,eax;xor eax,0x200000;push eax;popfd;
pushfd;pop eax;push ecx;popfd;xor eax,ecx;test eax,0x200000;jz acprobe;
xor eax,eax;cpuid;test eax,eax;jz acprobe;mov eax,1;cpuid;and eax,0xf00;cmp eax,0x400;jb low;jmp high;
acprobe:mov edx,esp;and esp,0xfffffffc;pushfd;pop eax;mov ecx,eax;xor eax,0x40000;push eax;popfd;
pushfd;pop eax;push ecx;popfd;mov esp,edx;xor eax,ecx;test eax,0x40000;jz low;
high:popad;popfd;ret;low:add dword ptr [esp+36],5;popad;popfd;ret''',shared)
   assert obj.read(shared,len(shared_code))==bytes(len(shared_code))
   write(shared,shared_code);shared_hex=shared_code.hex();cursor=(shared+len(shared_code)+3)&~3
  at=cursor;native=at+15
  ins=list(lab.MD.disasm(orig,entry));assert sum(i.size for i in ins)==len(orig)
  nc,rels=relocate(ins,native,entry+len(orig),set());assert not rels
  fallback=native+len(nc);fc=lab.asm(body,fallback)
  gc=b'\xe8'+struct.pack('<i',shared-at-5)+lab.jump(at+5,native)+lab.jump(at+10,fallback)
  blob=gc+nc+fc
  assert len(gc)==15 and at+len(blob)<=obj.npages*obj.pagesize,(system,name,'insufficient mapped slack')
  assert obj.read(at,len(blob))==bytes(len(blob))
  write(at,blob);write(entry,lab.jump(entry,at).ljust(len(orig),b'\x90'))
  rows.append({'name':name,'entry':entry,'original_hex':orig.hex(),'guard':at,'guard_hex':gc.hex(),
               'native':native,'native_hex':nc.hex(),'fallback':fallback,'fallback_hex':fc.hex(),
               'direct_interior_edges_checked':True,'complete_indirect_target_analysis':False})
  cursor=(at+len(blob)+3)&~3

 if system=='me':
  # This v2 site already has a CPU guard. Keep it and its original native copy.
  old=next(x for x in json.loads((lab.RP/'ntkern-atomics-patch.json').read_text())['patches']if x['name']=='exchange_spin')
  at=int(old['stub_offset'],0);before=bytes.fromhex(old['stub_bytes']);assert obj.read(at,len(before))==before
  code=lab.asm(fixed,at);assert len(code)<=len(before);write(at,code.ljust(len(before),b'\x90'))
  gate=next(s for s in json.loads((R/'386-cpuid-dispatch-v2/VMM-build.json').read_text())[0]['sites']if s['component']=='NTKERN'and s['fallback_rva']==at)
  rows.append({'name':'fixed_exchange','entry':gate['entry_rva'],'original_hex':'8b01f00fb11175fac3',
               'guard':gate['guard_rva'],'guard_hex':gate['guard_hex'],'native':gate['native_rva'],
               'native_hex':gate['native_hex'],'fallback':at,'fallback_hex':code.hex(),'existing_selector_and_native_copy_preserved':True})
 else:
  add_gate('fixed_exchange','8b010fb11175fbc3',fixed)
  add_gate('exchange_add','8bc2f00fc101c3',add)

 # Known complete byte-swap helper functions, not a raw opcode search.
 # FE has none of these BSWAP helpers; its original 386 implementations stay.
 code=native_obj.read(0,native_obj.size)
 for name,pattern,body in [('byteswap32','8bc10fc8c3','mov eax,ecx;'+swap_a+'ret'),
                            ('byteswap64','8bd08bc10fca0fc8c3','mov edx,eax;mov eax,ecx;'+swap_d+swap_a+'ret')]:
  if bytes.fromhex(pattern)in code:add_gate(name,pattern,body)
 if cursor!=obj.size:struct.pack_into('<I',b,obj.record,cursor)
 assert len(b)==len(raw)
 assert all(k in allowed for k,(a,c)in enumerate(zip(raw,b))if a!=c)
 dest=O/system/'NTKERN.VXD';dest.parent.mkdir(exist_ok=True);dest.write_bytes(b)
 records.append({'system':system,'input':str(path),'input_sha256':lab.sha(raw),'output':str(dest),
                 'sha256':lab.sha(b),'object_size_before':obj.size,'object_size_after':cursor,
                 'capacity':obj.npages*obj.pagesize,'sites':rows,'shared_selector':shared,'shared_selector_hex':shared_hex,'page_tables_fixups_and_other_objects_unchanged':True})
 print(system,'built',[(x['name'],hex(x['entry']))for x in rows],flush=True)

# Preserve the previously tested direct TCPIP LOCK ADD improvement in the set.
(O/'me').mkdir(exist_ok=True);shutil.copyfile(P/'me/TCPIP.SYS',O/'me/TCPIP.SYS')

def run(u,at,old,delta,acc,flags,kind,interrupt=False):
 regs=[acc,0x200000,delta,0x12345678,0x31415926,0x87654321,0x202000,0x208000]
 for r,v in zip(lab.REG,regs):u.reg_write(r,v)
 u.reg_write(lab.UC_X86_REG_EFLAGS,flags);u.mem_write(0x200000,struct.pack('<I',old))
 u.mem_write(0x208000,struct.pack('<4I',0x110000,acc,0x12345678,0x87654321))
 u.emu_start(at,0x110000,count=200)
 assert u.reg_read(lab.UC_X86_REG_EIP)==0x110000
 return ([u.reg_read(r)for r in lab.REG],u.reg_read(lab.UC_X86_REG_EFLAGS),bytes(u.mem_read(0x200000,4)))

rng=random.Random(38698);edges=[0,1,0xf,0x10,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]
cases=[(a,b)for a in edges for b in edges]+[(rng.getrandbits(32),rng.getrandbits(32))for _ in range(192)]
totals=[];total=0
for rec in records:
 data=Path(rec['output']).read_bytes();le=struct.unpack_from('<I',data,60)[0];obj=lab.LEObject(data,le,0);image=obj.read(0,obj.size)
 for site in rec['sites']:
  native=bytes.fromhex(site['original_hex']);fallback=bytes.fromhex(site['fallback_hex'])
  a=lab.engine(native,0x100000+site['entry'],0x110000)
  b=lab.engine(fallback,0x100000+site['fallback'],0x110000)
  count=0
  for old,delta in cases:
   for flags in [0x2,0x202,0xcd7,0xed7]:
    acc=delta^0x10203040
    x=run(a,0x100000+site['entry'],old,delta,acc,flags,site['name'])
    y=run(b,0x100000+site['fallback'],old,delta,acc,flags,site['name'])
    assert x==y,(rec['system'],site['name'],old,delta,flags,x,y)
    count+=1
  # Re-read the complete output image, run actual entry and CPU selector.
  routes=collections.Counter()
  for profile,idbit,acbit,signature in [('386',False,False,0),('486 no CPUID',False,True,0),('486 CPUID',True,True,0x400),('Pentium',True,True,0x500)]:
   for old,delta in [(0,1),(1,0xffffffff),(0x7fffffff,1),(0xffffffff,1)]:
    for flags in [0x2,0x202]:
     u=lab.engine(image,0x100000,0x110000);visited=[]
     def hook(uc,address,size,_):
      op=bytes(uc.mem_read(address,size))
      if address==0x100000+site['fallback']:visited.append('fallback')
      if address==0x100000+site['native']:visited.append('native')
      if op==b'\x9d':
       sp=uc.reg_read(lab.UC_X86_REG_ESP);v=struct.unpack('<I',uc.mem_read(sp,4))[0]
       if not idbit:v&=~0x200000
       if not acbit:v&=~0x40000
       uc.mem_write(sp,struct.pack('<I',v))
      if op==b'\x0f\xa2':
       assert idbit
       leaf=uc.reg_read(lab.UC_X86_REG_EAX);uc.reg_write(lab.UC_X86_REG_EAX,1 if leaf==0 else signature)
       for r in [lab.UC_X86_REG_EBX,lab.UC_X86_REG_ECX,lab.UC_X86_REG_EDX]:uc.reg_write(r,0xcccccccc)
       uc.reg_write(lab.UC_X86_REG_EIP,address+size)
      if profile=='386':
       i=next(lab.MD.disasm(op,address));assert not any(n in i.mnemonic for n in ['xadd','cmpxchg','bswap'])
     u.hook_add(lab.UC_HOOK_CODE,hook)
     expected=run(a,0x100000+site['entry'],old,delta,delta,flags,site['name'])
     actual=run(u,0x100000+site['entry'],old,delta,delta,flags,site['name'])
     assert expected==actual,(rec['system'],site['name'],profile,expected,actual)
     assert visited==['fallback'if profile=='386'else'native'],visited
     routes[profile]+=1;count+=1
  totals.append({'system':rec['system'],'name':site['name'],'comparisons':count,'CPU_routes':dict(routes)})
  total+=count
  print('Passed',rec['system'],site['name'],count,flush=True)

# Force one stale comparison at the exchange loop, then prove XCHG returns
# the same old value after a context-preserving interrupt updates the memory.
retry_tests=0
for rec in records:
 site=next(s for s in rec['sites']if s['name']=='fixed_exchange')
 native=bytes.fromhex(site['original_hex']);replacement=lab.asm(fixed,0x100000)
 for old in edges:
  for desired in edges:
   results=[];attempt_counts=[]
   for original,code in [(True,native),(False,replacement)]:
    u=lab.engine(code,0x100000,0x110000);fired=[];attempts=[]
    def hook(uc,address,size,_):
     i=next(lab.MD.disasm(bytes(uc.mem_read(address,size)),address))
     if 'cmpxchg'in i.mnemonic or i.mnemonic=='xchg':
      attempts.append(address)
      if not fired:
       uc.mem_write(0x200000,struct.pack('<I',(old+7)&0xffffffff));fired.append(True)
    u.hook_add(lab.UC_HOOK_CODE,hook)
    results.append(run(u,0x100000,old,desired,0xabcdef12,0x202,'fixed_exchange'));attempt_counts.append(len(attempts))
   assert results[0]==results[1],(rec['system'],old,desired,results)
   assert attempt_counts==[2,1],attempt_counts
   retry_tests+=1

result={'status':'experimental; not boot tested','records':records,'tests':totals,'total_comparisons':total+retry_tests,
        'forced_retry_comparisons':retry_tests,'all_fixed_exchange_returns_and_success_flags_preserved':True,
        'native_486_plus_paths_preserved':True,'no_user_mode_CLI_added':True,
        'limits':'No full boot, real IRQ, SMP, NMI, DMA or page-fault proof. New FE/SE entries checked for direct interior edges; arbitrary indirect interior entries were not proved absent.'}
(O/'exchange-build.json').write_text(json.dumps(result,indent=2))
print(json.dumps({'total_comparisons':result['total_comparisons'],'output':str(O)}),flush=True)
