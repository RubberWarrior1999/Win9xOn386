"""1B5h service: stop at first case, never run cache instructions. No VxDCall impersonation."""
from guards import *
def first(s):
 r=json.loads((A/(s+'-services.json')).read_bytes());t=r['table']
 s1=json.loads((A/(s+'-callers.json')).read_bytes())
 o=t['object'];p=t['pc'];b=bytes.fromhex(t['hex'])
 machine=Uc(UC_ARCH_X86,UC_MODE_32);machine.mem_map(addr(o,0),0x40000)
 machine.mem_map(0x300000,0x20000);machine.mem_write(addr(o,p),b)
 for f,ty,dest in t['fixes']:
  assert ty in (7,8)
  machine.mem_write(addr(o,f),u32(addr(*dest) if ty==7 else addr(*dest)-addr(o,f)-4))
 direct=s=='98se';tbl=0x4a32 if s=='98fe' else 0xe58
 invalid={'98fe':0x4975,'98se':None,'me':0xe52}[s]
 if not direct:
  limit=7 if s=='98fe' else 16;slots=dict()
  for j in range(limit):
   f=next((f for f in t['fixes'] if f[0]==tbl+4*j and f[1]==7),None)
   assert f and f[2][0]==o
   slots[j]=f[2][1]
  targets=set(slots.values())|{invalid}
 else:
  slots={0:0x49b3,1:0x49e5,2:0x49ef,3:0x49f9,4:0x4a0e,5:0x4a4a,6:0x4a6e,0xffffffff:0x4a72}
  targets=set(slots.values())|{0x4987,0x49a9}
 suspects=[k for k in range(len(b)) if b[k:k+2]==b'\x0f\x09']
 assert len(suspects)==2 and slots[0]+5==p+suspects[0] and b[slots[0]-p]==0xe8
 assert s1['before_call']['hex'].startswith('a1') and s1['before_call']['hex'][10:18]=='0f22d8c3'
 def stop(uc,ip,n,_):
  if ip-addr(o,0) in targets:uc.emu_stop()
 machine.hook_add(UC_HOOK_CODE,stop)
 results=[]
 for arg in list(range(18))+[0x80,0x10000,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]:
  machine.reg_write(UC_X86_REG_ESP,sp);machine.mem_write(sp,u32(ret)+u32(arg))
  machine.emu_start(addr(o,p),ret,count=36)
  target=machine.reg_read(UC_X86_REG_EIP)-addr(o,0)
  assert target in targets
  if arg in slots:assert slots[arg]==target
  elif direct:assert target in (0x4987,0x49a9)
  else:assert target==invalid
  assert (arg==0)==(target==slots[0])
  results.append([hex(arg),hex(target)])
 calls=[]
 for w in s1['pre']:
  bb=bytes.fromhex(w['hex']);assert bb[34]==0x6a and bb[36:42]==bytes.fromhex('cd20b5010100')
  arg=bb[35];assert arg in [5,13] and slots[arg]!=slots[0]
  calls.append({'obj':w['object'],'candidate_call':hex(w['pc']+36),'push':arg,'selected_case':hex(slots[arg]),'evidence':'static PUSH imm8 followed by service, not dynamic count'})
 return {'system':s,'DDB_ordinal':'1B5','entry':[o,hex(p)],'dispatch':'direct comparisons' if direct else 'bounded table via type7 fixups','case_zero':hex(slots[0]),'WBINVD_pair_if_first_helper_returns_and_loop_completes':[hex(p+k) for k in suspects],'controls':results,'literal_callers':calls,'INVLPG_raw':r['special_raw']['0f0139'],'candidate_rel32_call_or_jmp_INVLPG':r['rel32_possible_to_invlpg'],'scope':'entry through dispatch only. No reaching-zero proof nor exclusion. Case 5/13 cannot be used to infer a 386 WBINVD failure.'}
if __name__=='__main__':
 for s in ['98fe','98se','me']:
  evidence=first(s);save(s+'-dispatch.json',evidence);print(s,len(evidence['controls']),evidence['WBINVD_pair_if_first_helper_returns_and_loop_completes'])

