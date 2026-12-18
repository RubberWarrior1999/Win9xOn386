"""Static ownership evidence and actual trace binding, without modifying VFLATD."""
from common import *
import sys,struct
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import capstone as cap
md=cap.Cs(cap.CS_ARCH_X86,cap.CS_MODE_32);md.detail=True
rows=[]
for j in (1,2):
 b=zlib.decompress((O/f'vflatd/object-{j}.zlib').read_bytes());ins=[]
 for i in md.disasm(b,0):ins.append({'offset':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str})
 rows.append({'object':j,'bytes':len(b),'linear_instructions':ins,'scope':'Bounded linear decoding; data and VMM service inline DWORDs require rooted interpretation.'})
paths=json.loads((D/'bank-contract/runtime-banked-handler-paths.json').read_text())
write('vflatd/constructor-disassembly.json',{'objects':rows,'runtime_paths':paths,'scope':'Template/constructor map under review, no speculative rewrites.'})
for r in rows:
 print('OBJECT',r['object'])
 print('\n'.join(x['offset']+' '+x['bytes']+' '+x['instruction'] for x in r['linear_instructions']))
