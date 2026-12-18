"""In-memory adversarial fixtures for the new read-only filesystem auditor."""
from pathlib import Path
import sys,io,struct,json,datetime
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from fat16_integrity import audit,checksum
start=63;spf=17;nr=512;clusters=4096;total=1+2*spf+32+clusters;size=(start+total)*512
raw=bytearray(size);raw[510:512]=b'\x55\xaa';raw[450]=6;struct.pack_into('<II',raw,454,start,total)
bp=start*512;raw[bp+510:bp+512]=b'\x55\xaa';struct.pack_into('<H',raw,bp+11,512);raw[bp+13]=1
struct.pack_into('<H',raw,bp+14,1);raw[bp+16]=2;struct.pack_into('<HH',raw,bp+17,nr,total);raw[bp+21]=0xf8;struct.pack_into('<H',raw,bp+22,spf)
fat=(start+1)*512;root=(start+1+2*spf)*512;data=root+32*512
def setfat(b,c,value):
 for k in range(2):struct.pack_into('<H',b,fat+k*spf*512+2*c,value)
for c,v in [(0,0xfff8),(1,0xffff),(2,0xffff),(3,0xffff)]:setfat(raw,c,v)
def entry(name,attr,c,size):
 b=bytearray(32);b[:11]=name;b[11]=attr;struct.pack_into('<H',b,26,c);struct.pack_into('<I',b,28,size);return b
short=b'LONGNA~1TXT';lfn=bytearray(b'\xff'*32);lfn[0]=0x41;lfn[11]=15;lfn[12]=0;lfn[13]=checksum(short);lfn[26:28]=b'\0\0'
text='Long name.txt'.encode('utf-16le');assert len(text)==26
lfn[1:11]=text[:10];lfn[14:26]=text[10:22];lfn[28:32]=text[22:]
raw[root:root+32]=lfn;raw[root+32:root+64]=entry(short,0x20,2,4);raw[root+64:root+96]=entry(b'SUBDIR     ',0x10,3,0)
raw[data+512:data+544]=entry(b'.          ',0x10,3,0);raw[data+544:data+576]=entry(b'..         ',0x10,0,0)
def run(b):return audit(io.BytesIO(b),len(b))
base=run(raw);assert base['structural_checks_passed'] and base['statistics']['LFN_names']==1
rows=[{'name':'valid FAT16, live LFN and directory parent links','pass':True}]
def bad(name,change,expected):
 b=bytearray(raw);change(b);r=run(b);kinds={x['kind'] for x in r['issues']}
 assert not r['structural_checks_passed'] and expected in kinds,(name,kinds)
 rows.append({'name':name,'pass':True,'detected':sorted(kinds)})
bad('different secondary FAT',lambda b:b.__setitem__(fat+spf*512+4,0),'FAT_copies_differ')
bad('cyclic live chain',lambda b:setfat(b,2,2),'cyclic_chain')
bad('unowned allocated cluster',lambda b:setfat(b,15,0xffff),'unowned_allocated_clusters')
bad('shared file cluster',lambda b:b.__setitem__(slice(root+96,root+128),entry(b'OTHER   BIN',0x20,2,4)),'cross_link')
bad('live file chain ends in free entry',lambda b:setfat(b,2,0),'chain_ends_free')
bad('file size exceeds chain capacity',lambda b:struct.pack_into('<I',b,root+32+28,1025),'file_chain_too_short')
bad('directory dot parent mismatch',lambda b:struct.pack_into('<H',b,data+544+26,2),'dot_parent_mismatch')
bad('LFN checksum mismatch',lambda b:b.__setitem__(root+13,b[root+13]^1),'LFN_link_or_padding')
bad('LFN ordinal gap',lambda b:b.__setitem__(root,0x42),'LFN_link_or_padding')
bad('invalid LFN padding after terminator',lambda b:b.__setitem__(slice(root+1,root+5),b'\0\0Q\0'),'LFN_link_or_padding')
bad('chain points outside data area',lambda b:setfat(b,2,5000),'chain_cluster_out_of_range')
bad('media descriptor inconsistent',lambda b:setfat(b,0,0xfff0),'media_descriptor_mismatch')
b=bytearray(raw);setfat(b,1,0x7fff);r=run(b);assert r['structural_checks_passed'] and not r['volume_clean_shutdown_bit']
rows.append({'name':'dirty shutdown bit is reported separately from structural corruption','pass':True})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'controls':rows,
 'synthetic_image_bytes':size,'image_saved':False,'reference_image_modified':False,'repair_attempted':False}
(N/'FAT16-auditor-qualification.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'controls':len(rows),'pass':True}))
