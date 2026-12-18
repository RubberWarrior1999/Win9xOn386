"""Execute only the original 31-byte USE16 capability slice, projecting explicit ID behavior."""
from guards import *
from unicorn import UC_MODE_16
def verify(s):
 e=json.loads((A/(s+'-producer.json')).read_bytes())
 assert e['overlap_byte_count']==0 and not e['decoded_cpuid'] and all(e['paths'].values())
 a=int(e['probe'],16);b=bytes.fromhex(e['probe_hex']);n=len(b);assert n==31
 field=int(e['field_DS'],16)
 uc=Uc(UC_ARCH_X86,UC_MODE_16);uc.mem_map(0,0x10000)
 uc.mem_write(a,b)
 uc.reg_write(UC_X86_REG_DS,0x200);uc.reg_write(UC_X86_REG_SS,0x500)
 write=uc.mem_write;rd=uc.reg_read;wr=uc.reg_write
 def hook(uc,at,n,_):
  path.append(at-a)
  if at==a+17: # second PUSHFD starts just after POPFD
   assert b[17:19]==b'\x66\x9c'
   observed=rd(UC_X86_REG_ECX)^delta
   wr(UC_X86_REG_EFLAGS,observed)
 uc.hook_add(UC_HOOK_CODE,hook)
 events=collections.Counter();samples=[]
 for delta in [0,0x200000,1,0x40]:
  for bitmask in [0,1,0xf,0x10,0x8000,0xffef,0xffff]:
   for flags in [2,3,0x202,0xa47,0xe47]:
    write(0x2000+field-2,b'AB'+struct.pack('<H',bitmask)+b'CD')
    wr(UC_X86_REG_ESP,0x2000);wr(UC_X86_REG_EFLAGS,flags)
    path=[];uc.emu_start(a,a+n,count=30)
    assert rd(UC_X86_REG_EIP)==a+n and rd(UC_X86_REG_ESP)==0x2000
    assert rd(UC_X86_REG_EAX)==delta and (26 in path)==bool(delta)
    expected=bitmask|(16 if delta else 0)
    assert bytes(uc.mem_read(0x2000+field-2,6))==b'AB'+struct.pack('<H',expected)+b'CD'
    events[hex(delta)]+=1
    if flags==2 and bitmask in (0,16):samples.append(dict(input=hex(bitmask),difference=hex(delta),output=hex(expected),path=path.copy()))
 # Verify decoded direct writes to the word: only OR 0x10 changes bit 4, no clearing operation.
 masks=[];raw=Path(e['prefix_source']).read_bytes()
 for pc,text,iswrite in e['direct_accesses']:
  if not iswrite:continue
  p=int(pc,16);i=next(md[16].disasm(raw[p:p+15],p))
  assert render(i)==text
  if i.operands[0].mem.disp!=field:continue
  assert i.mnemonic in ('or','and') and i.operands[1].type==x.X86_OP_IMM and i.operands[0].size==2
  val=i.operands[1].imm&0xffff;masks.append([pc,i.mnemonic,hex(val)])
  if i.mnemonic=='and':assert val&16
  elif val&16:assert p==a+26
 assert [k for k in masks if k[1:] == ['or','0x10']]==[[hex(a+26),'or','0x10']]
 return dict(system=s,tests=sum(events.values()),mode=16,counts=dict(events),samples=samples,direct_16bit_writes=masks,limits='Second PUSHFD input synthetic. No native check of ID capability, interrupts, mapping aliases, indirect writes or segment transitions.')
if __name__=='__main__':
 for s in ['98fe','98se','me']:
  z=verify(s);save(s+'-realmode.json',z);print(s,z['tests'])

