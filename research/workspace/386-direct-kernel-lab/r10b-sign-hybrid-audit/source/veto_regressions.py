from lab import *
import struct,pickle
from unicorn import *
from unicorn.x86_const import *
old=['b981000000','b800a01704','f7e1','83fa02'];new=['b981000000','b800a0e70f','ba02000000','83fa02'];p=S.compare([bytes.fromhex(x)for x in old],[bytes.fromhex(x)for x in new],32,timeout_ms=10000);assert p['equivalence']=='unsat'
def test(parts,inject):
 code=b''.join(bytes.fromhex(x)for x in parts)+bytes.fromhex('7401f9c3');u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0x10000,0x2000);u.mem_map(0x80000,0x2000);u.mem_write(0x10000,code);u.mem_write(0x81000,struct.pack('<I',0x11000));u.reg_write(UC_X86_REG_ESP,0x81000);u.reg_write(UC_X86_REG_EFLAGS,0x202);events=[]
 def hook(uc,at,size,user):
  if inject and parts==old and at==0x1000c:uc.reg_write(UC_X86_REG_EDX,uc.reg_read(UC_X86_REG_EDX)^1);events.append(at)
 u.hook_add(UC_HOOK_CODE,hook);u.emu_start(0x10000,0x11000,count=32)
 return{'EAX':u.reg_read(UC_X86_REG_EAX),'EDX':u.reg_read(UC_X86_REG_EDX),'CF':u.reg_read(UC_X86_REG_EFLAGS)&1,'fault_injections':events}
a,b=test(old,False),test(new,False);assert a==b;c,d=test(old,True),test(new,True);assert c['CF']==1 and d['CF']==0
diagnostic={'ordinary_ISA_proof':p,'nominal_old':a,'nominal_folded':b,'simulated_bad_MUL_old':c,'simulated_bad_MUL_folded':d,'admission':'VETO_DIAGNOSTIC_PURPOSE even when full nominal endpoint equivalence is UNSAT','scope':'Methodology fixture ported from Windows2000 v56; not a claim that this exact kernel routine occurs in Windows9x.'}
fixups=[];providers=[];actual=[]
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text())
for system in['98fe','98se','me']:
 candidates=[r for r in rows if r['system']==system and r['name'].lower()=='krnl386.exe']
 if not candidates:continue
 r=min(candidates,key=lambda r:len(r['path']));raw=Path(r['path']).read_bytes();h=int.from_bytes(raw[60:64],'little');pos=h+int.from_bytes(raw[h+4:h+6],'little');end=pos+int.from_bytes(raw[h+6:h+8],'little');ordinal=1;found=None
 while pos+2<=end:
  n,typ=raw[pos:pos+2];pos+=2
  if not n:break
  size=0 if typ==0 else 6 if typ==255 else 3
  if ordinal<=114<ordinal+n:
   assert typ==254;at=pos+(114-ordinal)*size;found=int.from_bytes(raw[at+1:at+3],'little');break
  pos+=n*size;ordinal+=n
 assert found==8;providers.append({'system':system,'source':r['path'],'sha256':sha(r['path']),'ordinal':114,'absolute_export_value':found})
for fp in(P/'r6/arithmetic/NE').glob('*.pickle'):
 cache=pickle.loads(fp.read_bytes())
 for (seg,at),fx in cache['fix'].items():
  buf=cache['segments'][seg]['buffer']
  if fx['source_type']==0 and at>0 and buf[at-1:at+1]==bytes.fromhex('b400'):
   actual.append({'module_sha256':fp.stem,'segment':seg,'immediate_offset':at,'raw_immediate':0,'fixup':fx,'disposition':'Do not propagate raw AH=0; resolve actual import/provider/addend or treat as TOP.'})
al=z3.BitVec('AL',8);bad=z3.Solver();bad.add(z3.ZeroExt(8,al)*8!=0);assert bad.check()==z3.sat
good=z3.Solver();good.add(z3.ZeroExt(8,al)*8!=(z3.ZeroExt(8,al)<<3));assert good.check()==z3.unsat
for sha0 in['b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd','ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c']:
 cache=pickle.loads((P/'r6/arithmetic/NE'/(sha0+'.pickle')).read_bytes());widths={0:1,2:2,3:4,5:2,11:6,13:4};overlap=[fx for(seg,at),fx in cache['fix'].items()if seg==1 and at<0x9ca and at+widths.get(fx['source_type']&15,8)>0x9c3];assert not overlap;fixups.append({'sha256':sha0,'segment':1,'window':'09C3..09C9','fixup_overlap':False,'full_fixup_field_spans_checked':True,'literal_multiplier6_certified_at_source':True})
sources=[P.parent/'win2000-386-plan/diagnostic_and_entry_v56.py',P.parent/'win2000-386-plan/certify_legacy_constants_v56.py',P.parent/'server2003-hybrid-superopt-v25/engine/hybrid_synthesis.py'];save('veto-regressions.json',{'diagnostic':diagnostic,'NE_raw_AH_zero_fixup_cases':actual,'providers':providers,'raw_zero_counterexample_AL':bad.model().eval(al).as_long(),'provider8_shift_identity':'UNSAT conditional on actual ordinal binding; not production approved','specific_compact_site_fixup_gate':fixups,'source_methods_read_only':[{'path':str(p),'sha256':sha(p)}for p in sources],'passed':True});print('Diagnostic veto and NE loader-constant regressions passed;',len(actual),'raw-zero AH fixups',flush=True)
