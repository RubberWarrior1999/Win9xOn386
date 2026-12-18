from pathlib import Path
import json,sys,struct
from ne_template_checks import apply_data_read_veto,protected_spans
from ne_fastload import parse,sha
O=Path(__file__).resolve().parent.parent;P=O.parent;tests=[]
def check(n,v):assert v,n;tests.append({'test':n,'passed':True})
for system in ['98fe','98se','me']:
    folder=O/'template-safe-modules'/system;c=json.loads((folder/'read-certificate.json').read_text());r=json.loads((folder/'repair.json').read_text());a=Path(r['input']).read_bytes();b=Path(r['output']).read_bytes();pa=parse(a);pb=parse(b)
    check(system+'_all_ten_windows_vetoed',r['vetoed_windows']==10)
    check(system+'_fastload_and_expanded_layout_preserved',all(pa[k]==pb[k] for k in ['file_size','fastload_start','fastload_length','gangstart_units','ganglength_units','alignment_shift_raw']))
    check(system+'_all_fixup_tables_exact',all(x['fixups_sha256']==y['fixups_sha256'] for x,y in zip(pa['segments'],pb['segments'])))
    check(system+'_recipe_source_five_bytes_restored',b[pb['segments'][4]['file_start']+0x3577:pb['segments'][4]['file_start']+0x357c]==bytes.fromhex('8b0683c604'))
    check(system+'_table_row_offset_and_length_preserved',b[pb['segments'][4]['file_start']+0x35c7:pb['segments'][4]['file_start']+0x35cb]==struct.pack('<HH',0x3577,5))
c=json.loads((O/'template-safe-modules/98fe/read-certificate.json').read_text());r=json.loads((O/'template-safe-modules/98fe/repair.json').read_text());original=Path(r['original']).read_bytes();p=parse(original);s=p['segments'][4];body=original[s['file_start']:s['file_start']+s['file_body_size']]
try:apply_data_read_veto(body,body[:-1]+bytes([body[-1]^1]),[],c);valid=False
except ValueError:valid=True
check('certificate_binds_exact_original_body',valid)
dummy={'entry_rva':0x1000,'resume_rva':0x1002};out,rows=apply_data_read_veto(body,body,[dummy],c)
check('unrelated_window_not_vetoed',rows[0]['active'] and out==body)
check('interior_data_read_protects_full_jump_window',any(x['entry_rva']==0x3575 and not x['active'] for x in r['decisions']))
check('table_metadata_read_protected',any(x['entry_rva']==0x35b5 and any(h['role']=='recipe table' for h in x['protected_read_conflicts']) for x in r['decisions']))
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_MEM_INVALID,UcError
from unicorn.x86_const import UC_X86_REG_EAX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EIP
fixtures=[]
for name,code in [('original',bytes.fromhex('8b0683c60426890783c704')),('corrupted_R3',bytes.fromhex('ad0000909081c6f8ffffff'))]:
    u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0x10000,4096);u.mem_map(0x100000,4096);u.mem_map(0x200000,4096);u.mem_write(0x10000,code);u.mem_write(0x1002e4,b'\xff'*4);u.reg_write(UC_X86_REG_ESI,0x1002e4);u.reg_write(UC_X86_REG_EDI,0x200020);bad=[]
    def fault(uc,access,address,size,value,data):bad.append({'address':address,'EIP':uc.reg_read(UC_X86_REG_EIP),'size':size});return False
    u.hook_add(UC_HOOK_MEM_INVALID,fault)
    try:u.emu_start(0x10000,0x10000+len(code));error=None
    except UcError as e:error=str(e)
    fixtures.append({'name':name,'source_bytes':code.hex(),'invalid_accesses':bad,'error':error,'EAX':u.reg_read(UC_X86_REG_EAX),'ESI':u.reg_read(UC_X86_REG_ESI),'destination':bytes(u.mem_read(0x200020,4)).hex()})
check('original_emitted_recipe_copies_FFFFFFFF_normally',not fixtures[0]['error'] and fixtures[0]['destination']=='ffffffff')
check('jump_displacement_copied_as_recipe_faults_at_second_byte',fixtures[1]['invalid_accesses'][0]['address']==0xffffffff and fixtures[1]['invalid_accesses'][0]['EIP']==0x10001)
(O/'NE-template-regressions.json').write_text(json.dumps({'passed':True,'count':len(tests),'tests':tests,'emission_fixtures':fixtures,'fixture_scope':'Flat Unicorn fixture proves the bad emitted memory access. Real segmented #GP(0) is established separately by Windows/86Box, not attributed to Unicorn.'},indent=2),encoding='utf-8')
print(len(tests),'NE template regressions passed',flush=True)
