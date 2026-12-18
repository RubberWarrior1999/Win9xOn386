"""Build source-checked SE-only changes; no VM or live registry writes."""
from pathlib import Path
import json,hashlib,struct,sys
R=Path(__file__).resolve().parent;O=R/'cpu-detection';P=O/'patched';P.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
setup=(R/'original/WIN98/W98SETUP.BIN').read_bytes()
assert sha(setup)=='b4e9c0d0cedd11ae480e83e14c45810606f4315f9bec614ff3fbdf2de3bf40f7'
assert setup[0x2e6a:0x2e73]==bytes.fromhex('f606e657060f851402')
assert setup[0x32e9:0x32ef]==bytes.fromhex('c70672070000')
new=bytearray(setup);new[0x2e6e]=2
assert new[0x4acd]==setup[0x4acd]==0x75
(P/'W98SETUP.BIN').write_bytes(new)
changes=[{'file':'W98SETUP.BIN','file_offset':'0x2e6a','before':'f606e65706','after':'f606e65702','instruction':'test byte ptr [0x57e6],6 -> test byte ptr [0x57e6],2','purpose':'Permit 386 while keeping the 286 rejection; /NM bypasses the separate later check.','changed_bytes':1}]
b=(O/'original/sysdm.cpl').read_bytes();m=json.loads((O/'sysdm-ne-metadata.json').read_text());off=m['segments'][0]['file_offset'];assert off==0x1080
assert b[off+0xfb4:off+0xfbd]==bytes.fromhex('8946fc8956fef6c420')
new=bytearray(b)
for at,old in [(0x1173,'0f845d01'),(0x153e,'0f8492fd')]:
 assert b[off+at:off+at+4]==bytes.fromhex(old)
 replacement=b'\x0f\x84'+struct.pack('<H',(0xfb4-at-4)&65535)
 new[off+at:off+at+4]=replacement
 changes.append({'file':'SYSDM.CPL','segment':1,'instruction_offset':hex(at),'file_offset':hex(off+at),'before':old,'after':replacement.hex(),'instruction':'JE rel16','target_before':'0x12d4','target_after':'0x0fb4','purpose':'Save real GetWinFlags and use existing no-CPUID 386/486 name code.','changed_bytes':sum(x!=y for x,y in zip(bytes.fromhex(old),replacement))})
assert sum(x!=y for x,y in zip(b,new))==4
(P/'SYSDM.CPL').write_bytes(new)
report={'changes':changes,'modified_original_instructions':3,'instruction_instances':3,'instruction_kinds':2,'added_instructions':0,'changed_binary_bytes':5,'files':[{'file':name,'original_sha256':sha(orig),'patched_sha256':sha((P/name).read_bytes()),'bytes':len(orig)} for name,orig in [('W98SETUP.BIN',setup),('SYSDM.CPL',b)]],'VMM32_unmodified':True,'no_manual_Identifier':True,'requires_setup_switches':['/NM','/IS'],'old_experimental_late_JNE_patch_not_used':True}
(O/'patch-build.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
