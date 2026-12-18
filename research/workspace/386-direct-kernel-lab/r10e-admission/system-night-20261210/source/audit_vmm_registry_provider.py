"""Resolve the recorded KERNEL32 registry gateway through native VMM tables.
All-object inline-service search intentionally includes initialization objects.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE,modules
import capstone as C
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
reports=[]
for system in ['98fe','98se','me']:
 prior=json.loads((N/('core-LE/'+system+'-VMM.json')).read_text());raw=Path(prior['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==prior['source_sha256']
 le=LE(raw,dict(modules(raw))['VMM']);dd=le.ddb_info();found=[]
 for o,b in le.buffers.items():
  a=b.find(bytes.fromhex('cd2029010100'))
  while a>=0:
   if a>=10 and b[a-10]==0x68 and b[a-5]==0x68:
    t=le.target(o,a-9);d=le.target(o,a-4)
    if t and d==(dd['object'],dd['offset']):found.append((o,a,t))
   a=b.find(bytes.fromhex('cd2029010100'),a+1)
 assert len(found)==1,(system,found)
 o,a,table=found[0];to,ta=table;count=struct.unpack('<I',le.at(to,ta,4))[0];assert count>0x1a
 entries=[]
 for ordinal,service,argc in [(0x11,0x148,3),(0x13,0x149,1),(0x1a,0x151,6)]:
  cell=ta+8*(ordinal+1);target=le.target(to,cell);n=struct.unpack('<I',le.at(to,cell+4,4))[0];assert n==argc
  wo,wa=target;body=le.at(wo,wa,9);assert body[:3]==bytes.fromhex('5b5e5f') and body[3:5]==b'\xcd\x20'
  assert struct.unpack('<I',le.at(wo,wa+5,4))[0]==0x10000+service
  native=le.target(dd['service_table'][0],dd['service_table'][1]+4*service);assert native
  entries.append({'ordinal':hex(ordinal),'public_argc':n,'table_cell':[to,hex(cell)],'Win32_wrapper':[wo,hex(wa)],
   'wrapper_prefix':body.hex(),'native_service':hex(service),'native_target':native})
 callers=[];buf=le.buffers[o];root=a-10
 for k in range(len(buf)-5):
  if buf[k]==0xe8 and k+5+int.from_bytes(buf[k+1:k+5],'little',signed=True)==root:callers.append(hex(k))
 reports.append({'system':system,'source':prior['source'],'SHA256':prior['source_sha256'],'registration_inline_service':[o,hex(a)],
 'registration_function_prefix':[o,hex(root)],'prefix_hex':le.at(o,root,20).hex(),'DDB':[dd['object'],hex(dd['offset'])],
 'Win32_table':[to,hex(ta)],'Win32_count':count,'entries':entries,'raw_local_relative_CALLs':callers,
 'all_indirect_init_reachability_not_inferred_from_raw_CALL_scan':True})
# New Me-only output write witness; do not claim a full success-dominance proof.
me=reports[-1];prior=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(prior['source']).read_bytes();le=LE(raw,dict(modules(raw))['VMM'])
assert le.at(18,0x426c,9).hex()=='8b45108365f0008938'
assert le.at(18,0x4290,3).hex()=='558bec'
me['RegOpenKey_output_write_witness']={'object':18,'offset':'0x426c','hex':le.at(18,0x426c,9).hex(),
 'asm':['MOV EAX,[EBP+10h]','AND DWORD [EBP-10h],0','MOV [EAX],EDI'],
 'meaning':'This block loads the output pointer, sets the local return status to zero and writes a DWORD handle; no incoming output value read in this block.',
 'full_success_dominance_and_callee_alias_contract_still_open':True}
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':reports,
 'closed_subcontract':'Recorded stock provider registration, 46-or-version-specific Win32 table, exact three public registry wrapper services and native provider destinations.',
 'scope_correction':'Earlier core rooted CFG did not include this init-only registration. An all-object scan found it; absence from that CFG was not evidence of absence from VMM.',
 'remaining':['Provider table live binding and initialization reachability','Output validity service173, complete success-path write dominance and scratch lifetime','Native initializer alignment and exception contracts'],
 'Windows_or_ISO_modified':False,'integration_approved':False}
out=N/'VMM-registry-provider-provenance.json';assert not out.exists();out.write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps({'systems':len(reports),'registry_entries':sum(len(x['entries']) for x in reports),'integration_approved':False}))
