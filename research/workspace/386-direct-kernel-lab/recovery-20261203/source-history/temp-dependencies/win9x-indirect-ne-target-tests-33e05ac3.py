from pathlib import Path
import collections,json,struct,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'indirect-review';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
import capstone,unicorn
from unicorn.x86_const import *
inventory=json.loads((P/'full-audit/instruction-candidates.json').read_text());reports=json.loads((O/'NE-indirect.json').read_text());tests=[];counts=collections.Counter()
for row in reports:
 system=row['system']
 if counts[system]>=3:continue
 raw=Path(row['source']).read_bytes();h=int.from_bytes(raw[60:64],'little');u16=lambda n:struct.unpack_from('<H',raw,h+n)[0];segments={};fields=[]
 for seg in range(1,u16(0x1c)+1):
  off,size,fl,alloc=struct.unpack_from('<4H',raw,h+u16(0x22)+(seg-1)*8);off<<=u16(0x32);size=size or 65536
  if not off:continue
  buf=raw[off:off+size];segments[seg]=(buf,fl)
  if fl&0x100:
   n=struct.unpack_from('<H',raw,off+size)[0]
   for k in range(n):
    typ,flags,src,target,ofs=struct.unpack_from('<BBHHH',raw,off+size+2+k*8);walked=set()
    while src!=65535 and src<len(buf)and src not in walked:
     walked.add(src);fields.append((seg,src,typ&0x7f,flags,target,ofs))
     if flags&4 or src+2>len(buf):break
     src=struct.unpack_from('<H',buf,src)[0]
 for seg,src,typ,flags,target,ofs in fields:
  if counts[system]>=3:break
  if typ!=2 or flags&3 or target&255==255 or src<3:continue
  targetseg=target&255
  if targetseg not in segments:continue
  buf,fl=segments[seg];dst,df=segments[targetseg]
  if fl&0x2009 or df&0x2009 or buf[src-3]not in [0x9a,0xea]:continue
  if any(s==seg and a==src-2 for s,a,*_ in fields):continue
  offset=int.from_bytes(buf[src-2:src],'little');at=src-3
  if not 0<offset<len(dst)or offset==at:continue
  if not any(t['segment']==seg and int(t['offset'],0)==at for t in row['indirect_transfers']):continue
  # Real-mode segmentation fixture checks the far instruction's offset
  # independently of the static reader. Only its selector field is fixed.
  uc=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_16);uc.mem_map(0x10000,65536);uc.mem_write(0x10000,buf);targetsel=0x1000 if seg==targetseg else 0x2000
  if targetsel!=0x1000:uc.mem_map(0x20000,65536);uc.mem_write(0x20000,dst)
  uc.mem_map(0x30000,65536);uc.mem_write(0x10000+src,struct.pack('<H',targetsel));uc.reg_write(UC_X86_REG_CS,0x1000);uc.reg_write(UC_X86_REG_SS,0x3000);uc.reg_write(UC_X86_REG_SP,0x8000);uc.reg_write(UC_X86_REG_EFLAGS,0x202)
  uc.emu_start(0x10000+at,0xfffff,count=1)
  assert uc.reg_read(UC_X86_REG_CS)==targetsel and uc.reg_read(UC_X86_REG_IP)==offset
  assert uc.reg_read(UC_X86_REG_SP)==0x8000-(4 if buf[at]==0x9a else 0)
  tests.append({'system':system,'file':row['file'],'source_sha256':row['sha256'],'source_segment':seg,'source_offset':hex(at),'selector_fixup_offset':hex(src),'target_NE_segment':targetseg,'preserved_instruction_offset':hex(offset),'static_fixup_target_offset_field':hex(ofs),'observed_IP':hex(uc.reg_read(UC_X86_REG_IP)),'scope':'Actual far instruction in an isolated real-mode segmentation fixture, fixing selector only. This validates offset preservation, not a full protected-mode NE load.'});counts[system]+=1
assert all(counts[s]==3 for s in ['98fe','98se','me']),counts
result={'tests':tests,'passed':len(tests),'correction':'Selector-only fixups replace the selector but preserve the adjacent instruction/pointer offset. They must not redirect every call to segment offset zero.','Windows_files_changed':0}
(O/'NE-selector-tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({'passed':len(tests),'systems':dict(counts)},indent=2))
