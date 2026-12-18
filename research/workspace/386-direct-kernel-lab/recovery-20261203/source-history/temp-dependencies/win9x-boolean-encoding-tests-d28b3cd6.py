from pathlib import Path
import sys,json,hashlib,random,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab/r6';O=P/'boolean-encoding-tests';O.mkdir(exist_ok=True);sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import unicorn
from unicorn.x86_const import *
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI];status=[(1,1),(2,4),(4,16),(8,64),(16,128),(32,2048)]
cases={};modules=0
for directory in ['boolean-v2','boolean-crossregister']:
 for path in(P/directory).glob('*.json'):
  if len(path.stem)!=64:continue
  try:r=json.loads(path.read_text())
  except json.JSONDecodeError:continue
  modules+=1
  for s in r.get('sites',[]):
   if directory=='boolean-v2':variants=[(s['original_bytes'],a['bytes'],a['proof']['changed_or_undefined_status_mask'])for a in s['alternatives']]
   else:variants=[(s['original_bytes'],s['replacement_bytes'],s['changed_or_unproved_flag_mask'])]
   for old,new,mask in variants:
    key=(s['mode'],old,new,mask);h=hashlib.sha256(repr(key).encode()).hexdigest();cases[h]=key
binary_candidate_shapes=len(cases)
sys.path.insert(0,str(R/'nt4-386-audit/tools/python'));import keystone
# Check the bit-transform library even when no matching pair occurs in stock
# Windows. These are synthetic encoding tests, not extra Windows candidates.
for mode in [16,32]:
 k=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16 if mode==16 else keystone.KS_MODE_32)
 for theorem in json.loads((P/'boolean-crossregister/bit-theorems.json').read_text()):
  width=theorem['width'];register='ax'if width==16 else'eax'
  for bit in [0,width//2,width-1]:
   old=bytes(k.asm(theorem['first']+' '+register+','+str(bit)+';'+theorem['second']+' '+register+','+str(bit))[0]);newop,last=theorem['replacement'];new=bytes(k.asm(newop+' '+register+','+str(bit)+';'+last)[0]);key=(mode,old.hex(),new.hex(),62);h=hashlib.sha256(repr(key).encode()).hexdigest();cases[h]=key
synthetic_library_shapes_added=len(cases)-binary_candidate_shapes
donepath=O/'passed-shapes.json';done=json.loads(donepath.read_text())if donepath.exists()else{};engines={};traces={}
for mode in [16,32]:
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_16 if mode==16 else unicorn.UC_MODE_32);u.mem_map(0,0x10000);u.mem_write(0x3000,b'\x39\xd2');access=[]
 def hook(uc,kind,address,size,value,data):data.append((kind,address,size))
 u.hook_add(unicorn.UC_HOOK_MEM_READ|unicorn.UC_HOOK_MEM_WRITE,hook,access);engines[mode]=u;traces[mode]=access
rng=random.Random(386486);count=0;newshapes=0;started=time.monotonic()
for number,(h,(mode,oldhex,newhex,mask))in enumerate(cases.items(),1):
 if h in done:continue
 old=bytes.fromhex(oldhex);new=bytes.fromhex(newhex);u=engines[mode];u.mem_write(0x1000,old);u.mem_write(0x2000,new);u.ctl_remove_cache(0x1000,0x4000);allowed=sum(value for bit,value in status if mask&bit);inputs=[0,1,0xffffffff,0x80000000,0x7fffffff,0xffff0000,0x0000ffff,0x55aa0123]+[rng.getrandbits(32)for _ in range(4)]
 for value in inputs:
  initial=[((value<<j)|(value>>(32-j if j else 32)))&0xffffffff for j in range(8)];initial=[v^(j*0x11223344&0xffffffff)for j,v in enumerate(initial)]
  for flags in [0x202,0xcd7,0x602]:
   outputs=[]
   for address,raw in [(0x1000,old),(0x2000,new)]:
    u.reg_write_batch(list(zip(REG,initial)));u.reg_write(UC_X86_REG_EFLAGS,flags);traces[mode].clear()
    if raw:u.emu_start(address,address+len(raw),count=32)
    registers=list(u.reg_read_batch(REG));f=u.reg_read(UC_X86_REG_EFLAGS);assert not traces[mode],('Unexpected memory access',mode,oldhex,newhex,traces[mode])
    u.emu_start(0x3000,0x3002,count=1);outputs.append((registers,f,u.reg_read(UC_X86_REG_EFLAGS)))
   a,b=outputs;assert a[0]==b[0],('GPR mismatch',h,mode,oldhex,newhex,value,a,b)
   assert not((a[1]^b[1])&~allowed),('Flag proof mismatch',h,mode,oldhex,newhex,mask,value,a,b)
   assert a[2]==b[2],('Post-overwrite flag mismatch',h,a,b)
   count+=1
 done[h]={'mode':mode,'original':oldhex,'replacement':newhex,'unproved_flag_mask':mask,'comparisons':len(inputs)*3};newshapes+=1
 if newshapes%500==0:donepath.write_text(json.dumps(done));print('Boolean machine shapes',newshapes,'/',len(cases),'comparisons',count,'seconds',round(time.monotonic()-started),flush=True)
donepath.write_text(json.dumps(done));report={'encoding_shapes_in_current_snapshot':len(cases),'binary_candidate_encoding_shapes':binary_candidate_shapes,'synthetic_bit_library_shapes_added':synthetic_library_shapes_added,'both_scans_completed':(P/'boolean-v2/summary.json').exists()and(P/'boolean-crossregister/summary.json').exists(),'passed_shapes_total':len(done),'new_shapes_this_run':newshapes,'new_comparisons_this_run':count,'comparisons_total':sum(r['comparisons']for r in done.values()),'modules_snapshot_read':modules,'all_GPRs_and_unrelated_flags_match':True,'post_defined_overwrite_full_flags_match':True,'extra_memory_accesses':0,'failures':[],'scope':'Actual original and generated bytes, 16/32-bit x86, partial registers, all GPRs, defined/projected flags and later defined overwrite. Tests data/flag encodings; does not establish Windows reachability, intermediate debug/fetch exception equivalence or compaction safety. Synthetic bit-library cases are separated from actual binary candidates.'};(O/'tests.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
