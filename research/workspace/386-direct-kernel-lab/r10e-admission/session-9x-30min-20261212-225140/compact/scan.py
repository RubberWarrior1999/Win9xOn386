"""In-memory 386 BSWAP fallbacks, R6e extracted payloads. Never writes a PE."""
from pathlib import Path
import sys,struct,json,hashlib
O=Path(__file__).resolve().parent
P=O.parents[2]
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
import capstone as C, pefile, z3 as Z
D=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);D.detail=True
def sha(b):return hashlib.sha256(b).hexdigest()
def mov(r):return struct.pack('<I',r&0xffffffff)
def jmp(a,b):return b'\xe9'+mov(b-a-5)
def one(p,a):return next(D.disasm(p.get_data(a,15),a))
def dest(i):
 assert i.mnemonic=='jmp' and i.operands[0].type==C.x86.X86_OP_IMM
 return i.operands[0].imm
def prove(old,via,new):
 b=Z.BitVec('image_base',32)
 oldd=struct.unpack('<i',old.bytes[1:])[0]
 viad=int.from_bytes(via.bytes[1:],'little',signed=True)
 newd=int.from_bytes(new[1:],'little',signed=True)
 s=Z.Solver()
 a=b+old.address+5+oldd
 c=b+old.address+5+newd
 s.add(Z.Or(a!=b+via.address,a+via.size+viad!=c,c!=b+dest(via)))
 assert s.check()==Z.unsat
 return 'unsat'
def analyze(x):
 os=x['system'];path=P/'r6/iso-payload-R6e'/os/'files/1394bus.sys'
 data=path.read_bytes()
 assert sha(data)==x['sha256']
 pe=pefile.PE(data=data)
 assert pe.FILE_HEADER.Machine==0x14c and pe.OPTIONAL_HEADER.Magic==0x10b
 base=pe.OPTIONAL_HEADER.ImageBase
 rel={e.rva for bl in pe.DIRECTORY_ENTRY_BASERELOC for e in bl.entries if e.type}
 assert all(e.type in {0,3} for bl in pe.DIRECTORY_ENTRY_BASERELOC for e in bl.entries)
 exports={s.address for s in pe.DIRECTORY_ENTRY_EXPORT.symbols}
 edits=[]; sites=[]; alt=bytearray(data)
 def add(kind,j,via,entry):
  a=j.address;t=dest(via)
  assert dest(j)==via.address and j.size==5 and via.size in (2,5)
  assert all(pe.get_section_by_rva(v).Characteristics & 0x20000000 for v in [a,t,entry,via.address])
  assert not any(a-3<=r<a+5 for r in rel) and not any(a<=r<a+5 for r in exports)
  z=jmp(a,t)
  assert dest(next(D.disasm(z,a)))==t
  f=pe.get_offset_from_rva(a)
  assert bytes(alt[f:f+5])==j.bytes
  alt[f:f+5]=z
  edits.append(dict(kind=kind,site=entry,jump=a,offset=f,old=j.bytes.hex(),new=z.hex(),via=via.address,via_hex=via.bytes.hex(),target=t,
   mod32_base_proof=prove(j,via,z),page_aligned_image_same_via_target_page=via.address>>12==(via.address+via.size-1)>>12==t>>12,
   source_operand_overlap_HIGHLOW=False,source_export=False,fetch_bytes_skipped=via.size))
 for r in x['sites']:
  a=r['entry_rva'];b=r['resume_rva'];f=r['fallback_rva']
  assert pe.get_data(a,5).hex()==r['old_entry_hex'] and bytes.fromhex(r['replacement_entry_hex'])==jmp(a,f)
  assert pe.get_data(r['native_rva'],10).hex()==r['native_hex']
  assert pe.get_data(f,12).hex()==r['original_span'][:6]+'9c86e0c1c01086e09d'
  j=one(pe,f+12);assert dest(j)==b
  v=one(pe,b)
  isjump=v.mnemonic=='jmp' and v.operands[0].type==C.x86.X86_OP_IMM
  if isjump:add('tail',j,v,a)
  chain=None
  for k in range(5,11):
   if pe.get_data(a-k,1)!=b'\xe9':continue
   g=dest(one(pe,a-k))
   if pe.get_data(g,2)!=b'\x9c\x60':continue
   if pe.get_data(g+92,1)!=b'\xe9':continue
   h=dest(one(pe,g+92));u=pe.get_data(h,14)
   if u.hex()!='9c86e0c1c01086e09d03c689450c':continue
   j1=one(pe,h+14)
   if dest(j1)!=a:continue
   chain=dict(start=a-k,guard=g,helper=h,second=a,old_386_entry=r['replacement_entry_hex'],first_guard_bytes=pe.get_data(g,97).hex())
   add('link',j1,next(D.disasm(bytes.fromhex(r['replacement_entry_hex']),a)),a-k)
   break
  sites.append(dict(entry=a,guard=r['guard_rva'],native=r['native_rva'],fallback=f,resume=b,post=v.mnemonic+' '+v.op_str,
    final=dest(v) if isjump else b,original_span=r['original_span'],new_entry=r['replacement_entry_hex'],chain=chain,
    inline_capacity_bytes=b-a,body_preserving_stack_and_flags_bytes=12,deficit_bytes=12-(b-a)))
 p2=pefile.PE(data=alt)
 ck=pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum')
 struct.pack_into('<I',alt,ck,p2.generate_checksum())
 p2=pefile.PE(data=alt)
 assert p2.verify_checksum() and len(data)==len(alt)
 assert all(pe.get_data(r['native_rva'],10)==p2.get_data(r['native_rva'],10) for r in x['sites'])
 changed={i for i,(a,b) in enumerate(zip(data,alt)) if a!=b}
 assert changed <= set(range(ck,ck+4)).union(*(set(range(e['offset']+1,e['offset']+5)) for e in edits))
 info=dict(os=os,source=str(path),sha256=sha(data),sha256_ram_only_research_variant=sha(alt),size=len(data),changed_bytes_including_checksum=len(changed),
   checksum_offset=ck,reloc_count=len(rel),export_count=len(exports),init=x['init_rva'],old_init=x['original_init_rva'],sites=sites,edits=edits,
   edges=len(edits),dynamic_instruction_bytes_skipped_if_once_each=sum(e['fetch_bytes_skipped'] for e in edits),space_released=0,admit=False,
   constraints='Known dispatch and PE structure only. No global indirect/byte-observer exclusion, lifetime, fetch/recovery guarantee or device frequency. Native and unselected guard entry bytes unchanged.')
 return info,pe,p2
def models():
 for x in json.loads((P/'r6/second-pass/bswap-caves/build.json').read_text()):yield analyze(x)
if __name__=='__main__':
 out=[]
 for r,_,_ in models():
  print(r['os'],len(r['sites']),len(r['edits']),r['dynamic_instruction_bytes_skipped_if_once_each'],r['changed_bytes_including_checksum'])
  out.append(r)
 (O/'sites.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
