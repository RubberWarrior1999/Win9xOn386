"""Search one captured immutable code anchor; no new optimization catalogue."""
from pathlib import Path
import sys,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
d=read('windows/me-apps-7/control-response-f4f3085640cb5de3.json');r=d['responses'][0];live=bytes.fromhex(d['responses'][1]['data']);anchor=live[:32];f=fat_view(E/'windows/me-apps-6');found=[];scanned=0;skipped=[]
try:
 for directory in ['WINDOWS/SYSTEM','WINDOWS']:
  ent=f.find(directory)
  for e in f.directory(ent['cluster']):
   if e['attr']&16 or not e['name'].upper().endswith(('.DLL','.EXE','.CPL','.DRV'))or e['size']<128:continue
   if e['size']>4_000_000:skipped.append(directory+'/'+e['name']);continue
   path=directory+'/'+e['name'];raw=f.read(path);scanned+=1;at=raw.find(anchor)
   if at<0:continue
   matches=[]
   try:
    ne=parse(raw)
    for sg in ne['segments']:
     if not sg['file_start']<=at<sg['file_start']+sg['file_body_size']:continue
     off=at-sg['file_start'];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']];mask=set();fix=raw[sg['file_start']+sg['file_body_size']:sg['file_end_including_fixups']]
     for k in range(sg['fixup_count']):
      kind,flags,source,target,to=struct.unpack_from('<BBHHH',fix,2+8*k);width={0:1,2:2,3:4,5:2,11:6,13:4}[kind&15];seen=set()
      while source!=65535:
       assert source not in seen and source+width<=len(body);seen.add(source);mask.update(i-off for i in set(range(source,source+width))&set(range(off,off+len(live))))
       if flags&4:break
       source=struct.unpack_from('<H',body,source)[0]
     mismatch=[i for i in range(len(live))if i not in mask and live[i]!=body[off+i]]
     matches.append({'segment':sg['index'],'file_segment_offset':hex(off),'captured_IP':hex(r['eip']),'same_IP_offset':off==r['eip'],'segment_size':sg['file_body_size'],'minimum_allocation':sg['minimum_allocation_bytes'],'nonfixup_bytes':len(live)-len(mask),'mismatches':mismatch,'pass':not mismatch and len(live)-len(mask)>=32})
   except ValueError:matches.append({'not_NE':'Anchor match only; no module binding'})
   found.append({'path':path,'sha256':hashlib.sha256(raw).hexdigest(),'anchor_file_offset':hex(at),'matches':matches})
finally:f.close()
write('integration-round2/Me7-USE16-actual-owner-search.json',{'UTC':now(),'source_capture':'windows/me-apps-7/control-response-f4f3085640cb5de3.json','source_files':'Closed Me6 delta view','anchor':anchor.hex(),'files_scanned':scanned,'large_files_skipped':skipped,'found':found,'scope':'One actual executed code context only, not optimization candidates or universal coverage','NETOS_size_only_hypothesis_rejected':True,'old_SP512_read_quarantined':True,'guest_modified':False})
print('Actual USE16 anchor matches:',found)
