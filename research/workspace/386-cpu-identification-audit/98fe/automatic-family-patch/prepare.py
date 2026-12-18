"""Stage a same-size FE SYSDM patch and remove the earlier manual label."""
from pathlib import Path
import sys,struct,json,hashlib
OUT=Path(__file__).resolve().parent;AUDIT=OUT.parents[1];ROOT=AUDIT.parent
sys.path[:0]=[str(AUDIT/'me/ac-detection-patch'),str(ROOT/'winme-386-audit')]
from fat_file import locate
from read_creg70 import parse
DISK=ROOT/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7/disk.img'
hash=lambda b:hashlib.sha256(b).hexdigest()
with DISK.open('rb') as f:
 for name,parts in [('SYSDM-before.CPL',('WINDOWS','SYSTEM','SYSDM.CPL')),('SYSTEM-before.DAT',('WINDOWS','SYSTEM.DAT')),('WIN-before.INI',('WINDOWS','WIN.INI'))]:
  raw,_,_=locate(f,parts);(OUT/name).write_bytes(raw)
b=(OUT/'SYSDM-before.CPL').read_bytes();assert b==(AUDIT/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL').read_bytes()
ne=struct.unpack_from('<I',b,60)[0];table=ne+struct.unpack_from('<H',b,ne+0x22)[0];shift=struct.unpack_from('<H',b,ne+0x32)[0]
offset=struct.unpack_from('<H',b,table)[0]<<shift;assert offset==0x1050
assert b[offset+0x1004:offset+0x100d]==bytes.fromhex('8946fc8956fef6c420')
patched=bytearray(b);changes=[]
for at,expected in [(0x1148,'0f840601'),(0x14a6,'0f84a8fd')]:
 assert b[offset+at:offset+at+4]==bytes.fromhex(expected)
 replacement=b'\x0f\x84'+struct.pack('<H',(0x1004-at-4)&65535)
 patched[offset+at:offset+at+4]=replacement
 changes.append({'segment':1,'instruction_offset':hex(at),'file_offset':hex(offset+at),'before':expected,'after':replacement.hex(),'target_before':'0x1252','target_after':'0x1004'})
assert sum(x!=y for x,y in zip(b,patched))==4
(OUT/'SYSDM-automatic-family.CPL').write_bytes(patched)
src=OUT/'SYSTEM-before.DAT';tree=parse(src);key=r'\Hardware\Description\System\CentralProcessor\0'
_,values,at,allocation=next(row for row in parse(src,True) if row[0]==key)
assert [(n,k,d) for n,k,d in values if n=='Identifier']==[('Identifier',1,b'80386\0')]
old=src.read_bytes();reg=bytearray(old);nlen=struct.unpack_from('<H',old,at+12)[0];p=at+20+nlen;kept=[];removed=[]
for n,k,d in values:
 typ,unknown,nl,dl=struct.unpack_from('<IIHH',old,p);raw=old[p:p+12+nl+dl]
 assert typ==k and raw[12:12+nl].decode('cp1252')==n and raw[12+nl:]==d
 (removed if n=='Identifier' else kept).append(raw);p+=len(raw)
start=at+20+nlen;replacement=b''.join(kept);shrink=sum(map(len,removed))
assert shrink==28 and p<=at+allocation
reg[start:p]=replacement+bytes(shrink)
struct.pack_into('<H',reg,at+14,len(kept))
used=struct.unpack_from('<I',old,at+8)[0];assert used>=shrink;struct.pack_into('<I',reg,at+8,used-shrink)
(OUT/'SYSTEM-without-manual-label.DAT').write_bytes(reg)
expected=[(k,[v for v in vs if v[0]!='Identifier'] if k==key else vs) for k,vs in tree]
assert parse(OUT/'SYSTEM-without-manual-label.DAT')==expected
assert len(reg)==len(old) and struct.unpack_from('<I',reg,at)[0]==allocation
report={'SYSDM_source_sha256':hash(b),'SYSDM_patched_sha256':hash(patched),'SYSDM_changed_bytes':4,'modified_instructions':2,'instruction_instances':2,'added_instructions':0,'NE_headers_relocations_resources_unchanged':True,'branches':changes,'manual_value_removed':{'key':key,'name':'Identifier','old':'80386'},'registry_source_sha256':hash(old),'registry_without_label_sha256':hash(reg),'live_registry_keys_verified':len(tree),'all_other_live_registry_values_identical':True,'record_allocation_file_size_free_lists_unchanged':True,'registry_record_slack_added':shrink,'staged_only':True}
(OUT/'preparation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
