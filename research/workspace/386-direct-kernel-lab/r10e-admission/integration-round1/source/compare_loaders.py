"""Map FE-specific loader anchors against actual installed Me kernel bytes."""
from pathlib import Path
import sys,struct,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import C as CAP
from ne_fastload import parse
from vm_support import fat_class
from checkpoint_view import fat_view
loaded={};out={}
for system,case in [('98fe',E/'windows/fe-cursor-2'),('me',E/'windows/me-graphics-8')]:
 f=fat_class()(case/'disk.img')if(case/'disk.img').exists()else fat_view(case)
 rows=[]
 try:
  for name in ['WINDOWS/SYSTEM/KRNL386.EXE','WINDOWS/KRNL386.EXE','WINDOWS/SYSTEM/KERNEL.EXE']:
   try:b=f.read(name)
   except (KeyError,FileNotFoundError):continue
   if not b:continue
   n=parse(b);loaded[system]=(b,n);h=n['NE_offset'];rows.append({'guest_path':name,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'segments':len(n['segments']),'linker':n['linker_version']})
 finally:f.close()
 out[system]=rows
assert set(loaded)=={'98fe','me'},out
md=CAP.Cs(CAP.CS_ARCH_X86,CAP.CS_MODE_16);matches=[]
for off in [0x14f9,0x1582]:
 b,n=loaded['98fe']
 for seg in n['segments']:
  # FE selectors13F/147 were independently bound to kernel segments1/2.
  # Same numeric offsets in other segments are not executable-anchor evidence.
  if seg['index']!={0x14f9:1,0x1582:2}[off]:continue
  p=seg['file_start'];fragment=b[p+off-16:p+off+32]
  row={'FE_segment':seg['index'],'FE_offset':hex(off),'FE_bytes_minus16_plus32':fragment.hex(),'FE_disasm_from_anchor':[{'pc':hex(i.address),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str}for i in md.disasm(b[p+off:p+off+24],off)],'exact_fragment_Me_matches':[]}
  mb,mn=loaded['me']
  for ms in mn['segments']:
   if ms['flags']&1:continue
   body=mb[ms['file_start']:ms['file_start']+ms['file_body_size']];start=0
   while True:
    at=body.find(fragment,start)
    if at<0:break
    row['exact_fragment_Me_matches'].append({'segment':ms['index'],'offset':hex(at+16)});start=at+1
  matches.append(row)
out['anchor_comparison']=matches
patterns=[('segment-copy',1,bytes.fromhex('33f633ff83f9018bc1d1d9d1e9f366a58bc883e103f3a4'),13),('NE-header',2,bytes.fromhex('268b0e320006d1e3d1d2e2fa2b5ee21b56e4'),0)]
out['Me_structural_anchor_candidates']=[]
mb,mn=loaded['me']
for name,idx,pattern,delta in patterns:
 ms=mn['segments'][idx-1];body=mb[ms['file_start']:ms['file_start']+ms['file_body_size']];at=0
 while True:
  pos=body.find(pattern,at)
  if pos<0:break
  pc=pos+delta;out['Me_structural_anchor_candidates'].append({'name':name,'segment':idx,'offset':hex(pc),'pattern_offset':hex(pos),'pattern':pattern.hex(),'anchor_bytes':body[pc:pc+24].hex(),'disasm':[{'pc':hex(i.address),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str}for i in md.disasm(body[pc:pc+24],pc)],'live_selector_and_module_binding_required':True});at=pos+1
out['scope']='Static installed-kernel identity and literal-anchor search; not a live Me binding certificate'
write('integration-round1/Me-loader-anchor-comparison.json',out)
print(json.dumps(out,indent=2),flush=True)
