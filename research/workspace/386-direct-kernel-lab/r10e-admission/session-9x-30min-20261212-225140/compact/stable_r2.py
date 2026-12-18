"""Restore the single SE byte store that can enter an additional page.
Use only after verified sites and initial control matrix exist."""
from init_controls import *
if __name__=='__main__':
 out=[]
 for x in json.loads((P/'r6/second-pass/bswap-caves/build.json').read_text()):
  r,p,q,m=derive(x,'stable')
  align=p.OPTIONAL_HEADER.SectionAlignment;assert 4096%align==0
  lifted=[k for k in m['checks'] if k['omitted'] and (int(k['entry'],16)+4)%align==0]
  assert [k['entry'] for k in lifted]==(['0x2efc'] if r['os']=='98se' else [])
  extra=None
  if lifted:
   w=lifted[0];addr=int(w['high']['rva'],16)
   old=trace(p,r['init'],r['old_init'])
   pred=next(i for i in old if i.mnemonic=='jmp' and dest(i)==addr)
   assert dest(one(q,pred.address))==addr+7
   z=bytearray(q.__data__)
   for pc,n in ((pred.address,5),(addr,7)):
    off=q.get_offset_from_rva(pc);z[off:off+n]=p.get_data(pc,n)
   struct.pack_into('<I',z,r['checksum_offset'],pefile.PE(data=z).generate_checksum())
   q=pefile.PE(data=z)
   assert q.verify_checksum()
   updated=trace(q,r['init'],r['old_init'])
   # Every surviving write executes at exactly the original EIP.
   w['omitted']=False;w.pop('without_invariant',None)
   m['new_insns']=len(updated)
   assert [(i.address,i.bytes) for i in updated if i.bytes[:2] in (b'\xc7\x83',b'\xc6\x83')]==[(i.address,i.bytes) for i in old if i.bytes[:2] in (b'\xc7\x83',b'\xc6\x83') and i.address not in [int(k['high']['rva'],16) for k in m['checks'] if k['omitted']]]
   extra=dict(original_jump=instr(pred),restored=instr(one(q,addr)),checks=compare(r,p,q,m))
  # Test every legal residue modulo page size for an image aligned to SectionAlignment.
  # The high byte must be on the page already written by the final byte of the dword.
  n=0
  for c in m['checks']:
   if not c['omitted']:continue
   a=int(c['entry'],16)
   for low in range(0,4096,align):
    assert (low+a+3)//4096==(low+a+4)//4096
    n+=1
  old=trace(p,r['init'],r['old_init']);new=trace(q,r['init'],r['old_init'])
  free=sorted(set(byte_map(old))-set(byte_map(new)))
  assert len(free)==7*sum(k['omitted'] for k in m['checks'])
  slots=[hex(free[i]) for i in range(0,len(free),7)]
  assert all(q.get_data(int(slot,16),7)==b'\x90'*7 for slot in slots)
  row=dict(os=r['os'],sha256_ram_only=sha(q.__data__),same_as_stable=not lifted,alignment=align,
   high_page_residue_checks=n,original=len(byte_map(old)),live=len(byte_map(new)),slots_of_seven=slots,conditional_saved=len(free),writes_omitted=len(slots),certified_free=0,
   controls=extra if extra else 'reuse identical stable in init-controls.json',not_admitted='Writable, coherent, private initialization, correct source byte, no competing writer, no alternate entry or observer still required.')
  print(r['os'],row['conditional_saved'],n,flush=True);out.append(row)
 (O/'stable-r2.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
