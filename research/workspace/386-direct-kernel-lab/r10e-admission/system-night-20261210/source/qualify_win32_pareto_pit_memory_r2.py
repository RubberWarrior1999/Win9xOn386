"""Functional exact32 ROM fixture; synthetic I/O, no VM/image/timing claim."""
from pathlib import Path
import sys,json,struct,hashlib,datetime,textwrap,ctypes
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
from unicorn import *
from unicorn.x86_const import *
k=ctypes.windll.kernel32;k.GetCurrentProcess.restype=ctypes.c_void_p;k.SetPriorityClass.argtypes=[ctypes.c_void_p,ctypes.c_uint];k.SetPriorityClass.restype=ctypes.c_int
assert k.SetPriorityClass(k.GetCurrentProcess(),0x4000)
source=(N/'source/generated_win32_pareto_pit_r2.py').read_text();end=source.index(" (case/'memory-map.json').write_text")
prefix=source[:end].replace('case.mkdir(parents=True);','')+' return locals()\n';assert 'vm.launch(' not in prefix
ns={'__name__':'in_memory_exact32_pit'};exec(compile(prefix,'exact32-ROM-RAM-builder','exec'),ns);ns['O']=N/'in-memory-preflight-no-files'
data=ns['run_common']('386');image=bytes(data['image']);base=ns['BASE'];main=ns['MAIN'];mail=ns['MAIL']
u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0,0x100000);u.mem_write(base,image)
gdt=bytes(8)+bytes.fromhex('ffff0000009acf00ffff00000092cf00');u.mem_write(0x8000,gdt);u.reg_write(UC_X86_REG_GDTR,(0,0x8000,len(gdt)-1,0));u.reg_write(UC_X86_REG_CR0,1);u.reg_write(UC_X86_REG_CS,8)
for r in [UC_X86_REG_DS,UC_X86_REG_ES,UC_X86_REG_SS,UC_X86_REG_FS,UC_X86_REG_GS]:u.reg_write(r,16)
reads=0

def inp(uc,port,size,user):
 global reads
 if port==0x42:reads+=1;return 0x9b if reads%2 else 0xff
 return 0

def out(*_):pass
u.hook_add(UC_HOOK_INSN,inp,None,1,0,UC_X86_INS_IN);u.hook_add(UC_HOOK_INSN,out,None,1,0,UC_X86_INS_OUT)
u.emu_start(main,mail,count=80_000_000)
header=bytes(u.mem_read(mail,32));assert header[:4]==b'CPT2' and header[16:32]==data['uid'];assert struct.unpack_from('<I',header,4)[0]==1
assert struct.unpack_from('<I',header,8)[0]==len(data['slots'])
# Execute the generated native control assertions against independent RAM fixture.
start=source.index('    for k,(name,old,new,alignment)',source.index("if raw[:4]"));end=source.index('    rows=',start)
controls=textwrap.dedent(source[start:end]);snaps=[]
ctx=dict(ns);ctx.update(struct=struct,read=lambda a,n:bytes(u.mem_read(a,n)),snapshots=snaps)
exec(compile(controls,'exact32-state-and-memory-control-assertions','exec'),ctx)
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_SHA256':hashlib.sha256(source.encode()).hexdigest(),
 'ROM_control_main_address':hex(main),'ROM_control_main_bytes':len(data['mc']),'certified_regions':data['regions'],'in_RAM_payload_SHA256':hashlib.sha256(image).hexdigest(),'run_UID':data['uid'].hex(),'controls':snaps,'passed':len(snaps),
 'slots_completed':len(data['slots']),'synthetic_IO_reads':reads,'no_real_PIT_measurements':True,'no_VM_or_image_or_RAM_dump_created':True,
 'separate_independent_alias_fault_controls':'Win32-compare-exact32-machine-controls.json','native_CPU_PIT_still_pending':True,'admitted':False}
p=N/'Win32-Pareto-PIT-in-memory-qualification-r2.json';assert not p.exists();p.write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps({'passed':len(snaps),'synthetic_slots':len(data['slots']),'VM_started':False,'timing_claim':False}))
