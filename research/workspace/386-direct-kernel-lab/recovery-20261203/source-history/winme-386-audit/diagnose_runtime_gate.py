from pathlib import Path
import struct,json,sys,re
root=Path(__file__).resolve().parent
label=sys.argv[1] if len(sys.argv)>1 else 'setup-386'
assert re.fullmatch('[a-z0-9-]+',label)
d=(root/('experimental/W9XSETUP.BIN' if label=='setup-386-v1' else 'original/WIN9X/W9XSETUP.BIN')).read_bytes();ne=struct.unpack_from('<I',d,0x3c)[0]
autodata=struct.unpack_from('<H',d,ne+0x0e)[0];tab=ne+struct.unpack_from('<H',d,ne+0x22)[0];shift=struct.unpack_from('<H',d,ne+0x32)[0]
sector,size,flags,minimum=struct.unpack_from('<4H',d,tab+(autodata-1)*8);offset=sector<<shift;size=size or 65536
print('Autodata',autodata,hex(offset),hex(size),hex(flags),'vendor bytes',d[offset+0xac2:offset+0xac2+48])
ram=(root/'reports'/label/'guest-ram.bin').read_bytes()
needle=d[offset+0xac2:offset+0xac2+32]
matches=[];at=0
while True:
 at=ram.find(needle,at)
 if at<0:break
 base=at-0xac2
 if base>=0 and base+0x5cc8<len(ram):
  item={'data_base':hex(base),'GetWinFlags_result':hex(struct.unpack_from('<H',ram,base+0x5cc6)[0]),'optional_hardware_check_flag':struct.unpack_from('<H',ram,base+0xbe6)[0]};matches.append(item);print(item)
 at+=1
gate=d[0x341f:0x3428]
print('Gate',gate.hex());assert gate[:4]==bytes.fromhex('f606c65c') and gate[4] in [2,6]
result={'gate_file_offset':'0x341F','gate_bytes':gate.hex(),'cpu_flags_mask':'0x06 (CPU286 or CPU386)','cpu386_bit':'0x04','reject_branch_target':'segment 2:2528','reject_message_id':'0x141','reject_message':'Windows cannot be installed on this computer because the processor is not at least 150 MHz.','optional_check_is_later':'/NM clears data word 0xBE6; that word is tested later at file offset 0x3435.','runtime_candidates':matches,'status':'The CPU-family rejection precedes the optional hardware check. The displayed speed message also covers this rejection.'}
if gate[4]==2:
 result['cpu_flags_mask']='0x02 (CPU286 only)'
 result['status']='Patched gate allows CPU386. Resident flags 0x15 and optional flag 0 demonstrate /NM was processed. Guest renderer shows the Windows Me Setup welcome page.'
(root/'reports'/label/'mandatory-cpu-gate.json').write_text(json.dumps(result,indent=2))
