"""Read-only proof of the stock Win32 registration/gateway chain, not atomicity.

Keep the actual dynamic-code relocation observers: these operands are written
during initialization, and therefore are not free space or immutable constants.
"""
from pathlib import Path
import sys,json,struct,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(N/'source'),str(D/'xp486-cpuid/tools/python')]
import capstone as C
from le_readonly_v2 import LE,modules
MD=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);MD.detail=True

def matching(le,pat):
 hits=[]
 for o,b in le.buffers.items():
  at=b.find(pat)
  while at>=0:hits.append((o,at));at=b.find(pat,at+1)
 assert len(hits)==1,(pat.hex(),hits)
 return hits[0]

def insns(le,o,a,end):
 b=le.buffers[o];result=[]
 while a<end:
  if b[a:a+2]==b'\xcd\x20':
   svc=struct.unpack_from('<I',b,a+2)[0]
   result.append({'object':o,'offset':a,'bytes':b[a:a+6].hex(),'asm':'VxD '+hex(svc),
                  'service':svc,'fixups':[]});a+=6;continue
  i=next(MD.disasm(b[a:a+15],a),None);assert i
  refs=[r for k,r in le.fixups.items() if k[0]==o and a<=k[1]<a+i.size]
  result.append({'object':o,'offset':a,'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str,
                'fixups':refs});a+=i.size
 assert a==end
 return result

index=json.loads((N/'core-LE-qualified-index.json').read_text())
out=[]
for sysname in ['98fe','98se','me']:
 entry=next(r for r in index['qualified_modules'] if r['system']==sysname and r['name']=='VMM')
 meta=json.loads(Path(entry['path']).read_text());raw=Path(meta['source']).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==meta['source_sha256']
 le=LE(raw,dict(modules(raw))['VMM']);ddb=le.ddb_info();so,sa=ddb['service_table']
 allocator=le.target(so,sa+4*0x0c);register=le.target(so,sa+4*0x129)
 dispatch=matching(le,bytes.fromhex('668e5d348b75300f024534'))
 gateway=matching(le,bytes.fromhex('83ec04fc608bec8c5d3c8c45388c65408c6d44'))
 go,ga=gateway;gb=le.buffers[go];ge=ga+0x5d
 # This exact gateway's STI follows the private stack switch and precedes
 # either callback route. An interrupt gate's entry IF=0 is not its worker IF.
 gateway_code=insns(le,go,ga,ge)
 sti=[r for r in gateway_code if r['asm'].strip()=='sti'];assert len(sti)==1
 assert any(r['asm'].startswith('xchg dword ptr [edi + 0x4c], esp') for r in gateway_code)
 branch=next(r for r in gateway_code if r['asm'].startswith('jb '))
 assert sti[0]['offset']<branch['offset']
 indirect=[r for r in gateway_code if r['asm'].startswith(('mov edx, dword ptr [eax*4','jmp dword ptr [eax*4'))]
 assert len(indirect)==2 and all(len(r['fixups'])==1 for r in indirect)
 # Follow the actual instructions that observe/write those code operands.
 writes=[]
 for row in indirect:
  operand=tuple(row['fixups'][0]['source'])
  refs=[r for r in le.records if r['target']==operand and r['source']!=operand]
  assert len(refs)==1,(sysname,operand,refs)
  ref=refs[0];o,a=ref['source'];assert le.buffers[o][a-2:a]==bytes.fromhex('0115')
  writes.append({'protected_operand':operand,'width':4,'writer':(o,a-2),
                 'writer_bytes':le.at(o,a-2,6).hex(),'fixup':ref,
                 'reason':'initialization ADD patches callback-table displacement in executable code'})
 # Derive the initializer and global table pointer from the first writer.
 init_o,init_a=writes[0]['writer'];ib=le.buffers[init_o]
 assert ib[init_a-14:init_a-12]==bytes.fromhex('8915')
 tablecell=le.target(init_o,init_a-12);assert tablecell
 assert ib[init_a-8:init_a-6]==bytes.fromhex('8bfa')
 assert ib[init_a-6:init_a-4]==bytes.fromhex('81ea')
 assert le.target(init_o,init_a-4)==tablecell
 # allocator stores the function supplied in ESI into that same table.
 ao,aa=allocator;ab=le.buffers[ao]
 assert ab[aa:aa+1]==b'\x60'
 assert ab[aa+0x1b:aa+0x20]==bytes.fromhex('8937895704')
 allocator_table=le.target(ao,aa+0x17);assert allocator_table==tablecell
 # Win32 initialization passes exactly this dispatcher in ESI to allocator.
 refs=[r for r in le.records if r['target']==dispatch]
 registrations=[]
 for r in refs:
  o,a=r['source'];b=le.buffers[o]
  if b[a-1:a]==b'\xbe' and b[a+4:a+10]==bytes.fromhex('cd200c000100'):
   registrations.append({'object':o,'MOV_ESI_offset':a-1,'bytes':b[a-1:a+15].hex(),
                         'allocator_service':'0x0001000c','dispatcher':dispatch})
 assert len(registrations)==1
 do,da=dispatch;db=le.buffers[do];end=db.find(bytes.fromhex('ffe2'),da)+2
 assert end>da
 body=insns(le,do,da,end)
 assert not any(r['asm'].strip() in ['cli','sti','popfd','iretd'] or 'service' in r for r in body)
 providers=[r['target'] for row in body for r in row['fixups']]
 assert len(providers)==1
 out.append({'system':sysname,'source':meta['source'],'source_sha256':meta['source_sha256'],
  'Allocate_PM_Call_Back':allocator,'Register_Win32_Services':register,
  'Win32_dispatcher':dispatch,'Win32_registration':registrations,
  'callback_gateway':gateway,'gateway_code':gateway_code,
  'explicit_STI':sti[0],'callback_table_pointer_cell':tablecell,
  'dynamic_executable_operand_writers':writes,'dispatcher_body':body,
  'provider_table':providers[0],
  'closed':['actual stock PM callback allocation for the Win32 dispatcher',
    'callback gateway explicitly enables maskable interrupts after stack switch',
    'normal local Win32 dispatcher body does not clear IF',
    'two executable callback-dispatch operands have native initialization writers'],
  'not_closed':['all gateway entries and runtime descriptor/code identity',
    'VMM scheduling/preemption and reachable ISR/NMI writers',
    'fault recovery during argument copy or target/context access',
    'runtime path selection and invocation counts'],
  'atomicity_certified':False})
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'systems':out,
 'veto':'Do not infer IF=0 at Interlocked workers from interrupt-gate entry: the stock callback gateway has STI.',
 'protected_regions':sum((r['dynamic_executable_operand_writers'] for r in out),[]),
 'new_binary_admissions':0,'Windows_or_ISO_modified':False}
(N/'Win32-gateway-contract.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'systems':len(out),'STI_witnesses':len(out),'protected_operand_windows':len(result['protected_regions'])}))
