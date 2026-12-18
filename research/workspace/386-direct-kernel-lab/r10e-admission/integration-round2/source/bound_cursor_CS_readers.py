"""Exhaustive finite bit domains for two cursor CS readers, not a global alias proof."""
from pathlib import Path
import sys,struct,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();sg=parse(raw)['segments'][0];b=raw[sg['file_start']:sg['file_start']+sg['file_body_size']];changed=set(range(0x9c1,0x9dc));rows=[];conflicts=[];legal=[]
for bits in range(256):
 for flag in [0,0x40]:
  index=((bits+((flag&0x40)>>4))&255)>>1;at=0xdfa+index;base=struct.unpack_from('<H',b,at)[0]
  for nibble in range(16):
   target=(base+4*nibble)&65535;overlap=bool({(target+j)&65535 for j in range(4)}&changed)
   row={'bits':bits,'flag':flag,'table_index':index,'base':hex(base),'nibble':nibble,'target':hex(target)}
   if base and overlap:
    conflicts.append(row)
    if bits in[1,4,8,16,24,32]:legal.append(row)
out={'UTC':now(),'source_sha256':hashlib.sha256(raw).hexdigest(),'read_DA7_addresses':['0xdfa','0xe7a'],'DA7_never_reads_candidate_given_initialized_bits_byte':True,'domain':'Data55 word came from MOVZX AX,byte ES:[SI+9] and was not changed by another writer; flag input arbitrary byte. BX after ADD BL/SHR remains0..127.','DCB_offset_domain':'DH=0; AND BL,F0/SHR BL,2 gives0,4,...60; base from CS table; word wrapping modeled','DCB_conflicts_all_8bit_depths':conflicts,'DCB_conflicts_standard_depths':legal,'standard_depths':[1,4,8,16,24,32],'does_not_close_external_alias_copies_or_callbacks':True,'admission':False}
write('integration-round2/DIBENG-CS-reader-bounds.json',out)
print(json.dumps(out,indent=2),flush=True)
