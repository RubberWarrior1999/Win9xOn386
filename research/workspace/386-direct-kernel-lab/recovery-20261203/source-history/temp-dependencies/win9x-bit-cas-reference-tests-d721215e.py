from pathlib import Path
import hashlib,json
source=Path(__file__).with_name('win9x-bit-cas-audit.py');ns={'__file__':str(source)};exec(source.read_text().split('inline=[];examined=0;data_skipped=0')[0],ns);globals().update(ns)
records=[]
for name,path,at,expected_op,bit in [('NTOSKRNL',R/'server2003-386-port/source/sp2-verified/ntoskrnl.exe',0x1177e3,'LOCK BTR',3),('NTKRNLMP',R/'server2003-386-port/source/sp2-verified/ntkrnlmp.exe',0x12636b,'LOCK BTR',3),('FLTMGR',R/'server2003-386-port/source/modules/fltmgr.sys',0x1a033,'LOCK BTS',0)]:
 p=pefile.PE(path);i=next(MD.disasm(p.get_data(at,15),at));ins,evidence=prior(p,at);regs,mem,stack,ops=symbolic(ins);rel=relation(regs.get('eax'),regs.get(i.reg_name(i.operands[1].reg)));assert rel and rel['operation']==expected_op and rel['bit']==bit,(name,rel,regs,ops)
 records.append({'file':name,'source':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'CAS_rva':hex(at),'relation':rel,'loop':loop_for(p,at,i.size),'following':after(p,at+i.size,32),'status':'Matches the proposed mask/retry/bit-consumer pattern in the local Server 2003 binaries; no Server file modified. Full function equivalence is not claimed solely from this recognition.'})
sys.path.insert(0,str(R/'nt4-386-audit/tools/python'))
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
ks=Ks(KS_ARCH_X86,KS_MODE_32);units=[]
for code,reg,op,bit in [
 ('mov eax,[esi];mov ecx,eax;and cl,0xfe','ecx','LOCK BTR',0),
 ('mov eax,[esi];mov ecx,eax;or ch,1','ecx','LOCK BTS',8),
 ('mov eax,[esi];mov ecx,eax;xor cx,0x8000','ecx','LOCK BTC',15),
 ('push -9;pop edx;mov eax,[esi];mov ebx,eax;and ebx,edx','ebx','LOCK BTR',3),
 ('xor edx,edx;inc edx;mov eax,[esi];mov edi,eax;or edi,edx','edi','LOCK BTS',0)]:
 blob=bytes(ks.asm(code,addr=0x1000)[0]);ins=list(MD.disasm(blob,0x1000));regs,mem,stack,ops=symbolic(ins);rel=relation(regs['eax'],regs[reg]);assert rel and(rel['operation'],rel['bit'])==(op,bit),(code,rel);units.append({'code':code,'expected':op+' '+str(bit),'passed':True})
result={'Server_2003_reference_patterns':records,'analyzer_register_mask_partial_register_checks':units,'reference_matches':len(records),'new_Server_or_9x_Windows_files_changed':0}
(O/'reference-pattern-tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({'reference_matches':3,'analyzer_checks':len(units)},indent=2))
