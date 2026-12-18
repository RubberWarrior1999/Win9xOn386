from pathlib import Path
TMP=Path(r'C:\Users\user\AppData\Local\Temp')
s=(TMP/'win9x-indirect-ne.py').read_text()
s=s.replace("O=P/'indirect-review'","O=P/'completion-review'")
s=s.replace("saved=(a.imm,1);proof.append(hex(ins.address)+': mask bound')","saved=(a.imm,(a.imm&-a.imm)if a.imm else 2);proof.append(hex(ins.address)+': mask bound and minimum index stride')")
s=s.replace("'NE-table-pass.json'if '--win87-table-pass'in sys.argv else'NE-indirect.json'","'NE-expanded.json'")
extra=r'''
 # Additional grammar seeds are explicitly weaker than entry/export flow.
 # An AND BX,even-mask immediately followed by JMP/CALL CS:[BX+table]
 # establishes a bounded word-table reader, not its runtime reachability.
 grammar={}
 import re
 for gs,gr in segments.items():
  if gr['mode']!=16 or gr['flags']&9:continue
  gb=gr['buffer']
  for gm in re.finditer(rb'\x83\xe3[\x02-\x7e]\x2e\xff[\x97\xa7]',gb):
   ga=gm.start();mask=gb[ga+2]
   if mask&1:continue
   gi=next(capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16).disasm(gb[ga+3:ga+9],ga+3),None)
   if not gi or gi.mnemonic not in ['jmp','call']:continue
   table=int.from_bytes(gb[ga+6:ga+8],'little')
   if not 0<=table<table+mask+2<=len(gb):continue
   vals=[int.from_bytes(gb[q:q+2],'little')for q in range(table,table+mask+2,2)]
   if all(valid(gs,v)and not table<=v<table+mask+2 for v in vals):grammar[(gs,ga)]='bounded-mask CS table grammar candidate; runtime entry unproved'
 walk(grammar,'bounded-mask table grammar; runtime entry unproved')
'''
s=s.replace("walk(weak,'address-taken target; runtime use unproved')","walk(weak,'address-taken target; runtime use unproved')\n"+extra)
exec(compile(s,str(TMP/'win9x-indirect-ne.py'),'exec'),globals())
