"""Read only, no imports of any constructor. Helpers rooted in current evidence directory."""
from pathlib import Path
import hashlib,json,sys,collections,struct
A=Path(__file__).resolve().parent
E=A.parents[1];P=E.parent;D=P.parent;N=E/'system-night-20261210'
sys.path[:0]=[str(D/'xp486-cpuid/tools/python'),str(N/'source')]
import capstone as c
from le_readonly_v3 import LE,modules
x=c.x86
md={w:c.Cs(c.CS_ARCH_X86,m) for w,m in [(16,c.CS_MODE_16),(32,c.CS_MODE_32)]}
for decoder in md.values(): decoder.detail=True
sha=lambda b:hashlib.sha256(b).hexdigest()
idx=json.loads((N/'core-LE-v3-qualified-index-r2.json').read_bytes())['qualified_modules']
def save(name,obj):
 p=A/name
 b=json.dumps(obj,ensure_ascii=False,indent=1).encode('utf8')
 if p.exists(): assert p.read_bytes()==b,(name,'preserve previous output')
 else:p.write_bytes(b)
def inputs(t):
 b=Path(t['path']).read_bytes();assert sha(b)==t['sha256']
 r=json.loads(b)
 raw=Path(r['source']).read_bytes();assert sha(raw)==r['source_sha256']
 return r,raw
def load(t):
 r,raw=inputs(t)
 le=LE(raw,dict(modules(raw)).get('VMM'))
 assert le.objects==r['objects']
 return r,le
def render(i):return (i.mnemonic+' '+i.op_str).strip()
def show(le,o,pc,n=48,w=None):
 if not w:w=32 if le.objects[o-1]['flags']&0x2000 else 16
 for i in md[w].disasm(le.buffers[o][pc:pc+n],pc):
  fix=[(a,le.target(o,a)) for a in range(i.address,i.address+i.size) if (o,a) in le.fixups]
  print(f'{o}:{i.address:05X}',i.bytes.hex(),render(i),fix if fix else '')
if __name__=='__main__':
 for t in idx:
  if t['name']=='VMM':
   r,le=load(t);o=le.u(0x18);pc=le.u(0x1c)
   print(t['system'],o,hex(pc));show(le,o,pc,96)

