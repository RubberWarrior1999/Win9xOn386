"""Compare both COFF objects, retaining ABI field offsets and data bytes.

Only local branch/call displacement layout and explicit COFF relocations are
normalized. No field-offset, register, opcode, immediate or data relaxation.
"""
from pathlib import Path
import sys,json,struct,hashlib,bisect,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import capstone as C
MD=C.Cs(C.CS_ARCH_X86,C.CS_MODE_64);MD.detail=True;X=C.x86
class COFF:
 def __init__(self,path):
  self.path=path;self.raw=path.read_bytes();b=self.raw
  machine,n,stamp,sympos,nsym,opt,flags=struct.unpack_from('<HHIIIHH',b);assert machine==0x8664 and opt==0
  strings=b[sympos+18*nsym:];self.sections=[];self.symbols={};self.functions={}
  def string(at):return strings[at:strings.index(b'\0',at)].decode()
  def name(raw):return string(struct.unpack_from('<I',raw,4)[0]) if raw[:4]==bytes(4) else raw.rstrip(b'\0').decode()
  for j in range(n):
   raw,vsize,va,size,ptr,rp,lp,nr,nl,fl=struct.unpack_from('<8s6I2HI',b,20+40*j)
   nm=string(int(raw[1:].rstrip(b'\0'))) if raw[:1]==b'/' else raw.rstrip(b'\0').decode()
   self.sections.append({'name':nm,'data':b[ptr:ptr+size] if ptr else b'','size':size,'reloc_ptr':rp,'nreloc':nr,'relocs':[],'flags':fl})
  j=0
  while j<nsym:
   raw,val,section,typ,storage,aux=struct.unpack_from('<8sIhHBB',b,sympos+18*j);nm=name(raw)
   self.symbols[j]={'name':nm,'value':val,'section':section,'type':typ,'storage':storage}
   if typ&0x20 and section>0:
    assert self.sections[section-1]['name']=='.text';self.functions[nm]=val
   j+=1+aux
  for sec in self.sections:
   for j in range(sec['nreloc']):
    at,symbol,typ=struct.unpack_from('<IIH',b,sec['reloc_ptr']+10*j)
    target=self.symbols[symbol];width=8 if typ==1 else 4 if 2<=typ<=9 else None
    assert width,(sec['name'],typ)
    sec['relocs'].append({'offset':at,'type':typ,'symbol':target['name'],'width':width,
      'addend':sec['data'][at:at+width].hex()})
  text=next(s for s in self.sections if s['name']=='.text');self.text=text
  self.starts=sorted(set(self.functions.values()));self.aliases={a:sorted(n for n,v in self.functions.items() if v==a) for a in self.starts}
 def target(self,a):
  j=bisect.bisect_right(self.starts,a)-1
  assert j>=0,(self.path,a)
  base=self.starts[j];return self.aliases[base],a-base
 def normalized_functions(self):
  out={}
  for j,start in enumerate(self.starts):
   end=self.starts[j+1] if j+1<len(self.starts) else len(self.text['data']);body=self.text['data'][start:end]
   seq=[];covered=0
   for i in MD.disasm(body,start):
    covered+=i.size;raw=bytearray(i.bytes);relocs=[];branch=None
    for r in self.text['relocs']:
     if i.address<=r['offset']<i.address+i.size:
      k=r['offset']-i.address;assert k+r['width']<=i.size
      raw[k:k+r['width']]=bytes(r['width']);relocs.append({**r,'offset':k})
    if (i.group(C.CS_GRP_JUMP) or i.group(C.CS_GRP_CALL)) and i.operands and i.operands[0].type==X.X86_OP_IMM and not relocs:
     branch=self.target(i.operands[0].imm);raw[i.imm_offset:i.imm_offset+i.imm_size]=bytes(i.imm_size)
    seq.append({'offset':i.address-start,'bytes':raw.hex(),'relocations':relocs,'direct_branch':branch})
   assert covered==len(body),('decode did not cover complete text function',self.aliases[start],covered,len(body))
   out['|'.join(self.aliases[start])]=seq
  return out
old=COFF(P/'r10e-admission/integration-round2/emulator-guid-bind/automation.obj')
new=COFF(N/'emulator-use32-counters/automation.obj');a=old.normalized_functions();b=new.normalized_functions()
assert a.keys()==b.keys(),('function inventory changed',set(a)^set(b))
changed=[k for k in a if a[k]!=b[k]]
assert changed==['w9p_tick'],('unexpected host function semantic/ABI differences',changed)
other_sections=[]
for x,y in zip(old.sections,new.sections):
 assert x['name']==y['name']
 if x['name'] in ['.text','.xdata','.pdata']:continue
 assert x['size']==y['size'] and x['data']==y['data'],('noncode section changed',x['name'])
 assert x['relocs']==y['relocs'],('noncode relocation changed',x['name'])
 other_sections.append({'name':x['name'],'bytes':x['size'],'SHA256':hashlib.sha256(x['data']).hexdigest()})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'old_object_SHA256':hashlib.sha256(old.raw).hexdigest(),
 'new_object_SHA256':hashlib.sha256(new.raw).hexdigest(),'functions_checked':len(a),'changed_function':changed,
 'all_other_functions_instruction_bytes_and_ABI_offsets_equal_modulo_explicit_relocations_and_branch_layout':True,
 'other_sections_identical':other_sections,'unwind_sections_require_link_validation':True,
 'new_counter_function_requires_native_unit_controls':True,'guest_or_CPU_object_modified':False}
(N/'observer-USE32-COFF-qualification.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'functions':len(a),'only_changed':changed,'data_sections_equal':len(other_sections)}))
