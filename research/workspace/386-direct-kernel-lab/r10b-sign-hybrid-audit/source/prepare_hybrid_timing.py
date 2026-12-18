from lab import *
import random
sys.path.insert(0,str(P.parent/'nt4-386-audit/tools/python'));import keystone
k=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16);md=S.A.MDS[16]
def split(raw):return[bytes(i.bytes).hex()for i in md.disasm(raw,0)]
records=json.loads((O/'arithmetic-search.json').read_text())['proved_local'];rows=[]
for constant in[6,80,12,52]:
 pool=[r for r in records if r.get('constant')==constant and r['family']=='coefficient-hybrid']
 if not pool:continue
 r=min(pool,key=lambda r:(len(bytes.fromhex(r['alternative'])),abs(r['decomposition']['a'])));rows.append({'id':'Windows-USE16-hybrid-k'+str(constant),'original_parts':split(bytes.fromhex(r['original'])),'alternative_parts':split(bytes.fromhex(r['alternative'])),'source':r['source'],'source_sha256':r['sha256'],'offset':r['offset'],'decomposition':r['decomposition'],'kind':'actual Windows binary window','proof':r['proof']})
for name,alt in [('365-seed73-LEA5','imul ax,si,73;lea ax,[eax+eax*4];add di,ax'),('365-seed91-times4-plus1','imul ax,si,91;lea ax,[esi+eax*4];add di,ax')]:
 old=bytes(k.asm('imul ax,si,365;add di,ax')[0]);new=bytes(k.asm(alt)[0]);proof=S.compare([bytes.fromhex(x)for x in split(old)],[bytes.fromhex(x)for x in split(new)],16,timeout_ms=10000);assert proof['equivalence']=='unsat';rows.append({'id':'fixture-'+name,'original_parts':split(old),'alternative_parts':split(new),'kind':'methodology fixture, not an OS site or frequency','proof':proof})
save('hybrid-input.json',{'distinct_sequences':rows});print('Prepared',len(rows),'proved USE16 hybrid timing cases',flush=True)
