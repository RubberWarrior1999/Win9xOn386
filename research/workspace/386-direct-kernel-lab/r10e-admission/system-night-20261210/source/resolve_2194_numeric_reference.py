"""Explain the existing segment10 numeric match, without claiming global closure."""
from pathlib import Path
import sys,struct,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path.insert(0,str(P/'r10b-sign-hybrid-audit/source'))
from ne_fastload import parse
from graphics_template_inventory import C
rows=[]
for system in ['98fe','98se','me']:
 paths=list((P/'full-audit/stock'/system).glob('*/dibeng.dll'));assert len(paths)==1
 raw=paths[0].read_bytes();ne=parse(raw);s=ne['segments'][9]
 b=raw[s['file_start']:s['file_start']+s['file_body_size']]
 assert s['flags']&0x2000,'must decode actual USE32 segment'
 assert struct.unpack_from('<I',b,0x2268)[0]==0x219e
 assert b[0x2080:0x2088]==bytes.fromhex('2eff249530220000')
 assert 0x2230+14*4==0x2268
 md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
 jump=next(md.disasm(b[0x2080:0x2088],0x2080));assert jump.mnemonic=='jmp'
 assert jump.operands[0].mem.segment==C.x86.X86_REG_CS
 assert jump.operands[0].mem.disp==0x2230 and jump.operands[0].mem.scale==4
 target=list(md.disasm(b[0x219e:0x21a8],0x219e))
 assert target[0].mnemonic=='inc' and target[-1].mnemonic=='jmp'
 assert target[-1].operands[0].imm==0x20e0
 matches=[];needle=struct.pack('<I',0x2230)
 for seg in ne['segments']:
  body=raw[seg['file_start']:seg['file_start']+seg['file_body_size']];at=0
  while True:
   at=body.find(needle,at)
   if at<0:break
   matches.append({'segment':seg['index'],'offset':hex(at)});at+=1
 rows.append({'system':system,'source':str(paths[0]),'source_sha256':hashlib.sha256(raw).hexdigest(),
  'segment10_sha256':hashlib.sha256(b).hexdigest(),'segment10_mode':32,'segment10_flags':hex(s['flags']),
  'numeric_match':{'offset':'0x2268','DWORD':'0x219e','table_base':'0x2230','slot':14},
  'known_consumer':{'segment':10,'offset':'0x2080','bytes':jump.bytes.hex(),'instruction':jump.mnemonic+' '+jump.op_str},
  'taken_context':'near jump retains current CS; this consumer selects segment10:219E, not segment3:219E',
  'target_stub':[{'offset':hex(i.address),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str} for i in target],
  'table_base_literal_matches':matches,
  'specific_numeric_match_explained':True,'global_indirect_entry_closure':False})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,
 'closed_obligation':'The previously unexplained segment10:2268 value is slot14 of a local USE32 CS jump table. Its confirmed near-jump consumer retains CS10; it does not establish an interior entry into segment3:219E.',
 'not_claimed':['all possible observers of the table','global direct/indirect/code-copy closure',
  'Windows fetch-fault recovery','permission to reuse compacted byte','new binary admission'],
 'caution':'No declared NE export roots in segment10 does not mean it is data. Internal selector references exist; USE32 is determined from segment flags.',
 'Windows_binary_or_ISO_written':False}
(N/'DIBENG-2194-numeric-reference-resolution.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print('Explained3 version-specific numeric matches; no global admission.')
