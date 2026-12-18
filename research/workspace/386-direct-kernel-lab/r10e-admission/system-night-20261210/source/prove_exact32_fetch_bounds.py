"""Separate same-PC data faults from conditional instruction-fetch equivalence."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;sys.path[:0]=[str(P/'r10-performance-integration/tools/python'),str(P.parent/'xp486-cpuid/tools/python')]
import z3 as Z,capstone as C
proof=json.loads((N/'Win32-compare-exact32-local-proof.json').read_text());md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
B=lambda x:Z.BitVecVal(x&0xffffffff,32);rows=[]
for m in proof['modules']:
 old=bytes.fromhex(m['original_bytes']);new=bytes.fromhex(m['compact_bytes']);start=int(m['offset'],16);a=list(md.disasm(old,start));b=list(md.disasm(new,start))
 lo=next(i for i in a if i.address==start+16);ln=next(i for i in b if i.address==start+16)
 assert lo.mnemonic==ln.mnemonic=='mov';assert lo.op_str==ln.op_str=='eax, dword ptr [esi]'
 assert lo.operands[1].mem.base==ln.operands[1].mem.base==C.x86.X86_REG_ESI and not lo.operands[1].mem.index and not ln.operands[1].mem.index
 assert lo.operands[1].mem.disp==ln.operands[1].mem.disp==0 and lo.operands[1].size==ln.operands[1].size==4
 base=Z.BitVec(m['system']+'_module_base',32);limit=Z.BitVec(m['system']+'_CS_limit',32);begin=base+B(start);end=begin+B(31)
 pre=[(base&B(0xfff))==0,Z.ULE(base,B(0xffffffff-start-32)),Z.ULE(end,limit)]
 offsets=[i.address-start+j for i in b for j in range(i.size)]
 s=Z.Solver();s.add(*pre,Z.Or(*[((begin+B(k))&B(0xfffff000))!=(begin&B(0xfffff000)) for k in offsets],*[Z.UGT(begin+B(k),limit) for k in offsets]));answer=str(s.check());assert answer=='unsat'
 q=N/('Exact32-fetch-one-page-'+m['system']+'.smt2');q.write_text(s.to_smt2(),encoding='utf-8',newline='\n')
 rows.append({'system':m['system'],'object1_worker_offset':hex(start),'original_load_PC_offset':hex(start+16),'alternative_load_PC_offset':hex(start+16),
 'old_load_bytes':lo.bytes.hex(),'new_load_bytes':ln.bytes.hex(),'same_ESI_base_DS_default_no_index_zero_disp_width4':True,
 'query':q.name,'SHA256':hashlib.sha256(q.read_bytes()).hexdigest(),'result':answer,'architectural_fetch_bytes_within_same_entry_page':True,
 'requires_page_resident_unchanged_through_execution':True})
# Without the placement/residency condition, a longer load can fetch across a
# page before the old two-byte load would. The old CMP then fetches that page
# only after updating EAX; identical data-access PCs alone do not prove this.
ip=Z.BitVec('unconstrained_load_linear_PC',32);s=Z.Solver();s.add((ip&B(0xfff))==B(0xffe),Z.ULE(ip,B(0xfffffffc)),
 ((ip+B(1))&B(0xfffff000))==(ip&B(0xfffff000)),((ip+B(3))&B(0xfffff000))!=(ip&B(0xfffff000)))
assert s.check()==Z.sat;neg=N/'Exact32-fetch-cross-page-negative.smt2';neg.write_text(s.to_smt2(),encoding='utf-8',newline='\n')
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,'negative':{'query':neg.name,'SHA256':hashlib.sha256(neg.read_bytes()).hexdigest(),'result':'sat','model':str(s.model()),
 'meaning':'A 4-byte load at page offsetFFE can fault on instruction fetch before its data access, while the old 2-byte load already executes. Page/placement assumptions are necessary.'},
 'not_full_Windows_fetch_or_page_residency_lifetime_certificate':True,'remaining':['Live object1 alignment and page permissions','Code-page lifetime/residency and asynchronous recovery','Global entries/observers and native decoder tests'],
 'Windows_or_ISO_modified':False,'admitted':False}
p=N/'Win32-exact32-fetch-conditions.json';assert not p.exists();p.write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps({'UNSAT':3,'SAT_negative':1,'admitted':False}))
