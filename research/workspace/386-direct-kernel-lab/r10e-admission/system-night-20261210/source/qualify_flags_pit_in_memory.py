"""Execute the generated ROM workload functionally in Unicorn, without a VM,
floppy image or timing claim. I/O is synthetic. Native PIT remains separate.
"""
from pathlib import Path
import sys,json,struct,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python')]
from unicorn import *
from unicorn.x86_const import *
source=(N/'source/generated_flags_pit.py').read_text()
end=source.index(" (case/'memory-map.json').write_text")
prefix=source[:end].replace('case.mkdir(parents=True);','')+' return locals()\n'
assert 'vm.launch(' not in prefix and 'subprocess.Popen' not in prefix
ns={'__name__':'in_memory_flags_pit'};exec(compile(prefix,'bounded-functional-ROM-builder','exec'),ns)
ns['O']=N/'in-memory-preflight-no-files'
data=ns['run_common']('386');image=bytes(data['image']);base=ns['BASE'];main=ns['MAIN'];mail=ns['MAIL']
u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0,0x100000)
u.mem_write(base,image)
gdt=bytes(8)+bytes.fromhex('ffff0000009acf00ffff00000092cf00')
u.mem_write(0x8000,gdt);u.reg_write(UC_X86_REG_GDTR,(0,0x8000,len(gdt)-1,0))
u.reg_write(UC_X86_REG_CR0,1);u.reg_write(UC_X86_REG_CS,8)
for r in [UC_X86_REG_DS,UC_X86_REG_ES,UC_X86_REG_SS,UC_X86_REG_FS,UC_X86_REG_GS]:u.reg_write(r,16)
reads=0
def inp(uc,port,size,user):
 global reads
 if port==0x42:
  reads+=1;return 0x9b if reads%2 else 0xff
 return 0
def out(uc,port,size,value,user):pass
u.hook_add(UC_HOOK_INSN,inp,None,1,0,UC_X86_INS_IN)
u.hook_add(UC_HOOK_INSN,out,None,1,0,UC_X86_INS_OUT)
u.emu_start(main,mail,count=30_000_000)
header=bytes(u.mem_read(mail,32));assert header[:4]==b'CPT2' and header[16:32]==data['uid']
assert struct.unpack_from('<I',header,4)[0]==1
assert struct.unpack_from('<I',header,8)[0]==len(data['slots'])
contracts={t['name']:t for t in json.loads((N/'FLAGS-contract-matrix.json').read_text())['machine_tests']}
controls=[]
for k,(name,old,new,alignment) in enumerate(ns['PAIRS']):
 snaps=[struct.unpack('<9I',bytes(u.mem_read(mail+0x3000+(k*2+v)*64,36))) for v in [0,1]]
 amask=0xffffffff if name=='AA_SAVE32' else int(contracts[name]['EAX_live_mask'],16)
 fmask=0xcd5 if name=='AA_SAVE32' else int(contracts[name]['arithmetic_flags_live_mask'],16)
 assert snaps[0][:7]==snaps[1][:7] and ((snaps[0][7]^snaps[1][7])&amask)==0
 assert ((snaps[0][8]^snaps[1][8])&(fmask|0x600))==0
 expected=(0x82003,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0xcdab6824,0x1357ffff,0x89abcdef)
 assert snaps[0][:8]==expected,(name,snaps[0],expected)
 new_eax=0x89abd7ef if name=='LAHF_AH_and_OF_dead' else 0x89abcdef
 assert snaps[1][:8]==expected[:-1]+(new_eax,),(name,snaps[1])
 controls.append({'case':name,'snapshots':snaps,'passed':True})
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'run_ID':data['uid'].hex(),
 'generated_source_sha256':hashlib.sha256((N/'source/generated_flags_pit.py').read_bytes()).hexdigest(),
 'in_memory_payload_sha256':hashlib.sha256(image).hexdigest(),'slots_completed':len(data['slots']),
 'synthetic_IO_reads':reads,'controls':controls,'functional_workload_passed':True,
 'timing_values_are_synthetic_and_not_measurements':True,'VM_or_floppy_image_created':False,
 'Windows_or_ISO_modified':False}
(N/'FLAGS-PIT-in-memory-qualification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print('Functional ROM preflight passed:',len(controls),'controls;',len(data['slots']),'completed slots. No timing claim.')
