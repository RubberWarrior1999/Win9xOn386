"""Read the immutable linked executable, not an assumed current source tree."""
from pathlib import Path
import sys,json,hashlib,subprocess,datetime,struct,re
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(D/'xp486-cpuid/tools/python')]
import pefile,capstone as C
manifest=json.loads((N/'FLAGS-PIT-preparation.json').read_text());exe=Path(manifest['pinned_exe']);raw=exe.read_bytes()
assert hashlib.sha256(raw).hexdigest()==manifest['pinned_exe_sha256']
nm=D/'86box-ezra-local/deps/ucrt64/bin/nm.exe'
listing=subprocess.run([str(nm),'--defined-only',str(exe)],capture_output=True,check=True).stdout.decode()
symbols=[]
for line in listing.splitlines():
 fields=line.split()
 if len(fields)==3 and fields[2] in ['opLAHF','opSAHF']:symbols.append((int(fields[0],16),fields[2]))
assert len(symbols)==6
pe=pefile.PE(data=raw,fast_load=True);pe.parse_data_directories(directories=[3]);base=pe.OPTIONAL_HEADER.ImageBase
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_64);md.detail=True;rows=[]
for address,name in sorted(symbols):
 rva=address-base;functions=[r.struct for r in pe.DIRECTORY_ENTRY_EXCEPTION if r.struct.BeginAddress==rva];assert len(functions)==1
 begin,end=functions[0].BeginAddress,functions[0].EndAddress;body=pe.get_data(begin,end-begin)
 charges=[];prefetch_arguments=[]
 for i in md.disasm(body,address):
  if i.mnemonic=='sub' and len(i.operands)==2:
   a,b=i.operands
   if a.type==C.x86.X86_OP_MEM and a.size==4 and a.mem.disp==0x5c and b.type==C.x86.X86_OP_IMM and b.imm==3:
    charges.append({'VMA':hex(i.address),'RVA':hex(i.address-base),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str,
      'meaning':'non-overlapped CPU-state cycle budget subtracts3; CPU-state cycles field at5Ch'})
  if i.mnemonic=='mov' and len(i.operands)==2:
   a,b=i.operands
   if a.type==C.x86.X86_OP_REG and i.reg_name(a.reg)=='ecx' and b.type==C.x86.X86_OP_IMM and b.imm==3:
    prefetch_arguments.append({'VMA':hex(i.address),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str})
 assert len(charges)==1,(name,hex(address),charges)
 rows.append({'function':name,'VMA':hex(address),'RVA':hex(rva),'function_bytes':len(body),
   'function_SHA256':hashlib.sha256(body).hexdigest(),'cycle_charges':charges,
   'prefetch_argument3_sites':prefetch_arguments})
source=D/'86box-eisa-master-local/source/src/cpu/x86_ops_flag.h';s=source.read_text()
blocks={}
for name in ['opLAHF','opSAHF']:
 start=s.index(name+'(');end=s.index('\n}',start)+2;block=s[start:end]
 assert 'CLOCK_CYCLES(3)' in block
 blocks[name]={'current_source_function':block,'source_support_only_not_a_link_identity_proof':True}
build=json.loads((P/'r10e-admission/integration-round2/emulator-guid-bind/build.json').read_text());objects=[]
for item in build['link_inputs']:
 path=Path(item['path'])
 if path.name in ['386.obj','386_dynarec.obj','x86.c.obj']:
  with path.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
  objects.append({'path':str(path),'pinned_link_input_SHA256':item['sha256'],'current_SHA256':actual,'unchanged':actual==item['sha256']})
assert all(r['unchanged'] for r in objects)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pinned_executable_SHA256':hashlib.sha256(raw).hexdigest(),
 'all_linked_LAHF_SAHF_interpreter_copies':rows,'linked_CPU_objects':objects,
 'corroborating_current_source':{'path':str(source),'SHA256':hashlib.sha256(source.read_bytes()).hexdigest(),'functions':blocks},
 'resolved':'The pinned binary charges3 for LAHF and3 for SAHF on its non-overlapped CPU-budget path. The 80386 instruction-table pair totals5 (2+3), so the model pair6 explains the observed≈3 saving against the PUSHFD/POPFD pair9.',
 'caveats':['prefetch, memory and x87 overlap are separate model effects','no physical CPU measurement',
  'do not modify the pinned emulator to force agreement with an expected optimization result'],
 'emulator_or_Windows_or_ISO_modified':False}
(N/'FLAGS-model-cost-explanation.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'linked_interpreter_functions':len(rows),'LAHF_charge':3,'SAHF_charge':3,'pinned_CPU_objects_unchanged':len(objects),'binary_modified':False}))
