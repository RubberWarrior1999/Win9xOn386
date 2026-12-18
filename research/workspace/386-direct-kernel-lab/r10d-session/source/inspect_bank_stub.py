"""Decode only actual handler trace windows and the bounded stock LE object."""
from resources import P,O
import sys,gzip,json,struct,hashlib
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import capstone as C
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
out=O/'bank-contract';out.mkdir(exist_ok=True);decoded=[]
for error in [4,5,7]:
 rows=[json.loads(s) for s in gzip.open(O/f'windows/fe-A3/PF-handler-error-{error}.jsonl.gz','rt')];trace=[]
 for r in rows:
  raw=struct.pack('<8I',*r[51:59]);i=next(md.disasm(raw,r[5],count=1),None);assert i
  trace.append({'EIP':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'CS':r[0],'CS_base':r[1],'CR2':hex(r[10]),'CR3':hex(r[11]),'GPR_EAX_ECX_EDX_EBX_ESP_EBP_ESI_EDI':r[22:30],'DS_base':hex(r[13]),'ES_base':hex(r[16]),'instruction_serial_low32':r[63]})
 decoded.append({'PF_error':error,'executed_path':trace})
 print('ERROR',error,'\n'+'\n'.join(x['EIP']+' '+x['instruction'] for x in trace),flush=True)
source=P/'full-audit/stock/98fe/WIN98_48/vflatd.vxd';raw=source.read_bytes();objectcode=raw[0x600:0x960]
static=[{'offset':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str} for i in md.disasm(objectcode,0)]
(out/'VFLATD-stock-object-disassembly.json').write_text(json.dumps({'source':str(source),'source_sha256':hashlib.sha256(raw).hexdigest(),'scope':'Bounded object1 linear disassembly; data may be present, not executable-evidence certification.','instructions':static},indent=2))
(out/'runtime-banked-handler-paths.json').write_text(json.dumps({'paths':decoded,'scope':'Actual executed instructions from first retained error4/5/7 handlers, stock FE-A3. Dynamic specialization, not proof of ownership of the packed VMM32 module.','source_module_owner_certified':False},indent=2))
