"""Read-only Win9x private-PDE context, anchored to entry event and live mailbox.

CR3 can be shared while the private PDE changes. Never write a page table.
"""
from pathlib import Path
import sys,struct,hashlib
N=Path(__file__).resolve().parents[2]/'system-night-20261210';sys.path.insert(0,str(N/'source'))
from system_profile_runtime import LinearReader,bind_parent as original_bind_parent
u32=lambda b,a=0:struct.unpack_from('<I',b,a)[0]
class ProcessContextReader(LinearReader):
 def __init__(self,backend,ram_bytes=32*1024*1024):
  super().__init__(backend,ram_bytes);self.context=None;self.minimum_entry_index=0;self.context_history=[]
 def drop_context(self,minimum_entry_index=0):
  self.context=None;self.minimum_entry_index=minimum_entry_index
 def _translate_context(self,cr3,va,context):
  if context is None or va>>22!=context['PDE_index']:return super().translate(cr3,va)
  assert cr3==context['CR3'] and cr3&4095==0 and 0<=va<=0xffffffff
  pd=cr3+4*(va>>22);pde=context['recorded_PDE'];current=u32(self.physical(pd,4))
  assert pde&1 and not pde&0x80
  pt=(pde&0xfffff000)+4*((va>>12)&1023);pte=u32(self.physical(pt,4))
  if not pte&1:raise ValueError(('context PTE absent',hex(va),hex(pte)))
  pa=(pte&0xfffff000)+(va&4095);assert pa<self.ram
  return pa,dict(linear=va,PDE_address=pd,PDE=pde,current_root_PDE=current,PTE_address=pt,PTE=pte,physical=pa,
    PDE_source='recorded own-process entry context; current physical PTE',context_event_index=context['event_index'])
 def _read_context(self,cr3,va,n,context):
  assert 0<n<=65536 and va+n<=0x100000000
  data=bytearray();walk=[]
  while n:
   pa,w=self._translate_context(cr3,va,context);take=min(n,4096-(va&4095));data.extend(self.physical(pa,take));w['bytes']=take;walk.append(w)
   va+=take;n-=take
  return bytes(data),walk
 def _check_anchors(self,context):
  identity,_=self._read_context(context['CR3'],context['identity_linear'],16,context)
  assert identity==context['UID'],'context identity changed/unreadable'
  pa,_=self._translate_context(context['CR3'],context['mailbox_linear'],context)
  assert pa==context['mailbox_physical'],'context mailbox mapping changed'
  live=self.physical(pa,4096)
  assert live[:8]==b'W9XPR10\0' and live[0x3c0:0x3d0]==context['UID']
  assert [u32(live,k*4) for k in [301,302,303]]==context['owner_fields'],'context owner changed'
  assert 1<=u32(live,12)<=16 and u32(live,28)!=0
 def translate(self,cr3,va):return self._translate_context(cr3,va,self.context)
 def read(self,cr3,va,n):
  if self.context is not None and va>>22==self.context['PDE_index']:self._check_anchors(self.context)
  return self._read_context(cr3,va,n,self.context)
 def select_parent(self,records,uid,mail_physical,mail_raw,build):
  assert mail_raw[0x3c0:0x3d0]==uid
  candidates={};rejected=[];pc=build['symbols']['_entry@0'];index=pc>>22
  for r in records:
   if r['id']!=31 or r['index']<self.minimum_entry_index:continue
   try:
    b=r['before'];cr3=r['cr3'];assert len(b)==64 and b[1]==0 and b[5]==pc and b[11]==cr3
    assert b[38]==(cr3&0xfffff000)+4*index
    pde=b[39];assert pde&1 and not pde&0x80
    assert all(build['symbols'][k]>>22==index for k in ['_identity','_S','_J'])
    context=dict(CR3=cr3&0xfffff000,PDE_index=index,recorded_PDE=pde,event_index=r['index'],
      identity_linear=build['symbols']['_identity'],mailbox_linear=build['symbols']['_S'],mailbox_physical=mail_physical,
      UID=uid,owner_fields=[u32(mail_raw,k*4) for k in [301,302,303]])
    self._check_anchors(context)
    actual,_=self._read_context(context['CR3'],build['symbols']['_S'],4096,context)
    assert actual==mail_raw,'paused mailbox bytes differ'
    code,_=self._read_context(context['CR3'],pc,32,context)
    captured=struct.pack('<8I',*b[51:59])
    context['entry_code_verified']=captured!=bytes([255])*32
    if context['entry_code_verified']:assert code==captured,'entry code differs from captured own-process bytes'
    # Repeated fault/retirement observations of one PDE frame are one context.
    key=(context['CR3'],pde&0xfffff000,index)
    if key not in candidates or context['entry_code_verified'] or not candidates[key]['entry_code_verified']:candidates[key]=context
   except (AssertionError,ValueError) as ex:rejected.append(dict(index=r.get('index'),reason=repr(ex)))
  assert len(candidates)==1,('private process context ambiguous or absent',len(candidates),rejected)
  selected=next(iter(candidates.values()))
  assert selected['entry_code_verified'],'No readable own-process entry-code witness'
  self.context=selected
  public={k:(v.hex() if isinstance(v,bytes) else v) for k,v in self.context.items()}
  public.update(rejected=rejected,not_a_page_residency_or_kernel_candidate_certificate=True)
  self.context_history.append(public);return public
def bind_parent_with_context(reader,records,uid,mail_physical,mail_raw,build):
 context=reader.select_parent(records,uid,mail_physical,mail_raw,build)
 result=original_bind_parent(reader,records,uid,mail_physical,mail_raw,build)
 result['private_PDE_context']=context;result['CR3_alone_is_not_a_process_identity']=True
 return result
