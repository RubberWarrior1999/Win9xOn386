from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp');s=(T/'win9x-r6-arithmetic.py').read_text()
s=s.replace("O=P/'r6/arithmetic'","O=P/'r6/arithmetic-v3'")
at=s.index('reports=[];started=');s=s[:at]+"exec(compile(Path(r'C:\\Users\\user\\AppData\\Local\\Temp\\win9x-status-liveness.py').read_text(),'status-liveness','exec'),globals())\n"+s[at:]
a=s.index('  def proof(');z=s.index('  candidates=[]',a)
s=s[:a]+'''  live,unresolved_edges=liveness(seen)
  def proof(start,mask):
   value=live.get(start,63)
   return {'safe':not bool(value&mask),'changed_status_mask':mask,'live_in_successor_mask':value,'reason':'Fixed-point all-successor liveness; unknown instructions/transfers and possible memory faults conservatively observe incoming flags. Cycles without a consumer do not read flags.','unresolved_transfer_nodes':len(unresolved_edges)}
'''+s[z:]
s=s.replace("  order=sorted(seen);decoded={};proof_cache={};effect_cache={}","  order=sorted(seen);decoded={};proof_cache={};effect_cache={}\n  relocation_bytes={x+j for x,w in reloc.items()for j in range(w)}")
s=s.replace("overlaps=[x for x,w in reloc.items()if x<a+size and a<x+w]","overlaps=any(x in relocation_bytes for x in range(a,a+size))")
exec(compile(s,'fast-conservative-arithmetic','exec'),globals())
