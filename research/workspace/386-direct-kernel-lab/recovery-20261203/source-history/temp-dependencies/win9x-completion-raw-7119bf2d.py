from pathlib import Path
import json,sys,re,collections,struct,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'completion-review';O.mkdir(exist_ok=True)
source=Path(__file__).with_name('win9x-full-instruction-audit.py');ns={'__file__':str(source)};exec(source.read_text().split('all_rows=[];cab_reports=[];catalog=[]')[0],ns)
blocks,pefile,capstone=ns['blocks'],ns['pefile'],ns['capstone']
inventory=json.loads((P/'full-audit/instruction-candidates.json').read_text());out=[];modules=0;errors=[]
def scanrow(row,scope):
 global modules
 raw=Path(row['path']).read_bytes();fmt,bb=blocks(raw);modules+=1;p=pefile.PE(data=raw)if fmt=='PE'else None
 relocs={e.rva for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type==3}if p else set()
 dirs=[(d.VirtualAddress,d.VirtualAddress+d.Size)for k,d in enumerate(p.OPTIONAL_HEADER.DATA_DIRECTORY)if k in [0,1,2,5,6,10,11,12]and d.VirtualAddress and d.Size]if p else []
 for label,base,buf,mode in bb:
  md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32 if mode==32 else capstone.CS_MODE_16);md.detail=True
  old={int(s['address'],0)for s in row.get('sites',[])if s['block']==label and'cmpxchg'in s['instruction']}
  for m in re.finditer(rb'\x0f[\xb0\xb1]',buf):
   at=base+m.start();start=at
   while start>base and at-start<3 and buf[start-base-1]in [0xf0,0x66,0x64,0x65,0x2e,0x36,0x3e,0x26]:start-=1
   i=next(md.disasm(buf[start-base:start-base+16],start),None)
   if not i or'cmpxchg'not in i.mnemonic:continue
   overlap=next((r for r in relocs if r<=at+1 and at<r+4),None);meta=any(a<=at<z for a,z in dirs)
   if overlap is not None or meta:continue
   loop=None
   tail=list(md.disasm(buf[start-base+i.size:start-base+i.size+128],start+i.size))
   for j in tail[:24]:
    if j.group(capstone.CS_GRP_RET)or j.group(capstone.CS_GRP_CALL)or j.mnemonic in ['int3','ud2']:break
    if j.group(capstone.CS_GRP_JUMP)and j.operands and j.operands[0].type==capstone.x86.X86_OP_IMM and start-1024<=j.operands[0].imm<=start:
     head=j.operands[0].imm;body=list(md.disasm(buf[head-base:start-base],head));loop={'head':hex(head),'backedge':hex(j.address),'instruction':j.mnemonic+' '+j.op_str,'body':[{'rva':hex(k.address),'instruction':k.mnemonic+' '+k.op_str}for k in body],'boundary_complete':sum(k.size for k in body)==start-head};break
   out.append({'system':row['system'],'file':row['name'],'source':row['path'],'sha256':row['sha256'],'format':fmt,'scope':scope,'block':label,'mode':mode,'rva_or_offset':hex(start),'opcode':hex(at),'instruction':i.mnemonic+' '+i.op_str,'bytes':i.bytes.hex(),'already_in_linear_instruction_inventory':start in old or at in old,'loop_candidate':loop,'context_hex':buf[max(0,start-base-24):start-base+40].hex(),'decision':'raw executable-container match; code boundaries and algorithm contract still required'})
for row in inventory:
 if row['format']=='PE'and Path(row['name']).suffix.lower()not in ['.sys','.vxd','.pdr','.mpd']:continue
 if row['format']not in ['PE','LE','W3','NE']:continue
 try:scanrow(row,'expanded kernel/segmented raw scan')
 except Exception as e:errors.append({'system':row['system'],'file':row['name'],'error':repr(e)})
 if modules and modules%200==0:print('Raw kernel/segmented modules',modules,flush=True)
(O/'kernel-segmented-raw-CAS.json').write_text(json.dumps(out,indent=2));(O/'raw-scan-errors.json').write_text(json.dumps(errors,indent=2))
# Find actual nested cabinets saved by the earlier outer-CAB extraction.
nested=[]
for sy in ['98fe','98se','me']:
 for f in (P/'full-audit/stock'/sy).rglob('*'):
  if not f.is_file():continue
  with f.open('rb')as stream:head=stream.read(4)
  if head==b'MSCF':nested.append({'system':sy,'path':str(f),'name':f.name,'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
(O/'nested-cabinet-survey.json').write_text(json.dumps(nested,indent=2))
summary={'kernel_segmented_modules_scanned':modules,'raw_nonrelocation_matches':len(out),'new_vs_linear_candidates':sum(not x['already_in_linear_instruction_inventory']for x in out),'new_raw_loop_contexts':sum(not x['already_in_linear_instruction_inventory']and x['loop_candidate']is not None for x in out),'scan_errors':errors,'nested_MSCF_containers_found':len(nested),'scope':'Every byte position in executable PE kernel sections and NE/LE/W3 blocks of existing stock inventory. PE metadata/relocation fields excluded. A raw loop decode is not an execution proof; nested containers are catalogued separately.'}
(O/'raw-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2),flush=True)
