from pathlib import Path
import json,sys
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/user-cas-review';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,capstone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);raw=json.loads((O/'raw-user-CMPXCHG.json').read_text());hs=json.loads((O/'CAS-helpers.json').read_text());calls=json.loads((O/'CAS-callers.json').read_text())
for h in hs:
 if 'CAS_rva'not in h:continue
 row=next(r for r in raw if (r['system'],r['file'])==(h['system'],h['file']));p=pefile.PE(row['source']);start=int(h['entry'],0);at=int(h['CAS_rva'],0);i=next(md.disasm(p.get_data(at,16),at));ret=next(x for x in md.disasm(p.get_data(at+i.size,16),at+i.size)if x.mnemonic=='ret');cleanup=int(ret.op_str,0)if ret.op_str else 0
 h.update(prototype='pointer, desired, expected',calling_convention='stdcall'if cleanup==12 else'cdecl'if cleanup==0 else'other cleanup',callee_stack_cleanup=cleanup,bytes=p.get_data(start,ret.address+ret.size-start).hex())
 for c in calls:
  if (c['system'],c['file'])==(h['system'],h['file'])and c['target'].get('entry')==h['entry']:c['target']={k:v for k,v in h.items()if k not in ['system','file']}
(O/'CAS-helpers.json').write_text(json.dumps(hs,indent=2));(O/'CAS-callers.json').write_text(json.dumps(calls,indent=2));print('Normalized',len(hs),'helper/thunk records and',len(calls),'calls')
