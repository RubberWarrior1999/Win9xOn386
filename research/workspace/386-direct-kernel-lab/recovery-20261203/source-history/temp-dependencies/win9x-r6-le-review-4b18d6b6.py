from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp')
s=(T/'win9x-r6-ne-review.py').read_text()
s=s.replace("O=P/'r6/arithmetic/NE'","O=P/'r6/arithmetic/LE'")
s=s.replace("seen=c['seen'];tiers=c['tiers'];segments=c['segments'];fix=c['fix'];decoded={}","seen=c['seen'];tiers=c['tiers'];segments=c['segments'];fix=c['fix'];decoded={}")
s=s.replace("if key not in seen:return None","if key not in seen or seen[key][1]=='VxDCall':return None")
a=s.index(' def targets(');z=s.index(' def proof(',a)
s=s[:a]+''' def targets(key,i):
  sg,a=key;fall=[(sg,a+i.size)]
  if not i.group(capstone.CS_GRP_JUMP):return fall
  jumps=[fix[sg,x]for x in range(a+1,a+i.size)if(sg,x)in fix]
  if not jumps and i.operands and i.operands[0].type==C.X86_OP_IMM:jumps=[(sg,i.operands[0].imm)]
  return jumps+([]if i.mnemonic in ['jmp','ljmp']else fall)if jumps else []
'''+s[z:]
s=s.replace("'entry and internal transfer evidence'","'DDB/entry and resolved internal flow'")
s=s.replace("'file_offset':segments[sg]['file_offset']+a","'file_offset':None")
old="overlap=any(s==sg and x<a+i.size and a<x+widths.get(fx['source_type'],1)for(s,x),fx in fix.items())"
s=s.replace(old,"overlap=any((sg,x)in c['fields']for x in range(a,a+i.size))")
s=s.replace("'format':'NE'","'format':'LE'")
s=s.replace("'NE-review.json'","'LE-review.json'")
s=s.replace("'unique_NE_reviewed'","'unique_LE_reviewed'")
s=s.replace('len(visited)>4096','len(visited)>512')
exec(compile(s,'LE-arithmetic-review','exec'),globals())
